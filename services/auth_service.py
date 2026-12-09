
import re
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db
from models import Benutzer


# ============================================================
# Einkaufsliste Online
# Michael Schlicht
# Benutzerregistrierung und Anmeldung
# ============================================================


# Ersatz-Hash zur Reduzierung von Zeitunterschieden
# bei nicht vorhandenen Benutzerkonten.
DUMMY_PASSWORT_HASH = generate_password_hash(
    "KeinEchtesBenutzerpasswort123!"
)


# ============================================================
# E-Mail-Adresse überprüfen
# ============================================================

def email_gueltig(email):

    muster = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    return (
        len(email) <= 255
        and re.fullmatch(muster, email) is not None
    )


# ============================================================
# Benutzerregistrierung
# ============================================================

def benutzer_registrieren(
    vorname,
    nachname,
    email,
    passwort,
    passwort_wiederholung
):

    vorname = (vorname or "").strip()
    nachname = (nachname or "").strip()
    email = (email or "").strip().lower()
    passwort = passwort or ""
    passwort_wiederholung = passwort_wiederholung or ""

    fehler = []

    if not vorname:
        fehler.append(
            "Bitte einen Vornamen eingeben."
        )

    if not nachname:
        fehler.append(
            "Bitte einen Nachnamen eingeben."
        )

    if not email:
        fehler.append(
            "Bitte eine E-Mail-Adresse eingeben."
        )

    if len(vorname) > 100:
        fehler.append(
            "Der Vorname darf maximal 100 Zeichen enthalten."
        )

    if len(nachname) > 100:
        fehler.append(
            "Der Nachname darf maximal 100 Zeichen enthalten."
        )

    if email and not email_gueltig(email):
        fehler.append(
            "Bitte eine gueltige E-Mail-Adresse eingeben."
        )

    if len(passwort) < 12:
        fehler.append(
            "Das Passwort muss mindestens 12 Zeichen enthalten."
        )

    if len(passwort) > 128:
        fehler.append(
            "Das Passwort darf maximal 128 Zeichen enthalten."
        )

    if passwort != passwort_wiederholung:
        fehler.append(
            "Die eingegebenen Passwoerter stimmen nicht ueberein."
        )

    if fehler:
        return {
            "erfolg": False,
            "fehler": fehler,
            "benutzer_id": None
        }

    try:

        vorhandener_benutzer = db.session.execute(
            select(Benutzer).where(
                Benutzer.email == email
            )
        ).scalar_one_or_none()

        if vorhandener_benutzer is not None:
            return {
                "erfolg": False,
                "fehler": [
                    "Diese E-Mail-Adresse ist bereits registriert."
                ],
                "benutzer_id": None
            }

        neuer_benutzer = Benutzer(
            vorname=vorname,
            nachname=nachname,
            email=email,
            aktiv=True
        )

        neuer_benutzer.passwort_setzen(passwort)

        db.session.add(neuer_benutzer)
        db.session.flush()

        benutzer_id = neuer_benutzer.id

        db.session.commit()

        return {
            "erfolg": True,
            "fehler": [],
            "benutzer_id": benutzer_id
        }

    except IntegrityError:

        db.session.rollback()

        return {
            "erfolg": False,
            "fehler": [
                "Das Benutzerkonto konnte nicht erstellt werden. "
                "Moeglicherweise ist die E-Mail-Adresse "
                "bereits registriert."
            ],
            "benutzer_id": None
        }

    except SQLAlchemyError:

        db.session.rollback()

        return {
            "erfolg": False,
            "fehler": [
                "Bei der Registrierung ist ein "
                "Datenbankfehler aufgetreten."
            ],
            "benutzer_id": None
        }


# ============================================================
# Benutzeranmeldung
# ============================================================

def benutzer_anmelden(email, passwort):

    email = (email or "").strip().lower()
    passwort = passwort or ""

    allgemeiner_fehler = (
        "E-Mail-Adresse oder Passwort ist ungueltig."
    )

    fehler = []

    # Pflichtfelder überprüfen

    if not email:
        fehler.append(
            "Bitte eine E-Mail-Adresse eingeben."
        )

    if not passwort:
        fehler.append(
            "Bitte ein Passwort eingeben."
        )

    if fehler:
        return {
            "erfolg": False,
            "fehler": fehler,
            "benutzer": None
        }

    # Eingabegrenzen überprüfen

    if (
        not email_gueltig(email)
        or len(passwort) < 12
        or len(passwort) > 128
    ):
        return {
            "erfolg": False,
            "fehler": [allgemeiner_fehler],
            "benutzer": None
        }

    try:

        # Benutzerkonto suchen

        benutzer = db.session.execute(
            select(Benutzer).where(
                Benutzer.email == email
            )
        ).scalar_one_or_none()

        # Nicht vorhandenes Benutzerkonto

        if benutzer is None:

            check_password_hash(
                DUMMY_PASSWORT_HASH,
                passwort
            )

            return {
                "erfolg": False,
                "fehler": [allgemeiner_fehler],
                "benutzer": None
            }

        # Passwort überprüfen

        passwort_korrekt = benutzer.passwort_pruefen(
            passwort
        )

        # Passwort und Kontostatus überprüfen

        if not passwort_korrekt or not benutzer.aktiv:
            return {
                "erfolg": False,
                "fehler": [allgemeiner_fehler],
                "benutzer": None
            }

        # Letzten erfolgreichen Anmeldezeitpunkt speichern

        benutzer.letzter_login = datetime.now(
            timezone.utc
        )

        db.session.commit()

        # Erfolgreiche Prüfung der Zugangsdaten

        return {
            "erfolg": True,
            "fehler": [],
            "benutzer": benutzer
        }

    except SQLAlchemyError:

        db.session.rollback()

        return {
            "erfolg": False,
            "fehler": [
                "Bei der Anmeldung ist ein "
                "Datenbankfehler aufgetreten."
            ],
            "benutzer": None
        }
