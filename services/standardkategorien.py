"""Version 1 der freigegebenen Standardkategorien; nur additive Aenderungen."""
import unicodedata

STANDARDKATEGORIEN = (
    'Obst', 'Gemüse', 'Kartoffeln & Zwiebeln', 'Salate & frische Kräuter',
    'Brot & Backwaren', 'Kuchen & Gebäck', 'Milch & Milchprodukte', 'Käse', 'Eier',
    'Fleisch & Geflügel', 'Wurst & Aufschnitt', 'Fisch & Meeresfrüchte',
    'Nudeln & Pasta', 'Reis & Getreide', 'Mehl & Backzutaten', 'Zucker & Süßungsmittel',
    'Müsli & Frühstücksflocken', 'Konserven & Eingemachtes', 'Hülsenfrüchte',
    'Gewürze & getrocknete Kräuter', 'Öle, Essig & Bratfette', 'Soßen & Dressings',
    'Aufstriche & Marmeladen', 'Tiefkühlgemüse & Tiefkühlobst', 'Tiefkühlgerichte',
    'Tiefkühlfleisch & Tiefkühlfisch', 'Eis & Desserts', 'Fertiggerichte & Suppen',
    'Süßigkeiten & Schokolade', 'Chips & Knabberartikel', 'Nüsse & Trockenfrüchte',
    'Wasser', 'Säfte & Schorlen', 'Limonaden & Erfrischungsgetränke', 'Kaffee & Tee',
    'Bier & Wein', 'Spirituosen & Sekt', 'Waschmittel & Wäschepflege',
    'Reinigungsmittel', 'Geschirrspülmittel', 'Papier- & Hygieneartikel', 'Haushaltsbedarf',
    'Körper- & Gesichtspflege', 'Haarpflege', 'Zahnpflege', 'Gesundheit & Erste Hilfe',
    'Tierbedarf & Tiernahrung', 'Garten & Baumarkt', 'Kleidung & Textilien', 'Sonstiges',
)


def namensschluessel(name):
    return ' '.join(unicodedata.normalize('NFKC', name).split()).casefold()


def fehlende_standardkategorien(execute, haushalt_id):
    """Interner Helfer; Aufrufer verantwortet Berechtigung und Transaktion."""
    if type(haushalt_id) is not int or not 1 <= haushalt_id <= 2**63 - 1:
        raise ValueError('Ungueltige Haushalts-ID')
    if execute('SELECT id FROM haushalte WHERE id=? AND aktiv=1', (haushalt_id,)).fetchone() is None:
        raise ValueError('Aktiver Haushalt nicht vorhanden')
    zeilen = execute('SELECT name, sortierung FROM kategorien WHERE haushalt_id=?',
                     (haushalt_id,)).fetchall()
    vorhanden = {namensschluessel(z[0]) for z in zeilen}
    fehlend = [name for name in STANDARDKATEGORIEN if namensschluessel(name) not in vorhanden]
    start = max([0] + [z[1] for z in zeilen])
    if start + len(fehlend) > 2**63 - 1:
        raise ValueError('Sortierreihenfolge ausserhalb SQLite-Bereich')
    return [(haushalt_id, name, start + i) for i, name in enumerate(fehlend, 1)]


def standardkategorien_ergaenzen(execute, haushalt_id):
    """Nur INSERT; kein Commit, keine Reaktivierung oder Aenderung bestehender Zeilen."""
    fehlend = fehlende_standardkategorien(execute, haushalt_id)
    for hid, name, sortierung in fehlend:
        execute('INSERT INTO kategorien (haushalt_id,name,beschreibung,symbol,sortierung,aktiv) '
                'VALUES (?,?,NULL,NULL,?,1)', (hid, name, sortierung))
    return len(fehlend)
