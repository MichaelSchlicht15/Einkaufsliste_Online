"""Gemeinsame Auswahl und Kennzahlen für Web, Excel und CSV."""
from datetime import date,timedelta
from decimal import Decimal as D
from types import SimpleNamespace
from collections import defaultdict
from flask import abort

PERIODS={'':'Eigener Zeitraum / alle','monat':'Dieser Monat','vor':'Vormonat','30':'Letzte 30 Tage','90':'Letzte 90 Tage','12':'Letzte 12 Monate'}
FIELDS=('von','bis','ort','zeit','kat','art','rabatt','extra')


def zeitraum(args,today):
    key=args.get('zeit','')
    if key not in PERIODS:abort(400)
    start=today.replace(day=1)
    if key=='monat':return start,today
    if key=='vor':
        end=start-timedelta(days=1)
        return end.replace(day=1),end
    if key in ('30','90'):return today-timedelta(days=int(key)-1),today
    if key=='12':
        try:prev=today.replace(year=today.year-1)
        except ValueError:prev=today.replace(year=today.year-1,day=28)
        return prev+timedelta(days=1),today
    return tuple(date.fromisoformat(args[k]) if args.get(k) else None for k in ('von','bis'))


def extra(z):
    return any(k.zusatzkauf and k.bestaetigt for k in z.kaufzuordnungen)


def auswahl(bons,artikel,hid,args):
    cats={'0':'Ohne Kategorie'}
    mapping={}
    for aid,a in artikel.items():
        c=a.kategorie
        if c and c.haushalt_id==hid:
            cats[str(c.id)]=c.name
            mapping[aid]=str(c.id)
    kat,art,reb,add=[args.get(k,'') for k in ('kat','art','rabatt','extra')]
    if (kat and kat not in cats) or (art and art not in {str(k) for k in artikel}) or reb not in ('','1') or add not in ('','1'):abort(400)
    teil=bool(kat or art or add)
    result=[]
    for b in bons:
        rows=[z for z in b.positionen if z.bestaetigt and z.gesamtpreis is not None]
        if reb and not any(z.positionsart=='rabatt' and z.gesamtpreis<0 for z in rows):continue
        if teil:
            rows=[z for z in rows if z.positionsart=='artikel' and (not kat or mapping.get(z.artikel_id,'0')==kat)
                  and (not art or str(z.artikel_id)==art) and (not add or extra(z))]
            if not rows:continue
            b=SimpleNamespace(id=b.id,einkaufsdatum=b.einkaufsdatum,einkaufszeit=b.einkaufszeit,geschaeft_id=b.geschaeft_id,
                positionen=rows,gesamtbetrag=sum(z.gesamtpreis for z in rows))
        result.append(b)
    return result,cats,mapping,teil


def linie(points):
    if not points:return []
    lo=min(v for _,v in points)
    hi=max(v for _,v in points)
    return [(round(12+376*i/(len(points)-1),2) if len(points)>1 else 200,
             round(120-100*float((v-lo)/(hi-lo)),2) if hi!=lo else 70,k,v)
            for i,(k,v) in enumerate(points)]


def ring(pairs):
    colors=['#ff963f','#65d7c5','#a89aff','#f8d46e','#7eb9ff','#eb8dac','#94b291']
    values=[(k,v) for k,v in pairs if v>0]
    if len(values)>7:values=values[:6]+[('Weitere',sum(v for k,v in values[6:]))]
    total=sum(v for _,v in values)
    start=0
    out=[]
    for i,(name,v) in enumerate(values):
        n=float(v*100/total)
        out.append((name,v,colors[i],round(start,5),round(n,5)))
        start+=n
    return out


def daten(bons,artikel,shops,cats,mapping,b,d,x,basis,teil,von,bis,labels):
    def shop(g):return shops.get(str(g),'Ohne Filiale')
    def item(aid):return artikel[aid].name if aid in artikel else 'Ohne Zuordnung'
    history=defaultdict(list)
    rows=[]
    for bon in sorted(bons,key=lambda t:(t.einkaufsdatum or date.min,str(t.einkaufszeit or ''),t.id)):
        for z in sorted(bon.positionen,key=lambda z:z.positionsnummer):
            if not z.bestaetigt or z.gesamtpreis is None:continue
            name=item(z.artikel_id) if z.artikel_id in artikel else z.original_bezeichnung
            rows.append([bon.einkaufsdatum,bon.id,shop(bon.geschaeft_id),z.positionsnummer,z.positionsart,name,
                         cats[mapping.get(z.artikel_id,'0')] if z.positionsart=='artikel' else None,
                         z.menge,z.einheit,z.einzelpreis,z.gesamtpreis,'Ja' if extra(z) else 'Nein'])
            if z.positionsart=='artikel' and z.artikel_id in artikel and bon.einkaufsdatum and z.menge and z.menge>0 and z.einheit:
                u,q=basis(z.einheit,z.menge)
                history[z.artikel_id,u].append((bon.einkaufsdatum,shop(bon.geschaeft_id),z.gesamtpreis/q))
    potential=sum((t['potential'] or D(0) for t in x['trends']),D(0))
    shopsums=[(shop(g),v) for g,v in d['filialen']]
    splits=[('Listenartikel',x['ware']-x['zu']),('Zusatzkäufe',x['zu'])]
    months=[(m or 'Ohne Datum',v) for m,v in reversed(d['monate'])]
    prices=[[item(a),u,dt,g,v] for (a,u),hist in history.items() for dt,g,v in hist]
    tables={
      'Übersicht':[['Kennzahl','Wert'],['Auswahl',labels],['Von',von],['Bis',bis],['Betrag EUR',d['summe']],['Bons',d['anzahl']],
        ['Durchschnitt EUR',d['mittel']],['Potenzial letzte Käufe EUR',potential],['Zusatzkäufe EUR',x['zu']],
        ['Basis','Ausgewählte Artikelzeilen' if teil else 'Bestätigte EUR-Bons']],
      'Monatsauswertung':[['Monat','Betrag EUR']]+months,
      'Kategorien':[['Kategorie','Artikelwert EUR','Anteil %']]+[(k,v,v*100/x['ware'] if x['ware'] else None) for k,v in x['kategorien']],
      'Geschäfte':[['Filiale','Betrag EUR','Bons']]+[(shop(g),v,dict(x['besuche']).get(g,0)) for g,v in d['filialen']],
      'Artikelpreise':[['Artikel','Einheit','Filiale','Min EUR','Mittel EUR','Max EUR','Zeilen']]+[(n,u,shop(g),lo,av,hi,c) for n,u,g,lo,av,hi,c in d['preise']],
      'Preisentwicklung':[['Artikel','Einheit','Datum','Filiale','Preis EUR']]+prices,
      'Rabatte':[['Ebene','Gruppe','Rabatt EUR']]+([('Hinweis','Bei Positionsfiltern ausgeblendet',None)] if teil else
        [('Gesamt','Alle',x['rabatt'])]+[('Monat',k,v) for k,v in x['monatsrabatt']]+[('Filiale',shop(g),v) for g,v in x['filialrabatt']]),
      'Budget':[['Gesamthaushalt',b['monat']],['Budget EUR',b['limit']],['Ausgaben EUR',b['ist']],['Rest EUR',b.get('rest')],
        ['Verbrauch %',b.get('pct')],['Ampel',b.get('status')],['Prognose EUR',b['prognose']],['Tagesbudget EUR',b.get('tag')]],
      'Einkaufspositionen':[['Datum','Bon-ID','Filiale','Position','Art','Artikel','Kategorie','Menge','Einheit','Einzelpreis EUR','Zeilenbetrag EUR','Zusatzkauf']]+rows}
    highest=max([v for _,v in x['monatsrabatt']]+[D('.01')])
    return dict(tab=tables,rows=rows,potential=potential,months=linie([(m,v) for m,v in months if m!='Ohne Datum']),
        cats=ring(x['kategorien']),splits=ring(splits),bars=[('Filialen',shopsums,True),('Häufige Artikel',x['frequenz'],False)],
        history=[(item(a),u,linie([(dt.strftime('%d.%m.%Y')+' · '+g,v) for dt,g,v in hist])) for (a,u),hist in history.items()],
        discounts=[(k,v,int(v*100/highest)) for k,v in reversed(x['monatsrabatt'])])
