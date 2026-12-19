"""Variante B. Ablauf ab Upload, getrennte Transaktion je Bon."""
from datetime import datetime, timezone, timedelta
from pathlib import Path
from hashlib import sha256
import re
import time
from flask import current_app, request, abort, render_template, send_file
from flask_login import login_required
from sqlalchemy import select, text, delete
from sqlalchemy.orm import Session
from extensions import db
from models import (Kassenbon as Bon, KassenbonPosition as Zeile, Kaufzuordnung as Kauf,
    Einkaufsposition as Pos, Einkaufsliste, Einkaufsort, ArtikelAlias, Artikel, Geschaeft)
from routes.stammdaten import _benutzer_id, _query, FEHLER, _fehler
from services.haushalt_service import haushaltszugriff_erfordern
from services.einkaufsorte import bezeichnung
from services.bon_abgleich import norm


def frist(zeit):
    try:
        return zeit.replace(year=zeit.year+1)
    except ValueError:
        return zeit.replace(year=zeit.year+1, day=28)


def pfad(b):
    rel=b.dateipfad or ''
    if not re.fullmatch(r'bons/'+str(b.haushalt_id)+r'/[a-f0-9]{32}\.(jpg|jpeg|png|pdf)',rel):
        raise ValueError('Unbekannter Ablagepfad')
    root=Path(current_app.instance_path).resolve()
    p=root/rel
    if p.is_symlink() or p.resolve()!=p:
        raise ValueError('Umleitung')
    return p


def entfernen(s,b,now):
    if frist(b.hochgeladen_am.replace(tzinfo=timezone.utc))>now:
        return False
    p=pfad(b) if b.dateipfad else None
    if p and s.scalar(select(Bon.id).where(Bon.id!=b.id,Bon.dateipfad==b.dateipfad)):
        raise ValueError('Gemeinsamer Pfad')
    for z in s.scalars(select(Zeile).filter_by(kassenbon_id=b.id)).all():
        if z.artikel_id and b.geschaeft_id and s.scalar(select(Artikel.id).filter_by(
                id=z.artikel_id,haushalt_id=b.haushalt_id)):
            aliases=s.scalars(select(ArtikelAlias).filter_by(artikel_id=z.artikel_id,
                geschaeft_id=b.geschaeft_id,quelle='ocr',alias_normalisiert=norm(z.original_bezeichnung))).all()
            for a in aliases:
                s.delete(a)
        for k in s.scalars(select(Kauf).filter_by(kassenbon_position_id=z.id)).all():
            if k.bestaetigt and k.einkaufsposition_id:
                pos=s.get(Pos,k.einkaufsposition_id)
                if not pos or s.get(Einkaufsliste,pos.einkaufsliste_id).haushalt_id!=b.haushalt_id:
                    raise ValueError('Haushalt prüfen')
                q=k.zugeordnete_menge
                if pos.menge_gekauft<q:
                    raise ValueError('Bestand prüfen')
                if b.geschaeft_id:
                    ort=s.get(Einkaufsort,(pos.id,b.geschaeft_id))
                    if not ort or ort.menge<q:
                        raise ValueError('Filialmenge prüfen')
                    if ort.menge==q:s.delete(ort)
                    else:ort.menge-=q
                pos.menge_gekauft-=q
                if pos.status!='storniert':
                    pos.status=('erledigt' if pos.menge_gekauft>=pos.menge_geplant else
                                'teilweise' if pos.menge_gekauft else 'offen')
                if pos.status!='erledigt' or pos.erledigt_am==b.bestaetigt_am:
                    pos.erledigt_am=pos.erledigt_von_id=None
        s.execute(delete(Kauf).where(Kauf.kassenbon_position_id==z.id))
    s.execute(delete(Zeile).where(Zeile.kassenbon_id==b.id))
    s.execute(delete(Bon).where(Bon.id==b.id))
    s.flush()
    # Fehlende Datei wird beim Wiederanlauf nach unterbrochenem Commit toleriert.
    if p:p.unlink(missing_ok=True)
    return True


def lauf(now=None):
    now=now or datetime.now(timezone.utc)
    with Session(db.engine) as s:
        ids=s.scalars(select(Bon.id).where(Bon.hochgeladen_am<=now-timedelta(days=365))).all()
    count=errors=0
    for ident in ids:
        try:
            with Session(db.engine) as s:
                s.execute(text('BEGIN IMMEDIATE'))
                b=s.get(Bon,ident)
                if b and entfernen(s,b,now):
                    s.commit()
                    count+=1
        except Exception:
            errors+=1
    if count or errors:
        current_app.logger.warning('Bonablauf | gelöscht %d | Fehler %d',count,errors)
    return count,errors


def register(bp):
    @bp.before_app_request
    def automatisch():
        if request.endpoint in (None,'static'):return
        now=time.monotonic()
        if now<current_app.extensions.get('bon_naechster_lauf',0):return
        current_app.extensions['bon_naechster_lauf']=now+3600
        try:
            _,errors=lauf()
            if errors:current_app.extensions['bon_naechster_lauf']=now+300
        except Exception:
            current_app.extensions['bon_naechster_lauf']=now+300
            current_app.logger.error('Bonablauf fehlgeschlagen. Datenbank prüfen.')

    @bp.cli.command('bereinigen')
    def bereinigen():
        import click
        n,e=lauf()
        click.echo(f'Gelöscht {n} | Fehler {e}')
        if e:raise click.ClickException('Bonablage prüfen')

    @bp.get('/archiv')
    @login_required
    def archiv():
        try:
            hid=_query(('von','bis','ort','status','seite'))
            h=haushaltszugriff_erfordern(_benutzer_id(),hid)
            args=request.args
            shops={str(g.id):bezeichnung(g) for g in Geschaeft.query.filter_by(haushalt_id=hid)}
            q=Bon.query.filter_by(haushalt_id=hid,datei_geloescht_am=None).filter(
                Bon.loeschen_am>datetime.now(timezone.utc),Bon.dateipfad.isnot(None))
            if args.get('ort'):
                if args['ort'] not in shops:abort(400)
                q=q.filter_by(geschaeft_id=int(args['ort']))
            if args.get('status'):
                if args['status'] not in ('ja','nein'):abort(400)
                q=q.filter_by(bestaetigt=args['status']=='ja')
            for key in ('von','bis'):
                if args.get(key):
                    day=datetime.strptime(args[key],'%Y-%m-%d').date()
                    q=q.filter(Bon.einkaufsdatum>=day if key=='von' else Bon.einkaufsdatum<=day)
            page=int(args.get('seite','1'))
            if not 1<=page<=1000000:abort(400)
            rows=q.order_by(Bon.id.desc()).offset((page-1)*20).limit(21).all()
            params=args.to_dict()
            params.pop('seite',None)
            return render_template('bon_archiv.html',haushalt=h,shops=shops,params=params,
                rows=rows[:20],weiter=len(rows)>20,page=page,hid=hid)
        except ValueError:abort(400)
        except FEHLER as exc:_fehler(exc)

    @bp.get('/<int:bid>/original')
    @login_required
    def original(bid):
        try:
            hid=_query()
            haushaltszugriff_erfordern(_benutzer_id(),hid)
            b=Bon.query.filter_by(id=bid,haushalt_id=hid,datei_geloescht_am=None).filter(
                Bon.loeschen_am>datetime.now(timezone.utc)).first_or_404()
            p=pfad(b)
            if not p.is_file() or sha256(p.read_bytes()).hexdigest()!=b.datei_hash:abort(404)
            res=send_file(p,as_attachment=True,download_name='Bon'+p.suffix,conditional=False,etag=False)
            res.headers['Cache-Control']='private, no-store'
            return res
        except (ValueError,OSError):abort(404)
        except FEHLER as exc:_fehler(exc)
