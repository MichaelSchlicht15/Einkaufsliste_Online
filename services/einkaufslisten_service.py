"""
Einkaufslistenverwaltung und Zugriffsschutz.

Projekt: Einkaufsliste Online
Phase: 6.5.4 - Einkaufslisten erstellen und anzeigen

Dieser Service erstellt, liest und verwaltet Einkaufslisten.
Erweitert in Phase 6.5.5.

Benutzer-IDs muessen von den aufrufenden Flask-Routen
aus der authentifizierten Sitzung bezogen werden.

Die aktuelle Implementierung ist auf SQLite ausgelegt.
"""

import re
import unicodedata

from dataclasses import dataclass
from datetime import date, datetime
from contextlib import contextmanager

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from extensions import db
from models import Einkaufsliste, Haushalt, Einkaufsposition, Artikel, utc_now, Kaufzuordnung, Geschaeft
import hashlib
import hmac

from services.haushalt_service import (
    HaushaltsBerechtigungsfehler,
    _gueltige_id,
    _mitgliedschaftsabfrage
)


MAX_LISTENNAME = 150

MAX_NOTIZ = 2000

STANDARD_LISTENSTATUS = "offen"

GUELTIGE_LISTENSTATUS = (
    "offen",
    "abgeschlossen",
    "archiviert"
)


class Einkaufslistenfehler(Exception):
    """Allgemeiner Fehler der Einkaufslistenverwaltung."""


class EinkaufslistenValidierungsfehler(
    Einkaufslistenfehler
):
    """Ungueltige Eingabedaten."""


class EinkaufslistenNichtGefunden(
    Einkaufslistenfehler
):
    """Liste existiert nicht im berechtigten Haushalt."""


class EinkaufslistenDatenbankfehler(
    Einkaufslistenfehler
):
    """Technischer Datenbankfehler."""


@dataclass(frozen=True)
class EinkaufslistenDaten:
    """Unveraenderliches Datenobjekt fuer die Darstellung."""

    id: int

    haushalt_id: int

    erstellt_von_id: int

    name: str

    status: str

    geplant_am: date | None

    abgeschlossen_am: datetime | None

    notiz: str | None

    erstellt_am: datetime

    aktualisiert_am: datetime


def listenname_validieren(name):
    """Prueft und normalisiert den Namen einer Einkaufsliste."""

    if not isinstance(name, str):

        raise EinkaufslistenValidierungsfehler(
            "Bitte einen gueltigen Listennamen eingeben."
        )

    name = name.strip()

    if not name:

        raise EinkaufslistenValidierungsfehler(
            "Bitte einen Listennamen eingeben."
        )

    if len(name) > MAX_LISTENNAME:

        raise EinkaufslistenValidierungsfehler(
            "Der Listenname darf maximal "
            "150 Zeichen enthalten."
        )

    if any(
        unicodedata.category(zeichen)
        in ("Cc", "Cs")
        for zeichen in name
    ):

        raise EinkaufslistenValidierungsfehler(
            "Der Listenname enthaelt "
            "unzulaessige Steuerzeichen."
        )

    return name


def einkaufsdatum_validieren(wert):
    """Prueft ein optionales Einkaufsdatum."""

    if wert is None:
        return None

    if type(wert) is date:
        return wert

    if not isinstance(wert, str):

        raise EinkaufslistenValidierungsfehler(
            "Bitte ein gueltiges Einkaufsdatum eingeben."
        )

    wert = wert.strip()

    if not wert:
        return None

    if re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}",
        wert
    ) is None:

        raise EinkaufslistenValidierungsfehler(
            "Das Einkaufsdatum muss dem Format "
            "JJJJ-MM-TT entsprechen."
        )

    try:

        return date.fromisoformat(wert)

    except ValueError as fehler:

        raise EinkaufslistenValidierungsfehler(
            "Das eingegebene Einkaufsdatum ist ungueltig."
        ) from fehler


def notiz_validieren(notiz):
    """Prueft eine optionale Notiz."""

    if notiz is None:
        return None

    if not isinstance(notiz, str):

        raise EinkaufslistenValidierungsfehler(
            "Bitte eine gueltige Notiz eingeben."
        )

    notiz = notiz.replace(
        "\r\n",
        "\n"
    ).replace(
        "\r",
        "\n"
    ).strip()

    if not notiz:
        return None

    if len(notiz) > MAX_NOTIZ:

        raise EinkaufslistenValidierungsfehler(
            "Die Notiz darf maximal "
            "2000 Zeichen enthalten."
        )

    if any(
        unicodedata.category(zeichen)
        in ("Cc", "Cs")
        and zeichen not in ("\n", "\t")
        for zeichen in notiz
    ):

        raise EinkaufslistenValidierungsfehler(
            "Die Notiz enthaelt "
            "unzulaessige Steuerzeichen."
        )

    return notiz


def _status_validieren(status):

    if status is None:
        return None

    if (
        not isinstance(status, str)
        or status not in GUELTIGE_LISTENSTATUS
    ):

        raise EinkaufslistenValidierungsfehler(
            "Ungueltiger Einkaufslistenstatus."
        )

    return status


def _haushalts_ids_validieren(
    benutzer_id,
    haushalt_id
):

    if (
        not _gueltige_id(benutzer_id)
        or not _gueltige_id(haushalt_id)
    ):

        raise HaushaltsBerechtigungsfehler(
            "Keine Berechtigung fuer diesen Haushalt."
        )


@contextmanager
def _transaktion(schreibend=False):
    """
    Verwendet eine eigene SQLAlchemy-Session.

    Lesende Zugriffe erhalten eine gemeinsame
    SQLite-Lesetransaktion.

    Schreibende Zugriffe verwenden BEGIN IMMEDIATE,
    damit Berechtigungspruefung und Speicherung
    nicht durch einen konkurrierenden Schreibvorgang
    getrennt werden koennen.
    """

    try:

        engine = db.engine

        if engine.dialect.name != "sqlite":

            raise EinkaufslistenDatenbankfehler(
                "Der Einkaufslisten-Service ist derzeit "
                "ausschliesslich fuer SQLite vorgesehen."
            )

        with Session(engine) as sitzung:

            with sitzung.begin():

                sitzung.connection().exec_driver_sql(
                    "BEGIN IMMEDIATE"
                    if schreibend
                    else "BEGIN"
                )

                yield sitzung

    except SQLAlchemyError as fehler:

        raise EinkaufslistenDatenbankfehler(
            "Die Einkaufslisten konnten aufgrund "
            "eines Datenbankfehlers nicht verarbeitet werden."
        ) from fehler


def _zugriff_erfordern(
    sitzung,
    benutzer_id,
    haushalt_id
):
    """
    Verwendet die zentrale Mitgliedschaftsabfrage
    des bereits geprueften Haushaltsservice.

    Die Berechtigung wird innerhalb derselben
    Transaktion wie die Einkaufslistenabfrage geprueft.
    """

    _haushalts_ids_validieren(
        benutzer_id,
        haushalt_id
    )

    abfrage = _mitgliedschaftsabfrage(
        benutzer_id
    ).where(
        Haushalt.id == haushalt_id
    )

    mitgliedschaft = sitzung.execute(
        abfrage
    ).one_or_none()

    if mitgliedschaft is None:

        raise HaushaltsBerechtigungsfehler(
            "Keine Berechtigung fuer diesen Haushalt."
        )

    return mitgliedschaft[2]


def _daten_aus_modell(liste):
    """Erstellt ein Datenobjekt ohne aktive ORM-Verbindung."""

    return EinkaufslistenDaten(

        id=liste.id,

        haushalt_id=liste.haushalt_id,

        erstellt_von_id=liste.erstellt_von_id,

        name=liste.name,

        status=liste.status,

        geplant_am=liste.geplant_am,

        abgeschlossen_am=liste.abgeschlossen_am,

        notiz=liste.notiz,

        erstellt_am=liste.erstellt_am,

        aktualisiert_am=liste.aktualisiert_am
    )


def einkaufsliste_erstellen(
    benutzer_id,
    haushalt_id,
    name,
    geplant_am=None,
    notiz=None
):
    """
    Erstellt eine neue Einkaufsliste.

    Der Benutzer muss aktives Mitglied eines aktiven
    Haushalts sein.

    Der Listenstatus wird ausschliesslich serverseitig
    auf 'offen' gesetzt.
    """

    _haushalts_ids_validieren(
        benutzer_id,
        haushalt_id
    )

    with _transaktion(
        schreibend=True
    ) as sitzung:

        _zugriff_erfordern(
            sitzung,
            benutzer_id,
            haushalt_id
        )

        name = listenname_validieren(name)

        geplant_am = einkaufsdatum_validieren(
            geplant_am
        )

        notiz = notiz_validieren(notiz)

        neue_liste = Einkaufsliste(

            haushalt_id=haushalt_id,

            erstellt_von_id=benutzer_id,

            name=name,

            status=STANDARD_LISTENSTATUS,

            geplant_am=geplant_am,

            notiz=notiz
        )

        sitzung.add(neue_liste)

        sitzung.flush()

        ergebnis = _daten_aus_modell(
            neue_liste
        )

    return ergebnis


def einkaufslisten_anzeigen(
    benutzer_id,
    haushalt_id,
    status=None
):
    """
    Liefert die Einkaufslisten eines berechtigten Haushalts.

    Ohne Statusfilter werden alle Listenstatus angezeigt.
    Die Reihenfolge beginnt mit den neuesten Listen.
    """

    _haushalts_ids_validieren(
        benutzer_id,
        haushalt_id
    )

    with _transaktion() as sitzung:

        _zugriff_erfordern(
            sitzung,
            benutzer_id,
            haushalt_id
        )

        status = _status_validieren(status)

        abfrage = select(
            Einkaufsliste
        ).where(
            Einkaufsliste.haushalt_id == haushalt_id
        )

        if status is not None:

            abfrage = abfrage.where(
                Einkaufsliste.status == status
            )

        abfrage = abfrage.order_by(
            Einkaufsliste.erstellt_am.desc(),
            Einkaufsliste.id.desc()
        )

        listen = sitzung.execute(
            abfrage
        ).scalars().all()

        ergebnis = [
            _daten_aus_modell(liste)
            for liste in listen
        ]

    return ergebnis


def einkaufsliste_abrufen(
    benutzer_id,
    haushalt_id,
    einkaufsliste_id
):
    """
    Liefert eine einzelne Einkaufsliste.

    Listen eines fremden Haushalts werden nicht
    offengelegt, auch wenn ihre ID bekannt ist.
    """

    _haushalts_ids_validieren(
        benutzer_id,
        haushalt_id
    )

    with _transaktion() as sitzung:

        _zugriff_erfordern(
            sitzung,
            benutzer_id,
            haushalt_id
        )

        if not _gueltige_id(einkaufsliste_id):

            raise EinkaufslistenNichtGefunden(
                "Einkaufsliste nicht gefunden."
            )

        liste = sitzung.execute(

            select(Einkaufsliste).where(

                Einkaufsliste.id == einkaufsliste_id,

                Einkaufsliste.haushalt_id == haushalt_id
            )

        ).scalar_one_or_none()

        if liste is None:

            raise EinkaufslistenNichtGefunden(
                "Einkaufsliste nicht gefunden."
            )

        ergebnis = _daten_aus_modell(liste)

    return ergebnis


# Phase 6.5.5 - Aenderungsschutz und Listenverwaltung
class EinkaufslistenKonflikt(Einkaufslistenfehler):
    """Veraltete Daten oder fachlich unzulaessige Statusaenderung."""


@dataclass(frozen=True)
class Listenverwaltung:
    liste: EinkaufslistenDaten
    version: str
    bearbeiten: bool
    abschliessen: bool
    archivieren: bool
    loeschen: bool
    hat_positionen: bool
    positionen: tuple = ()


def _version(liste):
    # Enthält auch Erstellungszeit und ID; schützt vor veralteten Formularen.
    return hashlib.sha256(repr(_daten_aus_modell(liste)).encode("utf-8")).hexdigest()


def _verwaltungsdaten(sitzung, benutzer_id, haushalt_id, einkaufsliste_id):
    rolle = _zugriff_erfordern(sitzung, benutzer_id, haushalt_id)
    if not _gueltige_id(einkaufsliste_id):
        raise EinkaufslistenNichtGefunden("Einkaufsliste nicht gefunden.")
    liste = sitzung.execute(select(Einkaufsliste).where(
        Einkaufsliste.id == einkaufsliste_id,
        Einkaufsliste.haushalt_id == haushalt_id
    )).scalar_one_or_none()
    if liste is None:
        raise EinkaufslistenNichtGefunden("Einkaufsliste nicht gefunden.")
    positionen = sitzung.execute(select(Einkaufsposition.status).where(
        Einkaufsposition.einkaufsliste_id == liste.id
    )).scalars().all()
    # Nur Artikel desselben Haushalts anzeigen. Inkonsistente Fremdbezüge
    # werden nicht offengelegt und führen zu einem kontrollierten Fehler.
    positionsdaten = sitzung.execute(select(
        Einkaufsposition.id, Artikel.name, Artikel.marke, Artikel.aktiv,
        Einkaufsposition.menge_geplant, Einkaufsposition.einheit, Einkaufsposition.status,
        Einkaufsposition.menge_gekauft, Einkaufsposition.geplantes_geschaeft_id,
        Geschaeft.name.label("geschaeft"), Geschaeft.filiale, Geschaeft.strasse,
        Geschaeft.hausnummer, Geschaeft.postleitzahl, Geschaeft.ort, Geschaeft.land, Geschaeft.aktiv.label("geschaeft_aktiv"),
        (~select(Kaufzuordnung.id).where(Kaufzuordnung.einkaufsposition_id == Einkaufsposition.id).exists()).label("status_aenderbar"),
        ( (Einkaufsposition.status == "offen") & (Einkaufsposition.menge_gekauft == 0)
          & Einkaufsposition.erledigt_am.is_(None) & Einkaufsposition.erledigt_von_id.is_(None)
          & ~select(Kaufzuordnung.id).where(Kaufzuordnung.einkaufsposition_id == Einkaufsposition.id).exists()
        ).label("aenderbar")
    ).join(Artikel, Artikel.id == Einkaufsposition.artikel_id).outerjoin(Geschaeft,
        (Geschaeft.id == Einkaufsposition.geplantes_geschaeft_id) & (Geschaeft.haushalt_id == haushalt_id)
    ).where(
        Einkaufsposition.einkaufsliste_id == liste.id,
        Artikel.haushalt_id == haushalt_id
    ).order_by(Einkaufsposition.id)).mappings().all()
    if len(positionsdaten) != len(positionen):
        raise EinkaufslistenDatenbankfehler("Inkonsistente Artikelzuordnung.")
    if any(p["geplantes_geschaeft_id"] is not None and p["geschaeft"] is None for p in positionsdaten):
        raise EinkaufslistenDatenbankfehler("Inkonsistente Geschaeftszuordnung.")
    offen = liste.status == "offen"
    from services.einkaufsorte import verteilung
    ortsdaten = verteilung(sitzung, liste.id, haushalt_id)
    positionen_mit_orten = []
    for zeile in positionsdaten:
        eintrag = dict(zeile)
        if ortsdaten is not None:
            eintrag['orte'] = ortsdaten.get(zeile['id'], [])
            eintrag['ohne_ort'] = zeile['menge_gekauft'] - sum(o['menge'] for o in eintrag['orte'])
        positionen_mit_orten.append(eintrag)
    daten = Listenverwaltung(
        liste=_daten_aus_modell(liste), version=_version(liste),
        bearbeiten=offen,
        abschliessen=offen and all(p in ("erledigt", "storniert") for p in positionen),
        archivieren=liste.status == "abgeschlossen",
        loeschen=offen and rolle == "administrator" and not positionen
                 and liste.abgeschlossen_am is None,
        hat_positionen=bool(positionen),
        positionen=tuple(positionen_mit_orten)
    )
    return liste, rolle, daten


def einkaufsliste_verwaltung(benutzer_id, haushalt_id, einkaufsliste_id):
    with _transaktion() as sitzung:
        return _verwaltungsdaten(sitzung, benutzer_id, haushalt_id, einkaufsliste_id)[2]


def einkaufsliste_aendern(benutzer_id, haushalt_id, einkaufsliste_id,
                         aktion, version, name=None, geplant_am=None, notiz=None,
                         bestaetigt=False):
    """Prueft Rolle, Zustand, Version und Abhaengigkeiten in EINER Schreibtransaktion."""
    with _transaktion(schreibend=True) as sitzung:
        liste, rolle, daten = _verwaltungsdaten(
            sitzung, benutzer_id, haushalt_id, einkaufsliste_id)
        if aktion not in ("bearbeiten", "abschliessen", "archivieren", "loeschen"):
            raise EinkaufslistenValidierungsfehler("Ungueltige Aktion.")
        if aktion == "loeschen" and rolle != "administrator":
            raise HaushaltsBerechtigungsfehler("Administratorrechte erforderlich.")
        if not isinstance(version, str) or re.fullmatch(r"[0-9a-f]{64}", version) is None:
            raise EinkaufslistenValidierungsfehler("Ungueltige Formularversion.")
        if not hmac.compare_digest(version, daten.version):
            raise EinkaufslistenKonflikt("Die Liste wurde inzwischen geaendert. Bitte neu laden.")
        if not getattr(daten, aktion):
            raise EinkaufslistenKonflikt("Diese Aktion ist im aktuellen Zustand nicht erlaubt.")
        if aktion == "bearbeiten":
            liste.name = listenname_validieren(name)
            liste.geplant_am = einkaufsdatum_validieren(geplant_am)
            liste.notiz = notiz_validieren(notiz)
        elif aktion == "abschliessen":
            liste.status = "abgeschlossen"
            liste.abgeschlossen_am = utc_now()
        elif aktion == "archivieren":
            liste.status = "archiviert"
        else:
            if bestaetigt is not True:
                raise EinkaufslistenValidierungsfehler("Bitte bestaetige die endgueltige Loeschung.")
            # Keine Kaskadenloeschung; jede Position sperrt das Loeschen.
            sitzung.delete(liste)
            sitzung.flush()
            return None
        liste.aktualisiert_am = utc_now()
        sitzung.flush()
        return _daten_aus_modell(liste)
