"""Geschäfte pro Haushalt. Schreibzugriffe laufen unter BEGIN IMMEDIATE."""
import re
from decimal import Decimal
from sqlalchemy import select
from models import Geschaeft, Einkaufsposition, ArtikelAlias, Kassenbon
from services.haushalt_service import HaushaltsBerechtigungsfehler
from services.einkaufslisten_service import (
    _transaktion, _zugriff_erfordern, EinkaufslistenValidierungsfehler as Fehler,
    EinkaufslistenKonflikt as Konflikt, EinkaufslistenNichtGefunden as Fehlt)
from services.stammdaten_service import _text, _norm, _version_pruefen
from hashlib import sha256

felder = dict(name=150, filiale=150, strasse=150, hausnummer=20,
              postleitzahl=20, ort=100, land=100, breitengrad=12, laengengrad=12)


def lesen(d):
    if set(d) != set(felder):
        raise Fehler('Formular unvollständig.')
    x = {k: _text(d[k], n, k == 'name') or None for k, n in felder.items()}
    if bool(x['breitengrad']) != bool(x['laengengrad']):
        raise Fehler('Beide Koordinaten angeben oder beide leer lassen.')
    for key, limit in [('breitengrad', 90), ('laengengrad', 180)]:
        if x[key]:
            if not re.fullmatch(r'[+-]?[0-9]{1,3}([.,][0-9]{1,6})?', x[key]):
                raise Fehler('Koordinaten als Dezimalzahl mit maximal sechs Nachkommastellen eingeben.')
            x[key] = Decimal(x[key].replace(',', '.'))
            if abs(x[key]) > limit:
                raise Fehler(f'{key.capitalize()} muss zwischen −{limit} und {limit} liegen.')
    return x


def daten(g):
    d = {k: getattr(g, k) for k in felder}
    d.update(id=g.id, aktiv=g.aktiv)
    d['version'] = sha256(repr((g.haushalt_id, g.erstellt_am, d)).encode()).hexdigest()
    return d


def verwalten(uid, hid, aktion='liste', ident=None, form=None, suche='', sicht='aktiv'):
    with _transaktion(schreibend=form is not None) as s:
        admin = _zugriff_erfordern(s, uid, hid) == 'administrator'
        q = select(Geschaeft).where(Geschaeft.haushalt_id == hid)
        if aktion == 'liste' and form is None:
            if sicht not in ('aktiv', 'inaktiv', 'alle'):
                raise Fehler('Ungültiger Filter.')
            wort = _norm(_text(suche, 200))
            return [daten(g) for g in s.scalars(q.order_by(Geschaeft.name, Geschaeft.filiale, Geschaeft.id))
                    if (sicht == 'alle' or g.aktiv == (sicht == 'aktiv'))
                    and wort in _norm(' '.join(getattr(g, k) or '' for k in list(felder)[:7]))]
        if not admin:
            raise HaushaltsBerechtigungsfehler('Nur für Administratoren.')
        if aktion == 'neu' and ident is None:
            if form is None:
                return dict(land='Deutschland', version='')
            if form['version']:
                raise Fehler('Ungültige Version.')
            g = Geschaeft(haushalt_id=hid)
        else:
            g = s.scalar(q.where(Geschaeft.id == ident))
            if g is None:
                raise Fehlt('Geschäft fehlt.')
            if form is None:
                return daten(g)
            _version_pruefen(form['version'], daten(g)['version'])
        if aktion in ('neu', 'bearbeiten'):
            x = lesen({k: form[k] for k in felder})
            for alt in s.scalars(q):
                if alt.id == ident or _norm(alt.name) != _norm(x['name']):
                    continue
                adresse = ('strasse','hausnummer','postleitzahl','ort','land')
                gleich = all(_norm(getattr(alt,k)) == _norm(x[k]) for k in adresse)
                if (_norm(alt.filiale) == _norm(x['filiale']) and (gleich or x['filiale'])) or (
                        gleich and x['strasse'] and x['hausnummer'] and (x['ort'] or x['postleitzahl'])):
                    raise Konflikt('Diese Filiale existiert bereits. Auch deaktivierte Einträge prüfen.')
            for k, v in x.items():
                setattr(g, k, v)
            s.add(g)
        elif aktion in ('aktivieren', 'deaktivieren'):
            g.aktiv = aktion == 'aktivieren'
        elif aktion == 'loeschen':
            if form.get('bestaetigt') != 'ja':
                raise Fehler('Bitte Löschung bestätigen.')
            for col in (Einkaufsposition.geplantes_geschaeft_id, Kassenbon.geschaeft_id, ArtikelAlias.geschaeft_id):
                if s.scalar(select(col).where(col == ident).limit(1)) is not None:
                    raise Konflikt('Dieses Geschäft wird verwendet. Bitte stattdessen deaktivieren.')
            from services.einkaufsorte import bereit, Einkaufsort
            if bereit(s) and s.scalar(select(Einkaufsort.position_id).where(
                    Einkaufsort.geschaeft_id == ident).limit(1)) is not None:
                raise Konflikt('Hier wurde eingekauft. Bitte stattdessen deaktivieren.')
            s.delete(g)
        else:
            raise Fehler('Ungültige Aktion.')
