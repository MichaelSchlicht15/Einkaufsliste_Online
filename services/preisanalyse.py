"""Auswertungen in EUR. Nur das Budget wird separat gespeichert."""
import calendar
import sqlite3
from collections import defaultdict
from contextlib import closing
from datetime import timedelta
from decimal import Decimal as D
from pathlib import Path


def budgetwert(root,haushalt,neu=None,alt=None):
    path=Path(root)/'monatsbudget.sqlite3'
    if not path.exists() and neu is None:return None
    path.parent.mkdir(parents=True,exist_ok=True)
    key=f'{haushalt.id}/{haushalt.erstellt_am.isoformat()}'
    with closing(sqlite3.connect(path,timeout=5)) as con,con:
        if neu is not None:
            con.execute('BEGIN IMMEDIATE')
            con.execute('CREATE TABLE IF NOT EXISTS budget (haushalt TEXT PRIMARY KEY, cent INTEGER NOT NULL CHECK(cent>0))')
        elif not con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='budget'").fetchone():
            return None
        row=con.execute('SELECT cent FROM budget WHERE haushalt=?',(key,)).fetchone()
        if neu is None:return D(row[0])/100 if row else None
        if str(row[0] if row else 0)!=alt:raise ValueError('Budget inzwischen geändert')
        if neu==0:con.execute('DELETE FROM budget WHERE haushalt=?',(key,))
        else:con.execute('INSERT OR REPLACE INTO budget VALUES (?,?)',(key,int(neu*100)))


def plan(heute,limit,belege):
    start=heute.replace(day=1)
    vorher=(start-timedelta(days=1)).replace(day=1)
    tage=calendar.monthrange(heute.year,heute.month)[1]
    resttage=tage-heute.day+1
    ist=vor=D(0)
    offen=0
    for datum,betrag in belege:
        if not datum:offen+=1
        elif start<=datum<=heute:ist+=betrag
        elif vorher<=datum<start:vor+=betrag
    prognose=ist*tage/heute.day
    d=dict(ist=ist,vor=vor,diff=ist-vor,offen=offen,limit=limit,tage=resttage,
           monat=heute.strftime('%m/%Y'),prognose=prognose)
    if limit:
        pct=ist*100/limit
        stufe=sum(pct>=n for n in (70,90,100))
        d.update(pct=pct,stufe=stufe,farbe=['#16713e','#896600','#a84b00','#ac1b2b'][stufe],
                 status=['Grün · im Budget','Gelb · beobachten','Orange · kritisch','Rot · ausgeschöpft oder überschritten'][stufe],
                 rest=limit-ist,tag=max(D(0),limit-ist)/resttage,
                 plus=max(D(0),prognose-limit),balken=min(100,max(0,int(pct))))
    return d


def analyse(bons,artikel,umrechnen,hid):
    historie=defaultdict(list)
    kategorien=defaultdict(D)
    frequenz=defaultdict(int)
    besuche=defaultdict(int)
    filialrabatt=defaultdict(D)
    monatsrabatt=defaultdict(D)
    zu=gesamt=ware=nachlass=D(0)
    rabattbons=0
    vergleich=[]
    for b in bons:
        gesamt+=b.gesamtbetrag
        besuche[b.geschaeft_id]+=1
        gesehen=set()
        rabatt=D(0)
        for z in b.positionen:
            if not z.bestaetigt or z.gesamtpreis is None:continue
            wert=z.gesamtpreis
            if z.positionsart=='rabatt':rabatt-=wert
            if z.positionsart!='artikel':continue
            ware+=wert
            a=artikel.get(z.artikel_id)
            kat=a.kategorie if a else None
            kategorien[kat.name if kat and kat.haushalt_id==hid else 'Ohne Kategorie']+=wert
            if a:gesehen.add(a.id)
            buchungen=[k for k in z.kaufzuordnungen if k.bestaetigt]
            if any(k.zusatzkauf for k in buchungen):zu+=wert
            if not (a and z.einheit and z.menge and z.menge>0):continue
            unit,q=umrechnen(z.einheit,z.menge)
            if b.einkaufsdatum:
                historie[a.id,unit].append((b.einkaufsdatum,str(b.einkaufszeit or ''),b.id,z.positionsnummer,b.geschaeft_id,wert,q))
            for k in buchungen:
                p=k.einkaufsposition
                if not p or p.artikel_id!=a.id or not p.einkaufsliste or p.einkaufsliste.haushalt_id!=hid:continue
                preis=p.preis_geplant
                if p.angebot and p.angebotspreis is not None and (not p.angebot_gueltig_bis or
                        (b.einkaufsdatum and b.einkaufsdatum<=p.angebot_gueltig_bis)):
                    preis=p.angebotspreis
                eu,faktor=umrechnen(p.einheit,D(1))
                if preis is not None and eu==unit:
                    vergleich.append((a.name,unit,preis/faktor,wert/q,wert/q-preis/faktor))
        for aid in gesehen:frequenz[aid]+=1
        if rabatt>0:
            rabattbons+=1
            nachlass+=rabatt
            filialrabatt[b.geschaeft_id]+=rabatt
            monatsrabatt[b.einkaufsdatum.strftime('%Y-%m') if b.einkaufsdatum else 'Ohne Datum']+=rabatt
    trends=[]
    for (aid,unit),hist in historie.items():
        hist.sort(key=lambda t:t[:4])
        last=hist[-1]
        aktuell=last[5]/last[6]
        alt=hist[-2][5]/hist[-2][6] if len(hist)>1 else None
        diff=aktuell-alt if alt is not None else None
        known=[x for x in hist if x[4] is not None]
        best=min(known,key=lambda x:x[5]/x[6]) if known else None
        trends.append(dict(name=artikel[aid].name,unit=unit,datum=last[0],alt=alt,aktuell=aktuell,
            vorher=hist[-2][0] if alt is not None else None,diff=diff,pct=diff*100/alt if alt else None,
            filiale=best[4] if best else None,minimum=best[5]/best[6] if best else None,
            maximum=max(x[5]/x[6] for x in hist),mittel=sum(x[5] for x in hist)/sum(x[6] for x in hist),
            potential=max(D(0),last[5]-best[5]/best[6]*last[6]) if best else None))
    sortiert=lambda m:sorted(m.items(),key=lambda x:-x[1])
    return dict(trends=sorted(trends,key=lambda t:t['name'].casefold()),vergleich=vergleich,
        rabatt=nachlass,mit=rabattbons,ohne=len(bons)-rabattbons,
        quote=nachlass*100/(gesamt+nachlass) if gesamt+nachlass>0 else None,
        filialrabatt=sortiert(filialrabatt),monatsrabatt=sorted(monatsrabatt.items(),reverse=True),
        kategorien=sortiert(kategorien),ware=ware,zu=zu,besuche=sortiert(besuche),
        frequenz=[(artikel[k].name,v) for k,v in sortiert(frequenz)])
