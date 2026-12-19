"""Bonabgleich mit unverbindlicher Vorschau und atomarer Bestätigung."""
import re
import hashlib
from decimal import Decimal as D, ROUND_HALF_UP
from difflib import SequenceMatcher
from flask import abort, request, render_template, redirect, url_for, current_app
from flask_login import login_required
from itsdangerous import URLSafeTimedSerializer, BadSignature
from sqlalchemy import text
from extensions import db
from models import (Kassenbon, KassenbonPosition, Kaufzuordnung, ArtikelAlias, Artikel,
                    Einkaufsposition, Einkaufsliste, Einkaufsort, Geschaeft, utc_now)
from routes.stammdaten import _benutzer_id, _query, FEHLER, _fehler
from services.haushalt_service import haushaltszugriff_erfordern
from services.stammdaten_service import EINHEITEN
from services.einkaufsorte import bezeichnung
from services.bon_parser import analyse


def norm(s):
    return ' '.join(re.findall(r'[a-zäöü0-9]+',s.casefold()))


def unit(s):
    return {'stk':'Stück','stueck':'Stück','stück':'Stück','l':'Liter'}.get(
        (s or '').casefold().rstrip('.'),s)


def suggest(name, positions, aliases):
    key=norm(name)
    best=[]
    for p in positions:
        names=[norm(p.artikel.name),*aliases.get(p.artikel_id,())]
        score=max(SequenceMatcher(None,key,n).ratio() for n in names)
        best.append((score,p.id))
    best.sort(reverse=True)
    if not key or not best or best[0][0]<.72:
        return '', 'Kein sicherer Treffer'
    if len(best)>1 and best[0][0]-best[1][0]<.04:
        return '', 'Mehrdeutig – bitte auswählen'
    score,pid=best[0]
    if score==1:
        return str(pid),'Name oder bestätigter Alias'
    return '',f'Ähnlich ({score:.0%}) · Position {pid} – bitte auswählen'


def num(s,places=2):
    if not re.fullmatch(r'-?[0-9]{1,7}([.,][0-9]{1,'+str(places)+'})?',s.strip()):
        raise ValueError('Zahlenformat prüfen')
    return D(s.strip().replace(',','.'))


def register(bp):
    @bp.route('/<int:bid>/abgleich', methods=['GET','POST'])
    @login_required
    def abgleich(bid):
        try:
            return handle(bid)
        except FEHLER as exc:
            db.session.rollback()
            _fehler(exc)


def handle(bid):
    uid,hid=_benutzer_id(),_query(('liste','ort'))
    f=request.form
    post=request.method=='POST'
    commit=post and f.get('aktion')=='buchen'
    if post and (any(len(f.getlist(k))!=1 for k in f) or f.get('aktion') not in ('pruefen','buchen')):
        abort(400)
    if commit:
        db.session.rollback()
        db.session.execute(text('BEGIN IMMEDIATE'))
    h=haushaltszugriff_erfordern(uid,hid)
    b=Kassenbon.query.filter_by(id=bid,haushalt_id=hid,datei_geloescht_am=None).filter(
        Kassenbon.loeschen_am>utc_now()).first_or_404()
    if b.bestaetigt or any(x.bestaetigt or x.kaufzuordnungen for x in b.positionen):
        abort(409)
    lists={str(l.id):l for l in Einkaufsliste.query.filter_by(haushalt_id=hid,status='offen')}
    stores={str(g.id):bezeichnung(g) for g in Geschaeft.query.filter_by(haushalt_id=hid,aktiv=True)}
    lid,gid=request.args.get('liste',''),request.args.get('ort','')
    ctx=dict(haushalt=h,b=b,lists=lists,stores=stores,lid=lid,gid=gid,hid=hid)
    def page(**kwargs):
        return render_template('bon_abgleich.html',**ctx,**kwargs)
    if not lid and not gid and not post:
        return page()
    if lid not in lists or gid not in stores:
        abort(409 if post else 404)
    l=lists[lid]
    ps={str(p.id):p for p in Einkaufsposition.query.join(Artikel).filter(
        Einkaufsposition.einkaufsliste_id==l.id, Artikel.haushalt_id==hid,
        Einkaufsposition.status.in_(['offen','teilweise']),Artikel.aktiv.is_(True))}
    aliases={}
    for a in ArtikelAlias.query.join(Artikel).filter(Artikel.haushalt_id==hid,
            ArtikelAlias.bestaetigt.is_(True), db.or_(ArtikelAlias.geschaeft_id==int(gid),
            ArtikelAlias.geschaeft_id.is_(None))):
        aliases.setdefault(a.artikel_id,[]).append(norm(a.aliasname))
    items=sorted(b.positionen,key=lambda x:x.positionsnummer)
    if not items:
        items=[KassenbonPosition(**r) for r in analyse(b.ocr_text or '')['rows']]
    if not items or len(items)>100:
        return page(error='Für den Abgleich werden 1 bis 100 erkannte Zeilen benötigt.')
    state=[uid,hid,bid,lid,gid,l.name,stores[gid],b.ocr_text,b.gesamtbetrag,
           [(k,p.artikel_id,p.artikel.name,p.menge_geplant,p.menge_gekauft,p.einheit) for k,p in sorted(ps.items())],
           [(x.id,x.original_bezeichnung,x.gesamtpreis,x.menge,x.einheit,x.positionsart) for x in items]]
    digest=lambda v:hashlib.sha256(repr(v).encode()).hexdigest()
    signer=URLSafeTimedSerializer(current_app.secret_key,salt='bon-v1')
    version=digest(state)
    if post:
        try:
            if signer.loads(f.get('stand',''),max_age=1800)!=version:abort(409)
        except BadSignature:abort(409)
    rows=[]
    for i,x in enumerate(items):
        key,hint=suggest(x.original_bezeichnung,ps.values(),aliases) if x.positionsart=='artikel' else ('','Nebenposition')
        if key and unit(x.einheit)!=unit(ps[key].einheit):
            key,hint='','Einheit abweichend'
        defaults=dict(name=x.original_bezeichnung,qty=str(x.menge or 1),unit=unit(x.einheit) or 'Stück',
                      price=str(x.gesamtpreis if x.gesamtpreis is not None else ''),kind=x.positionsart,
                      target=key,learn='')
        rows.append(dict(i=i,hint=hint,**{k:f.get(k+str(i),'') if post else v for k,v in defaults.items()}))
    total=f.get('total','') if post else str(b.gesamtbetrag if b.gesamtbetrag is not None else '')
    ctx.update(rows=rows,ps=ps,total=total,stand=signer.dumps(version),units=EINHEITEN)
    if not post:return page()
    amounts={}
    values=[]
    try:
        for r in rows:
            name=r['name'].strip()
            q,price=num(r['qty'],3),num(r['price'])
            kind,k=r['kind'],r['target']
            if not norm(name) or len(name)>255 or len(norm(name))>255 or q<=0 or r['unit'] not in EINHEITEN:
                raise ValueError('Name, Menge oder Einheit prüfen.')
            if kind not in ('artikel','rabatt','pfand','retoure','sonstiges') or (kind=='artikel' and price<0) or (kind in ('rabatt','retoure') and price>0):
                raise ValueError('Positionsart und Vorzeichen prüfen.')
            if kind=='artikel' and k!='extra':
                if k not in ps:raise ValueError('Jeden Artikel zuordnen oder Zusatzkauf wählen.')
                if unit(ps[k].einheit)!=r['unit']:raise ValueError('Einheit passt nicht zur Liste.')
                amounts[k]=amounts.get(k,D(0))+q
            elif kind!='artikel' and k:
                raise ValueError('Nebenpositionen ohne Zuordnung lassen.')
            if r['learn'] and k not in ps:raise ValueError('Alias benötigt eine Listenposition.')
            each=(price/q).quantize(D('.0001'),rounding=ROUND_HALF_UP)
            if abs(each)>=10**8:raise ValueError('Einzelpreis zu groß.')
            values.append((name,q,price,each,kind,k))
        amount=num(total)
        if sum(v[2] for v in values)!=amount:raise ValueError('Positionssumme und Bonsumme stimmen nicht überein.')
        summary=[]
        for k,q in amounts.items():
            p=ps[k]
            new=p.menge_gekauft+q
            if new>D('999999999.999'):raise ValueError('Menge zu groß.')
            summary.append((p,new,max(D(0),new-p.menge_geplant)))
    except ValueError as exc:
        if commit:abort(409)
        return page(error=str(exc)),400
    proof=digest((version,rows,total))
    over=any(v>0 for _,_,v in summary)
    if not commit:
        return page(proof=signer.dumps(proof),summary=summary,over=over)
    try:
        if signer.loads(f.get('proof',''),max_age=1800)!=proof:abort(409)
    except BadSignature:abort(409)
    if f.get('ok')!='ja' or (over and f.get('mehr')!='ja'):abort(400)
    now=utc_now()
    for x,r,(name,q,price,each,kind,k) in zip(items,rows,values):
        if x.id is None:b.positionen.append(x)
        x.original_bezeichnung=name
        x.menge,x.einheit,x.einzelpreis,x.gesamtpreis=q,r['unit'],each,price
        x.positionsart,x.rabatt,x.bestaetigt=kind,-price if kind=='rabatt' else 0,True
        if kind!='artikel':continue
        p=ps.get(k)
        x.artikel_id=p.artikel_id if p else None
        x.kaufzuordnungen.append(Kaufzuordnung(einkaufsposition_id=p.id if p else None,
            zugeordnete_menge=q,zugeordneter_betrag=price,zuordnungsart='manuell',
            zusatzkauf=p is None,bestaetigt=True,bestaetigt_von_id=uid,bestaetigt_am=now))
        if p and r['learn']:
            a=ArtikelAlias.query.filter_by(artikel_id=p.artikel_id,geschaeft_id=int(gid),alias_normalisiert=norm(name)).first()
            if not a:
                a=ArtikelAlias(artikel_id=p.artikel_id,geschaeft_id=int(gid),aliasname=name,
                               alias_normalisiert=norm(name),quelle='ocr',verwendungen=0)
                db.session.add(a)
            a.bestaetigt=True
            a.verwendungen+=1
    for p,new,excess in summary:
        loc=db.session.get(Einkaufsort,(p.id,int(gid)))
        if loc:loc.menge+=new-p.menge_gekauft
        else:db.session.add(Einkaufsort(position_id=p.id,geschaeft_id=int(gid),menge=new-p.menge_gekauft))
        p.menge_gekauft=new
        p.status='erledigt' if new>=p.menge_geplant else 'teilweise'
        if p.status=='erledigt':p.erledigt_am,p.erledigt_von_id=now,uid
    l.aktualisiert_am=now
    b.geschaeft_id,b.gesamtbetrag,b.bestaetigt,b.bestaetigt_am,b.ocr_status=int(gid),amount,True,now,'bestaetigt'
    db.session.commit()
    return redirect(url_for('bons.liste',haushalt_id=hid),303)
