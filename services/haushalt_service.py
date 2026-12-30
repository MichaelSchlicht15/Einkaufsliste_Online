"""
Haushaltsverwaltung und zentrale Berechtigungspruefung.

Projekt: Einkaufsliste Online
Phase: 6.5.4 - Einkaufslisten erstellen und anzeigen

Dieser Service enthaelt keine Flask-Routen.
Alle aufrufenden Routen muessen die Benutzer-ID aus der
authentifizierten Sitzung beziehen, niemals aus Formulardaten.
"""

from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from extensions import db
from services.standardkategorien import standardkategorien_ergaenzen

from models import (
    Benutzer,
    Haushalt,
    HaushaltMitglied
)


GUELTIGE_ROLLEN = (
    "administrator",
    "mitglied"
)

STANDARD_HAUSHALTSNAME = "Mein Haushalt"

MAX_HAUSHALTSNAME = 150


class Haushaltsfehler(Exception):
    """Allgemeiner Fehler der Haushaltsverwaltung."""


class HaushaltsBerechtigungsfehler(Haushaltsfehler):
    """Keine ausreichende Haushaltsberechtigung."""


class HaushaltsValidierungsfehler(Haushaltsfehler):
    """Ungueltige Eingabedaten."""


class HaushaltsDatenbankfehler(Haushaltsfehler):
    """Technischer Datenbankfehler."""


@dataclass(frozen=True)
class Haushaltszugriff:
    """Gepruefte Informationen einer Haushaltsmitgliedschaft."""

    haushalt_id: int
    name: str
    rolle: str

    @property
    def ist_administrator(self):

        return self.rolle == "administrator"


@dataclass(frozen=True)
class HaushaltEinrichtung:

    zugriff: Haushaltszugriff
    neu_erstellt: bool


def _gueltige_id(wert):

    return (
        type(wert) is int
        and 1 <= wert <= 2**63 - 1
    )


def haushaltsname_validieren(name):
    """Prueft und normalisiert einen Haushaltsnamen."""

    if not isinstance(name, str):

        raise HaushaltsValidierungsfehler(
            "Bitte einen gueltigen Haushaltsnamen eingeben."
        )

    name = name.strip()

    if not name:

        raise HaushaltsValidierungsfehler(
            "Bitte einen Haushaltsnamen eingeben."
        )

    if len(name) > MAX_HAUSHALTSNAME:

        raise HaushaltsValidierungsfehler(
            "Der Haushaltsname darf maximal "
            "150 Zeichen enthalten."
        )

    if any(
        ord(zeichen) < 32 or ord(zeichen) == 127
        for zeichen in name
    ):

        raise HaushaltsValidierungsfehler(
            "Der Haushaltsname enthaelt "
            "unzul?ssige Steuerzeichen."
        )

    return name


def _mitgliedschaftsabfrage(benutzer_id):

    return (
        select(
            Haushalt.id,
            Haushalt.name,
            HaushaltMitglied.rolle
        )
        .select_from(HaushaltMitglied)
        .join(
            Haushalt,
            Haushalt.id == HaushaltMitglied.haushalt_id
        )
        .join(
            Benutzer,
            Benutzer.id == HaushaltMitglied.benutzer_id
        )
        .where(
            HaushaltMitglied.benutzer_id == benutzer_id,
            HaushaltMitglied.aktiv.is_(True),
            Haushalt.aktiv.is_(True),
            Benutzer.aktiv.is_(True),
            HaushaltMitglied.rolle.in_(GUELTIGE_ROLLEN)
        )
        .order_by(Haushalt.id)
    )


def _zugriff_aus_zeile(zeile):

    return Haushaltszugriff(
        haushalt_id=zeile[0],
        name=zeile[1],
        rolle=zeile[2]
    )


def aktive_haushalte(benutzer_id):
    """Liefert ausschliesslich berechtigte aktive Haushalte."""

    if not _gueltige_id(benutzer_id):
        return []

    zeilen = db.session.execute(
        _mitgliedschaftsabfrage(benutzer_id)
    ).all()

    return [
        _zugriff_aus_zeile(zeile)
        for zeile in zeilen
    ]


def haushaltszugriff_pruefen(
    benutzer_id,
    haushalt_id
):
    """Prueft die Mitgliedschaft fuer einen konkreten Haushalt."""

    if (
        not _gueltige_id(benutzer_id)
        or not _gueltige_id(haushalt_id)
    ):

        return None

    abfrage = _mitgliedschaftsabfrage(
        benutzer_id
    ).where(
        Haushalt.id == haushalt_id
    )

    zeile = db.session.execute(
        abfrage
    ).one_or_none()

    if zeile is None:
        return None

    return _zugriff_aus_zeile(zeile)


def haushaltszugriff_erfordern(
    benutzer_id,
    haushalt_id,
    administrator=False
):
    """Verweigert den Zugriff bei fehlender Berechtigung."""

    zugriff = haushaltszugriff_pruefen(
        benutzer_id,
        haushalt_id
    )

    if zugriff is None:

        raise HaushaltsBerechtigungsfehler(
            "Keine Berechtigung fuer diesen Haushalt."
        )

    if (
        administrator
        and not zugriff.ist_administrator
    ):

        raise HaushaltsBerechtigungsfehler(
            "Administratorrechte erforderlich."
        )

    return zugriff


def haushalt_einrichten(
    benutzer_id,
    name=STANDARD_HAUSHALTSNAME
):
    """
    Richtet bei fehlender aktiver Mitgliedschaft
    einen persoenlichen Haushalt ein.

    Bereits vorhandene aktive Mitgliedschaften werden
    nicht veraendert und niemals automatisch aufgewertet.

    Die Funktion verwendet eine eigene Transaktion.
    BEGIN IMMEDIATE serialisiert SQLite-Schreibvorgaenge,
    damit parallele Einrichtungsanfragen nicht mehrere
    Haushalte fuer denselben Benutzer erzeugen.
    """

    if not _gueltige_id(benutzer_id):

        raise HaushaltsBerechtigungsfehler(
            "Ungueltiger Benutzer."
        )

    name = haushaltsname_validieren(name)

    if db.engine.dialect.name != "sqlite":

        raise HaushaltsDatenbankfehler(
            "Die Haushaltseinrichtung ist derzeit "
            "ausschliesslich fuer SQLite vorgesehen."
        )

    try:

        with Session(db.engine) as sitzung:

            with sitzung.begin():

                sitzung.connection().exec_driver_sql(
                    "BEGIN IMMEDIATE"
                )

                benutzer = sitzung.execute(
                    select(Benutzer).where(
                        Benutzer.id == benutzer_id,
                        Benutzer.aktiv.is_(True)
                    )
                ).scalar_one_or_none()

                if benutzer is None:

                    raise HaushaltsBerechtigungsfehler(
                        "Benutzer nicht vorhanden oder inaktiv."
                    )

                vorhandene_haushalte = sitzung.execute(
                    _mitgliedschaftsabfrage(benutzer_id)
                ).all()

                if vorhandene_haushalte:

                    ergebnis = HaushaltEinrichtung(
                        zugriff=_zugriff_aus_zeile(
                            vorhandene_haushalte[0]
                        ),
                        neu_erstellt=False
                    )

                else:

                    haushalt = Haushalt(
                        name=name,
                        erstellt_von_id=benutzer_id,
                        aktiv=True
                    )

                    sitzung.add(haushalt)
                    sitzung.flush()

                    mitgliedschaft = HaushaltMitglied(
                        haushalt_id=haushalt.id,
                        benutzer_id=benutzer_id,
                        rolle="administrator",
                        aktiv=True
                    )

                    sitzung.add(mitgliedschaft)
                    sitzung.flush()
                    standardkategorien_ergaenzen(
                        sitzung.connection().exec_driver_sql, haushalt.id
                    )

                    ergebnis = HaushaltEinrichtung(
                        zugriff=Haushaltszugriff(
                            haushalt_id=haushalt.id,
                            name=haushalt.name,
                            rolle=mitgliedschaft.rolle
                        ),
                        neu_erstellt=True
                    )

            return ergebnis

    except SQLAlchemyError as fehler:

        raise HaushaltsDatenbankfehler(
            "Der Haushalt konnte aufgrund eines "
            "Datenbankfehlers nicht eingerichtet werden."
        ) from fehler


def mitglieder_anzeigen(benutzer_id, haushalt_id):
    """Nur aktive Mitglieder sehen Namen und Rollen; E-Mail nur für Admins."""
    with Session(db.engine) as s, s.begin():
        s.connection().exec_driver_sql('BEGIN')
        z = s.execute(_mitgliedschaftsabfrage(benutzer_id).where(Haushalt.id == haushalt_id)).one_or_none()
        if z is None:
            raise HaushaltsBerechtigungsfehler('Kein Zugriff.')
        zugriff = _zugriff_aus_zeile(z)
        q = select(HaushaltMitglied, Benutzer).join(Benutzer, Benutzer.id == HaushaltMitglied.benutzer_id).where(HaushaltMitglied.haushalt_id == haushalt_id).order_by(HaushaltMitglied.id)
        if not zugriff.ist_administrator:
            q = q.where(HaushaltMitglied.aktiv.is_(True), Benutzer.aktiv.is_(True))
        return zugriff, [dict(id=m.id, benutzer_id=u.id, name=u.vorname+' '+u.nachname, email=u.email if zugriff.ist_administrator else '', rolle=m.rolle, aktiv=m.aktiv, konto_aktiv=u.aktiv) for m,u in s.execute(q)]


def mitglied_verwalten(benutzer_id, haushalt_id, aktion, *, email='', mitglied_id=None, rolle='', version=''):
    """Alle Änderungen atomar; keine Selbständerung oder automatische Aufwertung."""
    if not _gueltige_id(benutzer_id) or not _gueltige_id(haushalt_id):
        raise HaushaltsBerechtigungsfehler('Kein Zugriff.')
    if db.engine.dialect.name != 'sqlite':
        raise HaushaltsDatenbankfehler('SQLite erforderlich.')
    try:
        with Session(db.engine) as s, s.begin():
            s.connection().exec_driver_sql('BEGIN IMMEDIATE')
            z=s.execute(_mitgliedschaftsabfrage(benutzer_id).where(Haushalt.id==haushalt_id)).one_or_none()
            if z is None or z[2]!='administrator':
                raise HaushaltsBerechtigungsfehler('Administratorrechte erforderlich.')
            if aktion=='hinzufuegen':
                if not isinstance(email,str) or not 1<=len(email.strip())<=255 or '@' not in email or any(ord(c)<32 for c in email):
                    raise HaushaltsValidierungsfehler('Bitte eine gültige E-Mail-Adresse eingeben.')
                u=s.execute(select(Benutzer).where(Benutzer.email==email.strip().lower(),Benutzer.aktiv.is_(True))).scalar_one_or_none()
                if u is None or s.execute(select(HaushaltMitglied.id).where(HaushaltMitglied.haushalt_id==haushalt_id,HaushaltMitglied.benutzer_id==u.id)).scalar_one_or_none() is not None:
                    raise HaushaltsValidierungsfehler('Hinzufügen nicht möglich. Konto oder Mitgliedschaft prüfen.')
                s.add(HaushaltMitglied(haushalt_id=haushalt_id,benutzer_id=u.id,rolle='mitglied',aktiv=True))
                return
            if not _gueltige_id(mitglied_id):
                raise HaushaltsValidierungsfehler('Ungültige Mitgliedschaft.')
            m=s.execute(select(HaushaltMitglied).where(HaushaltMitglied.id==mitglied_id,HaushaltMitglied.haushalt_id==haushalt_id)).scalar_one_or_none()
            if m is None or m.benutzer_id==benutzer_id:
                raise HaushaltsBerechtigungsfehler('Diese Mitgliedschaft darf nicht geändert werden.')
            if version != f'{m.rolle}:{int(m.aktiv)}':
                raise HaushaltsValidierungsfehler('Mitgliedschaft wurde geändert. Bitte neu laden.')
            u=s.get(Benutzer,m.benutzer_id)
            if aktion=='deaktivieren' and m.aktiv:
                m.aktiv=False
            elif aktion=='reaktivieren' and not m.aktiv and u.aktiv:
                m.aktiv=True
                m.rolle='mitglied'
            elif aktion=='rolle' and m.aktiv and u.aktiv and rolle in GUELTIGE_ROLLEN:
                m.rolle=rolle
            else:
                raise HaushaltsValidierungsfehler('Aktion nicht zulässig.')
            s.flush()
            if not s.execute(select(HaushaltMitglied.id).join(Benutzer).where(HaushaltMitglied.haushalt_id==haushalt_id,HaushaltMitglied.aktiv.is_(True),HaushaltMitglied.rolle=='administrator',Benutzer.aktiv.is_(True))).first():
                raise HaushaltsValidierungsfehler('Mindestens ein aktiver Administrator erforderlich.')
    except SQLAlchemyError as e:
        raise HaushaltsDatenbankfehler('Mitgliedschaft konnte nicht gespeichert werden.') from e
