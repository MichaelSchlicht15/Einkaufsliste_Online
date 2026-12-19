from sqlalchemy import inspect, select
from models import Einkaufsort, Geschaeft, Einkaufsposition


def bereit(s):
    return inspect(s.connection()).has_table('einkaufsorte')


def bezeichnung(g):
    return ' · '.join(v for v in (g.name, g.filiale, g.strasse, g.hausnummer,
        g.postleitzahl, g.ort, g.land if g.land != 'Deutschland' else None) if v)


def verteilung(s, lid, hid):
    if not bereit(s):
        return None
    daten = {}
    q = (select(Einkaufsort, Geschaeft)
         .join(Einkaufsposition, Einkaufsposition.id == Einkaufsort.position_id)
         .join(Geschaeft, Geschaeft.id == Einkaufsort.geschaeft_id)
         .where(Einkaufsposition.einkaufsliste_id == lid, Geschaeft.haushalt_id == hid)
         .order_by(Geschaeft.name, Geschaeft.id))
    for ort, g in s.execute(q):
        daten.setdefault(ort.position_id, []).append(dict(
            id=g.id, name=bezeichnung(g), menge=ort.menge, aktiv=g.aktiv))
    return daten
