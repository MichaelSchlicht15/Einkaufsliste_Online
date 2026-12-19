"""Phase 6.5.6: haushaltsbezogene Artikel, Kategorien und Listenpositionen."""
import hashlib
import hmac
import re
import unicodedata
from sqlalchemy import select
from decimal import Decimal
from models import Kaufzuordnung
from models import Artikel, Kategorie, Einkaufsposition, utc_now
from services.haushalt_service import HaushaltsBerechtigungsfehler, _gueltige_id
from services.einkaufslisten_service import (
    _transaktion, _zugriff_erfordern, _verwaltungsdaten,
    EinkaufslistenValidierungsfehler, EinkaufslistenKonflikt,
    EinkaufslistenNichtGefunden,
)

FELDER = {
    'kategorie': {'name': 100, 'beschreibung': 255, 'symbol': 50, 'sortierung': 4},
    'artikel': {'name': 200, 'marke': 100, 'barcode': 50,
                'standard_einheit': 30, 'beschreibung': 2000, 'kategorie_id': 19},
}
MODELLE = {'kategorie': Kategorie, 'artikel': Artikel}


def _text(wert, maxlen, pflicht=False, mehrzeilig=False):
    if not isinstance(wert, str):
        raise EinkaufslistenValidierungsfehler('Ungültiger Textwert.')
    wert = unicodedata.normalize('NFC', wert.replace('\r\n', '\n').replace('\r', '\n')).strip()
    if (pflicht and not wert) or len(wert) > maxlen:
        raise EinkaufslistenValidierungsfehler(f'Pflichtfeld oder maximale Länge ({maxlen} Zeichen) beachten.')
    if any(unicodedata.category(z) in ('Cc', 'Cs') and not (mehrzeilig and z in '\n\t') for z in wert):
        raise EinkaufslistenValidierungsfehler('Unzulässige Steuerzeichen.')
    return wert


def _norm(wert):
    return ' '.join(unicodedata.normalize('NFKC', wert or '').casefold().split())


def _id(wert):
    if not isinstance(wert, str) or re.fullmatch(r'[1-9][0-9]{0,18}', wert) is None or int(wert) > 2**63-1:
        raise EinkaufslistenValidierungsfehler('Ungültige ID.')
    return int(wert)


def _modell(art):
    if art not in MODELLE:
        raise EinkaufslistenNichtGefunden('Unbekannte Stammdatenart.')
    return MODELLE[art]


def _zeile(sitzung, art, hid, ident):
    m = _modell(art)
    if not _gueltige_id(ident):
        raise EinkaufslistenNichtGefunden('Datensatz nicht gefunden.')
    obj = sitzung.scalar(select(m).where(m.haushalt_id == hid, m.id == ident))
    if obj is None:
        raise EinkaufslistenNichtGefunden('Datensatz nicht gefunden.')
    return obj


def _daten(obj, art):
    d = {key: getattr(obj, key) for key in FELDER[art]}
    d.update(id=obj.id, aktiv=obj.aktiv, haushalt_id=obj.haushalt_id)
    # Zeitstempel bei Artikeln gehört zur Identität, auch bei gleicher ID.
    v = (d, getattr(obj, 'erstellt_am', None))
    d['version'] = hashlib.sha256(repr(v).encode('utf-8')).hexdigest()
    return d


def _alle(sitzung, art, hid):
    m = _modell(art)
    return sitzung.scalars(select(m).where(m.haushalt_id == hid)).all()


def _version_pruefen(version, erwartet):
    if not isinstance(version, str) or re.fullmatch(r'[a-f0-9]{64}', version) is None:
        raise EinkaufslistenValidierungsfehler('Ungültige Formularversion.')
    if not hmac.compare_digest(version, erwartet):
        raise EinkaufslistenKonflikt('Datensatz wurde inzwischen geändert. Bitte neu laden.')


def _eingaben(sitzung, art, hid, felder):
    if set(felder) != set(FELDER[art]):
        raise EinkaufslistenValidierungsfehler('Ungültige Formularfelder.')
    d = {k: _text(felder[k], n, pflicht=k in ('name', 'standard_einheit', 'sortierung'),
                  mehrzeilig=k == 'beschreibung') for k, n in FELDER[art].items()}
    if art == 'kategorie':
        if re.fullmatch(r'[0-9]{1,4}', d['sortierung']) is None:
            raise EinkaufslistenValidierungsfehler('Sortierung muss zwischen 0 und 9999 liegen.')
        d['sortierung'] = int(d['sortierung'])
    else:
        ident = _id(d['kategorie_id']) if d['kategorie_id'] else None
        if ident is not None:
            kat = _zeile(sitzung, 'kategorie', hid, ident)
            if not kat.aktiv:
                raise EinkaufslistenKonflikt('Bitte eine aktive Kategorie wählen.')
        d['kategorie_id'] = ident
    for k in ('marke', 'barcode', 'beschreibung', 'symbol'):
        if k in d and not d[k]:
            d[k] = None
    return d


def _duplikat(sitzung, art, hid, d, ident):
    for obj in _alle(sitzung, art, hid):
        if obj.id == ident:
            continue
        gleicher_name = _norm(obj.name) == _norm(d['name'])
        if art == 'kategorie' and gleicher_name:
            raise EinkaufslistenKonflikt('Diese Kategorie existiert bereits (ggf. deaktiviert).')
        if art == 'artikel':
            if d['barcode'] and _norm(obj.barcode) == _norm(d['barcode']):
                raise EinkaufslistenKonflikt('Dieser Barcode ist bereits vergeben.')
            if gleicher_name and _norm(obj.marke) == _norm(d['marke']):
                raise EinkaufslistenKonflikt('Artikel mit diesem Namen und dieser Marke existiert bereits.')


def katalog(benutzer_id, hid, suche='', kategorie_id=None, sicht='aktiv'):
    suche = _norm(_text(suche, 200))
    if sicht not in ('aktiv', 'inaktiv', 'alle'):
        raise EinkaufslistenValidierungsfehler('Ungültiger Filter.')
    with _transaktion() as s:
        rolle = _zugriff_erfordern(s, benutzer_id, hid)
        kats = [_daten(k, 'kategorie') for k in _alle(s, 'kategorie', hid)]
        kats.sort(key=lambda k: (k['sortierung'], _norm(k['name']), k['id']))
        lookup = {k['id']: k for k in kats}
        if kategorie_id is not None and kategorie_id not in lookup:
            raise EinkaufslistenNichtGefunden('Kategorie nicht gefunden.')
        artikel = []
        for a in _alle(s, 'artikel', hid):
            d = _daten(a, 'artikel')
            if a.kategorie_id is not None and a.kategorie_id not in lookup:
                raise EinkaufslistenKonflikt('Ungültige Kategoriezuordnung.')
            d['kategorie'] = lookup.get(a.kategorie_id, {}).get('name', 'Ohne Kategorie')
            if (sicht == 'aktiv' and not a.aktiv) or (sicht == 'inaktiv' and a.aktiv):
                continue
            if kategorie_id is not None and a.kategorie_id != kategorie_id:
                continue
            if suche and suche not in _norm(' '.join(str(d[k] or '') for k in ('name','marke','barcode','beschreibung','kategorie'))):
                continue
            artikel.append(d)
        artikel.sort(key=lambda a: (_norm(a['name']), _norm(a['marke']), a['id']))
        return {'artikel': artikel, 'kategorien': kats, 'administrator': rolle == 'administrator'}


def formular_daten(benutzer_id, hid, art, ident=None):
    _modell(art)
    with _transaktion() as s:
        _zugriff_erfordern(s, benutzer_id, hid)
        kats = [_daten(k, 'kategorie') for k in _alle(s, 'kategorie', hid) if k.aktiv]
        kats.sort(key=lambda k: (k['sortierung'], _norm(k['name']), k['id']))
        if ident is None:
            d = dict.fromkeys(FELDER[art], '')
            d.update(version='')
            if art == 'kategorie': d['sortierung'] = '0'
            else: d['standard_einheit'] = 'Stueck'
        else:
            obj = _zeile(s, art, hid, ident)
            if not obj.aktiv:
                raise EinkaufslistenKonflikt('Deaktivierte Stammdaten zuerst reaktivieren.')
            d = _daten(obj, art)
        return d, kats


def speichern(benutzer_id, hid, art, ident, version, felder):
    m = _modell(art)
    with _transaktion(schreibend=True) as s:
        _zugriff_erfordern(s, benutzer_id, hid)
        if ident is None:
            if version != '':
                raise EinkaufslistenValidierungsfehler('Unerwartete Formularversion.')
            obj = None
        else:
            obj = _zeile(s, art, hid, ident)
            _version_pruefen(version, _daten(obj, art)['version'])
            if not obj.aktiv:
                raise EinkaufslistenKonflikt('Deaktivierte Stammdaten zuerst reaktivieren.')
        d = _eingaben(s, art, hid, felder)
        _duplikat(s, art, hid, d, ident)
        if obj is None:
            obj = m(haushalt_id=hid, aktiv=True, **d)
            s.add(obj)
        else:
            for k, v in d.items(): setattr(obj, k, v)
        s.flush()
        return obj.id


def aktivitaet(benutzer_id, hid, art, ident, version, aktiv):
    if type(aktiv) is not bool:
        raise EinkaufslistenValidierungsfehler('Ungültige Aktion.')
    with _transaktion(schreibend=True) as s:
        if _zugriff_erfordern(s, benutzer_id, hid) != 'administrator':
            raise HaushaltsBerechtigungsfehler('Administratorrechte erforderlich.')
        obj = _zeile(s, art, hid, ident)
        _version_pruefen(version, _daten(obj, art)['version'])
        if obj.aktiv == aktiv:
            raise EinkaufslistenKonflikt('Status ist bereits gesetzt.')
        if art == 'kategorie' and not aktiv:
            if s.scalar(select(Artikel.id).where(Artikel.haushalt_id == hid, Artikel.kategorie_id == ident, Artikel.aktiv.is_(True)).limit(1)) is not None:
                raise EinkaufslistenKonflikt('Aktive Artikel zuerst umsortieren oder deaktivieren.')
        if art == 'artikel' and aktiv and obj.kategorie_id is not None:
            if not _zeile(s, 'kategorie', hid, obj.kategorie_id).aktiv:
                raise EinkaufslistenKonflikt('Zugehörige Kategorie zuerst reaktivieren.')
        obj.aktiv = aktiv
        s.flush()


def _verfuegbare(s, hid, liste):
    vorhanden = set(s.scalars(select(Einkaufsposition.artikel_id).where(Einkaufsposition.einkaufsliste_id == liste.id)))
    kats = {k.id: k.aktiv for k in _alle(s, 'kategorie', hid)}
    artikel = [_daten(a, 'artikel') for a in _alle(s, 'artikel', hid)
               if a.aktiv and a.id not in vorhanden and (a.kategorie_id is None or kats.get(a.kategorie_id, False))]
    return sorted(artikel, key=lambda a: (_norm(a['name']), _norm(a['marke']), a['id']))


def auswahl(benutzer_id, hid, liste_id):
    with _transaktion() as s:
        liste, _, verwaltung = _verwaltungsdaten(s, benutzer_id, hid, liste_id)
        if not verwaltung.bearbeiten:
            raise EinkaufslistenKonflikt('Nur offene Einkaufslisten können ergänzt werden.')
        return verwaltung, _verfuegbare(s, hid, liste)


def hinzufuegen(benutzer_id, hid, liste_id, artikel_id, version, menge="1", einheit=""):
    with _transaktion(schreibend=True) as s:
        liste, _, v = _verwaltungsdaten(s, benutzer_id, hid, liste_id)
        _version_pruefen(version, v.version)
        if not v.bearbeiten:
            raise EinkaufslistenKonflikt('Nur offene Einkaufslisten können ergänzt werden.')
        a = _zeile(s, 'artikel', hid, artikel_id)
        if not a.aktiv or (a.kategorie_id is not None and not _zeile(s, 'kategorie', hid, a.kategorie_id).aktiv):
            raise EinkaufslistenKonflikt('Artikel oder Kategorie ist deaktiviert.')
        if s.scalar(select(Einkaufsposition.id).where(Einkaufsposition.einkaufsliste_id == liste.id, Einkaufsposition.artikel_id == a.id).limit(1)) is not None:
            raise EinkaufslistenKonflikt('Artikel ist bereits auf der Einkaufsliste.')
        p = Einkaufsposition(einkaufsliste_id=liste.id, artikel_id=a.id, hinzugefuegt_von_id=benutzer_id,
                              menge_geplant=menge_validieren(menge), menge_gekauft=0,
                              einheit=einheit_validieren(einheit if einheit != "" else a.standard_einheit), status='offen')
        s.add(p)
        liste.aktualisiert_am = utc_now()
        s.flush()
        return p.id


# Phase 6.5.7 - Mengen und Einheiten
EINHEITEN = ('Stück', 'kg', 'g', 'Liter', 'ml', 'Packung', 'Flasche', 'Dose',
             'Becher', 'Bund', 'Karton', 'Kiste', 'Beutel')


def menge_validieren(wert):
    """Exakte Eingabeprüfung vor der Speicherung in Numeric(12,3)."""
    if not isinstance(wert, str) or re.fullmatch(r'[0-9]{1,9}(?:[,.][0-9]{1,3})?', wert.strip()) is None:
        raise EinkaufslistenValidierungsfehler('Positive Menge mit maximal neun Vor- und drei Nachkommastellen eingeben.')
    menge = Decimal(wert.strip().replace(',', '.'))
    if not Decimal('0.001') <= menge <= Decimal('999999999.999'):
        raise EinkaufslistenValidierungsfehler('Menge muss zwischen 0,001 und 999999999,999 liegen.')
    return menge


def einheit_validieren(wert):
    return _text(wert, 30, pflicht=True)


def _position(s, uid, hid, lid, pid):
    liste, _, v = _verwaltungsdaten(s, uid, hid, lid)
    if not _gueltige_id(pid):
        raise EinkaufslistenNichtGefunden('Position nicht gefunden.')
    p = s.execute(select(Einkaufsposition).join(Artikel, Artikel.id == Einkaufsposition.artikel_id).where(
        Einkaufsposition.id == pid, Einkaufsposition.einkaufsliste_id == lid,
        Artikel.haushalt_id == hid)).scalar_one_or_none()
    if p is None:
        raise EinkaufslistenNichtGefunden('Position nicht gefunden.')
    if not v.bearbeiten or p.status != 'offen' or p.menge_gekauft != 0 or p.erledigt_am is not None or p.erledigt_von_id is not None or s.scalar(select(Kaufzuordnung.id).where(Kaufzuordnung.einkaufsposition_id == pid).limit(1)) is not None:
        raise EinkaufslistenKonflikt('Position ist durch ihren Status oder Kaufdaten geschützt.')
    return liste, v, p


def positionsformular(uid, hid, lid, pid):
    with _transaktion() as s:
        _, v, p = _position(s, uid, hid, lid, pid)
        return v, {'id': p.id, 'name': p.artikel.name,
                   'menge': format(p.menge_geplant, 'f').rstrip('0').rstrip('.').replace('.', ','),
                   'einheit': p.einheit}


def position_aendern(uid, hid, lid, pid, version, aktion, menge=None, einheit=None, bestaetigt=False):
    with _transaktion(schreibend=True) as s:
        liste, v, p = _position(s, uid, hid, lid, pid)
        _version_pruefen(version, v.version)
        if aktion == 'bearbeiten':
            p.menge_geplant = menge_validieren(menge)
            p.einheit = einheit_validieren(einheit)
        elif aktion == 'entfernen':
            if bestaetigt is not True:
                raise EinkaufslistenValidierungsfehler('Bitte das Entfernen bestätigen.')
            s.delete(p)
        else:
            raise EinkaufslistenValidierungsfehler('Ungültige Aktion.')
        liste.aktualisiert_am = utc_now()
        s.flush()


# Phase 6.5.8 - Einkaufsstatus und geplantes Geschäft
from models import Geschaeft, Einkaufsort
from services.einkaufsorte import bereit, bezeichnung


def _statusposition(s, uid, hid, lid, pid):
    liste, rolle, v = _verwaltungsdaten(s, uid, hid, lid)
    if not _gueltige_id(pid):
        raise EinkaufslistenNichtGefunden('Position nicht gefunden.')
    p = s.scalar(select(Einkaufsposition).join(Artikel).where(
        Einkaufsposition.id == pid, Einkaufsposition.einkaufsliste_id == lid,
        Artikel.haushalt_id == hid))
    if p is None:
        raise EinkaufslistenNichtGefunden('Position nicht gefunden.')
    if not v.bearbeiten or s.scalar(select(Kaufzuordnung.id).where(Kaufzuordnung.einkaufsposition_id == pid).limit(1)) is not None:
        raise EinkaufslistenKonflikt('Abgeschlossene Listen oder Kaufzuordnungen sind geschützt.')
    return liste, rolle, v, p


def kaufmenge_validieren(wert):
    if isinstance(wert, str) and re.fullmatch(r'0{1,9}(?:[,.]0{1,3})?', wert.strip()):
        return Decimal('0')
    return menge_validieren(wert)


def einkaufsformular(uid, hid, lid, pid):
    with _transaktion() as s:
        _, rolle, v, p = _statusposition(s, uid, hid, lid, pid)
        details = next(z for z in v.positionen if z['id'] == pid)
        shops = s.scalars(select(Geschaeft).where(Geschaeft.haushalt_id == hid,
            Geschaeft.aktiv.is_(True) | (Geschaeft.id == p.geplantes_geschaeft_id))
            .order_by(Geschaeft.name, Geschaeft.filiale, Geschaeft.id)).all()
        return (v, dict(id=p.id, name=p.artikel.name, menge=format(p.menge_gekauft, 'f').replace('.', ','),
            geplant=p.menge_geplant, einheit=p.einheit, status=p.status, geschaeft_id=p.geplantes_geschaeft_id,
            orte=details.get('orte'), rest=details.get('ohne_ort')),
            tuple(dict(id=g.id, name=bezeichnung(g), aktiv=g.aktiv,
                lat=g.breitengrad, lon=g.laengengrad) for g in shops), rolle == 'administrator')


def _orte_speichern(s, p, hid, gesamt, felder):
    if not bereit(s):
        if felder:
            raise EinkaufslistenKonflikt('Einkaufsorte noch nicht aktiviert.')
        return
    alt = {o.geschaeft_id:o for o in s.scalars(select(Einkaufsort).where(Einkaufsort.position_id == p.id))}
    if felder is None:
        if sum(o.menge for o in alt.values()) > gesamt:
            raise EinkaufslistenKonflikt('Bitte zuerst die Filialmengen berichtigen.')
        return
    erwartet = {'ort_' + str(i) for i in alt}
    if set(felder) != erwartet | {'kauf_ort', 'teilmenge'}:
        raise EinkaufslistenKonflikt('Bitte die Seite neu laden.')
    mengen = {i:kaufmenge_validieren(felder['ort_'+str(i)]) for i in alt}
    if felder['kauf_ort']:
        gid = _id(felder['kauf_ort'])
        g = s.scalar(select(Geschaeft).where(Geschaeft.id == gid, Geschaeft.haushalt_id == hid,
                                            Geschaeft.aktiv.is_(True)))
        if not g or gid in alt:
            raise EinkaufslistenValidierungsfehler('Bitte eine verfügbare neue Filiale wählen.')
        wert = felder['teilmenge'].strip()
        mengen[gid] = menge_validieren(wert) if wert else gesamt - sum(mengen.values())
        if mengen[gid] <= 0:
            raise EinkaufslistenValidierungsfehler('Bitte die Gesamtmenge erhöhen oder vorhandene Mengen anpassen.')
    elif felder['teilmenge'].strip():
        raise EinkaufslistenValidierungsfehler('Für die Teilmenge fehlt das Geschäft.')
    if sum(mengen.values()) > gesamt:
        raise EinkaufslistenValidierungsfehler('Filialmengen übersteigen die gekaufte Gesamtmenge.')
    for i, wert in mengen.items():
        if i not in alt:
            s.add(Einkaufsort(position_id=p.id, geschaeft_id=i, menge=wert))
        else:
            g = s.get(Geschaeft, i)
            if not g or g.haushalt_id != hid or (not g.aktiv and wert > alt[i].menge):
                raise EinkaufslistenKonflikt('Eine deaktivierte Filiale kann keine weitere Menge erhalten.')
            if wert:
                alt[i].menge = wert
            else:
                s.delete(alt[i])


def einkaufsstatus_speichern(uid, hid, lid, pid, version, aktion, menge='', geschaeft_id='', neues_geschaeft='', orte=None):
    with _transaktion(schreibend=True) as s:
        liste, rolle, v, p = _statusposition(s, uid, hid, lid, pid)
        _version_pruefen(version, v.version)
        if aktion == 'abhaken':
            if p.status not in ('offen', 'teilweise'):
                raise EinkaufslistenKonflikt('Nur offene oder teilweise erledigte Positionen abhaken.')
            gekauft = p.menge_geplant
        elif aktion in ('speichern', 'stornieren'):
            gekauft = kaufmenge_validieren(menge)
            if aktion == 'stornieren' and (gekauft != 0 or p.menge_gekauft != 0):
                raise EinkaufslistenKonflikt('Nur Positionen ohne gekaufte Menge stornieren.')
            name = _text(neues_geschaeft, 150)
            if name:
                if rolle != 'administrator':
                    raise HaushaltsBerechtigungsfehler('Administratorrechte für neue Geschäfte erforderlich.')
                if geschaeft_id:
                    raise EinkaufslistenValidierungsfehler('Geschäft auswählen oder neues Geschäft eingeben, nicht beides.')
                vorhandene = s.scalars(select(Geschaeft).where(Geschaeft.haushalt_id == hid)).all()
                if any(_norm(g.name) == _norm(name) for g in vorhandene):
                    raise EinkaufslistenKonflikt('Geschäft bereits vorhanden (ggf. deaktiviert).')
                g = Geschaeft(haushalt_id=hid, name=name, aktiv=True)
                s.add(g); s.flush(); p.geplantes_geschaeft_id = g.id
            elif geschaeft_id:
                gid = _id(geschaeft_id)
                g = s.scalar(select(Geschaeft).where(Geschaeft.id == gid, Geschaeft.haushalt_id == hid))
                if g is None: raise EinkaufslistenNichtGefunden('Geschäft nicht gefunden.')
                if not g.aktiv and p.geplantes_geschaeft_id != gid:
                    raise EinkaufslistenKonflikt('Geschäft ist deaktiviert.')
                p.geplantes_geschaeft_id = gid
            else:
                p.geplantes_geschaeft_id = None
        else:
            raise EinkaufslistenValidierungsfehler('Ungültige Aktion.')
        neuer_status = ('storniert' if aktion == 'stornieren' else 'offen' if gekauft == 0 else
                        'erledigt' if gekauft >= p.menge_geplant else 'teilweise')
        _orte_speichern(s, p, hid, gekauft, orte)
        p.menge_gekauft = gekauft
        if neuer_status == 'erledigt':
            if p.status != 'erledigt' or p.erledigt_am is None or p.erledigt_von_id is None:
                p.erledigt_am = utc_now(); p.erledigt_von_id = uid
        else:
            p.erledigt_am = None; p.erledigt_von_id = None
        p.status = neuer_status
        liste.aktualisiert_am = utc_now()
        s.flush()
