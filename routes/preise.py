"""Haushaltsbezogene Live-Auswertung ohne zusätzliche Preisablage."""
from collections import defaultdict
from datetime import date
from decimal import Decimal as D, ROUND_HALF_UP
import sqlite3,re
from flask import current_app
from models import Haushalt,KassenbonPosition
from services.preisanalyse import budgetwert,plan,analyse
from flask import Blueprint, request, render_template, redirect, url_for, abort
from flask_login import login_required
from sqlalchemy.orm import selectinload
from models import Artikel, Geschaeft, Kassenbon, utc_now
from services.einkaufsorte import bezeichnung
from services.haushalt_service import aktive_haushalte, haushaltszugriff_erfordern
from routes.stammdaten import _benutzer_id, _query, FEHLER, _fehler

bp=Blueprint('preise',__name__,url_prefix='/preise')


def format_euro(x,stellen=2):
    rounded=D(x).quantize(D(1).scaleb(-stellen),rounding=ROUND_HALF_UP)
    return format(rounded,',.'+str(stellen)+'f').translate(str.maketrans(',.','.,'))+' €'


def basis(einheit,menge):
    u=(einheit or '').strip().casefold().rstrip('.')
    if u in ('g','ml'):
        return ('kg' if u=='g' else 'Liter'),menge/1000
    return {'l':'Liter','liter':'Liter','kg':'kg','stk':'Stück','stück':'Stück','stueck':'Stück'}.get(u,einheit),menge


def auswerten(bons,namen):
    monate,filialen=defaultdict(D),defaultdict(D)
    gruppen=defaultdict(list)
    summe=rabatt=pfand=retoure=D(0)
    anzahl=ohne_datum=ohne_artikel=0
    for b in bons:
        anzahl+=1
        summe+=b.gesamtbetrag
        monate[b.einkaufsdatum.strftime('%Y-%m') if b.einkaufsdatum else '']+=b.gesamtbetrag
        ohne_datum+=int(not b.einkaufsdatum)
        filialen[b.geschaeft_id]+=b.gesamtbetrag
        for z in b.positionen:
            if not z.bestaetigt or z.gesamtpreis is None:continue
            if z.positionsart=='rabatt':rabatt+=z.gesamtpreis
            if z.positionsart=='pfand':pfand+=z.gesamtpreis
            if z.positionsart=='retoure':retoure+=z.gesamtpreis
            if z.positionsart!='artikel':continue
            if z.artikel_id not in namen or not z.einheit or not z.menge or z.menge<=0:
                ohne_artikel+=1
                continue
            unit,q=basis(z.einheit,z.menge)
            gruppen[z.artikel_id,unit,b.geschaeft_id].append((z.gesamtpreis,q))
    preise=[]
    for (aid,unit,gid),werte in gruppen.items():
        einzel=[v/q for v,q in werte]
        mittel=sum(v for v,q in werte)/sum(q for v,q in werte)
        preise.append((namen[aid],unit,gid,min(einzel),mittel,max(einzel),len(werte)))
    preise.sort(key=lambda r:(r[0].casefold(),r[1],r[4]))
    return dict(anzahl=anzahl,summe=summe,mittel=summe/anzahl if anzahl else None,
        monate=sorted(monate.items(),reverse=True),filialen=sorted(filialen.items(),key=lambda x:-x[1]),
        rabatt=rabatt,pfand=pfand,retoure=retoure,preise=preise,
        ohne_datum=ohne_datum,ohne_artikel=ohne_artikel)


from services.preisdashboard import PERIODS,FIELDS,zeitraum,auswahl,daten
from services.preisexport import download


@bp.post('/export')
@login_required
def export():
    if len(request.form.getlist('typ'))!=1 or request.form['typ'] not in ('xlsx','csv') or not request.args:abort(400)
    return index()


@bp.get('/')
@login_required
def index():
    uid=_benutzer_id()
    try:
        if not request.args:
            hs=aktive_haushalte(uid)
            if len(hs)==1:return redirect(url_for('preise.index',haushalt_id=hs[0].haushalt_id))
            return render_template('preise.html',auswahl=hs)
        hid=_query(FIELDS)
        h=haushaltszugriff_erfordern(uid,hid)
        shops={str(g.id):bezeichnung(g) for g in Geschaeft.query.filter_by(haushalt_id=hid)}
        artikel={a.id:a for a in Artikel.query.options(selectinload(Artikel.kategorie)).filter_by(haushalt_id=hid)}
        namen={k:v.name for k,v in artikel.items()}
        von,bis=zeitraum(request.args,date.today())
        if von and bis and von>bis:abort(400)
        ort=request.args.get('ort','')
        q=Kassenbon.query.options(selectinload(Kassenbon.positionen)).filter_by(
            haushalt_id=hid,bestaetigt=True,ocr_status='bestaetigt',datei_geloescht_am=None).filter(
                Kassenbon.loeschen_am>utc_now(),Kassenbon.gesamtbetrag.isnot(None),Kassenbon.waehrung=='EUR')
        limit=budgetwert(current_app.instance_path,Haushalt.query.filter_by(id=hid).one())
        b=plan(date.today(),limit,q.with_entities(Kassenbon.einkaufsdatum,Kassenbon.gesamtbetrag).all())
        if ort:
            if ort not in shops:abort(400)
            q=q.filter_by(geschaeft_id=int(ort))
        if von:q=q.filter(Kassenbon.einkaufsdatum>=von)
        if bis:q=q.filter(Kassenbon.einkaufsdatum<=bis)
        bons=q.options(selectinload(Kassenbon.positionen).selectinload(KassenbonPosition.kaufzuordnungen)).all()
        bons,cats,mapping,teil=auswahl(bons,artikel,hid,request.args)
        x=analyse(bons,artikel,basis,hid)
        d=auswerten(bons,namen)
        choices={str(k):v for k,v in namen.items()}
        labels=' · '.join([shops.get(ort,'Alle Filialen'),cats.get(request.args.get('kat'),'Alle Kategorien'),
            choices.get(request.args.get('art'),'Alle Artikel')]+(['Rabattbons'] if request.args.get('rabatt') else [])+
            (['Zusatzkäufe'] if request.args.get('extra') else []))
        chart=daten(bons,artikel,shops,cats,mapping,b,d,x,basis,teil,von,bis,labels)
        if request.method=='POST':return download(chart['tab'],request.form['typ'])
        return render_template('preise.html',b=b,stand=int((limit or 0)*100),x=x,haushalt=h,shops=shops,ort=ort,von=von,bis=bis,
            euro=format_euro,d=d,chart=chart,periods=PERIODS,choices=choices,cats=cats,teil=teil,labels=labels)
    except (OSError,sqlite3.Error):abort(503)
    except ValueError:abort(400)
    except FEHLER as exc:_fehler(exc)


@bp.after_request
def privat(response):
    response.headers['Cache-Control']='private, no-store'
    return response

@bp.post('/budget')
@login_required
def budget():
    try:
        hid=_query()
        haushaltszugriff_erfordern(_benutzer_id(),hid,administrator=True)
        f=request.form
        if any(len(f.getlist(k))!=1 for k in f) or set(f)-{'aktion','stand','betrag','csrf_token'}:abort(400)
        if f.get('aktion')=='entfernen':
            wert=D(0)
        elif f.get('aktion')=='speichern' and re.fullmatch(r'[0-9]{1,7}([.,][0-9]{1,2})?',f.get('betrag','').strip()):
            wert=D(f['betrag'].strip().replace(',','.'))
            if wert<=0:abort(400)
        else:abort(400)
        budgetwert(current_app.instance_path,Haushalt.query.filter_by(id=hid).one(),wert,f.get('stand'))
        return redirect(url_for('preise.index',haushalt_id=hid),303)
    except ValueError:abort(409,description='Budget hat sich geändert. Seite neu laden.')
    except (OSError,sqlite3.Error):abort(503)
    except FEHLER as exc:_fehler(exc)
