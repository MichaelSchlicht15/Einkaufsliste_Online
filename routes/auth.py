
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from flask_login import (
    current_user,
    login_user,
    logout_user,
    login_required
)

from services.auth_service import (
    benutzer_registrieren,
    benutzer_anmelden
)


# ============================================================
# Einkaufsliste Online
# Michael Schlicht
# Benutzerverwaltung
# ============================================================

auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)


# ============================================================
# 1. Sichere Weiterleitungsziele
# ============================================================

def sicheres_weiterleitungsziel(ziel):

    erlaubte_ziele = {
        url_for("benutzerbereich"): "benutzerbereich"
    }

    if not isinstance(ziel, str):
        return None

    # Nur den Pfad beruecksichtigen.
    # Zusaetzliche URL-Parameter werden nicht uebernommen.

    pfad = ziel.split("?", 1)[0]

    return erlaubte_ziele.get(pfad)


# ============================================================
# 2. Benutzerregistrierung
# ============================================================

@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("index"))

    formular = {
        "vorname": "",
        "nachname": "",
        "email": ""
    }

    fehler = []

    if request.method == "POST":

        formular["vorname"] = request.form.get(
            "vorname", ""
        ).strip()

        formular["nachname"] = request.form.get(
            "nachname", ""
        ).strip()

        formular["email"] = request.form.get(
            "email", ""
        ).strip().lower()

        passwort = request.form.get(
            "passwort", ""
        )

        passwort_wiederholung = request.form.get(
            "passwort_wiederholung", ""
        )

        ergebnis = benutzer_registrieren(
            vorname=formular["vorname"],
            nachname=formular["nachname"],
            email=formular["email"],
            passwort=passwort,
            passwort_wiederholung=passwort_wiederholung
        )

        if ergebnis["erfolg"]:

            flash(
                "Dein Benutzerkonto wurde erfolgreich erstellt. "
                "Du kannst dich jetzt anmelden.",
                "success"
            )

            return redirect(url_for("auth.login"))

        fehler = ergebnis["fehler"]

    return render_template(
        "register.html",
        formular=formular,
        fehler=fehler
    )


# ============================================================
# 3. Benutzeranmeldung
# ============================================================

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    # Urspruengliches Weiterleitungsziel speichern

    if request.method == "GET":

        ziel = sicheres_weiterleitungsziel(
            request.args.get("next")
        )

        if ziel:
            session["login_ziel"] = ziel

        else:
            session.pop("login_ziel", None)


    # Bereits angemeldete Benutzer weiterleiten

    if current_user.is_authenticated:

        ziel = session.pop("login_ziel", None)

        if ziel == "benutzerbereich":
            return redirect(url_for("benutzerbereich"))

        return redirect(url_for("index"))


    formular = {
        "email": ""
    }

    fehler = []

    if request.method == "POST":

        formular["email"] = request.form.get(
            "email", ""
        ).strip().lower()

        passwort = request.form.get(
            "passwort", ""
        )

        ergebnis = benutzer_anmelden(
            email=formular["email"],
            passwort=passwort
        )

        if ergebnis["erfolg"]:

            benutzer = ergebnis["benutzer"]

            # Sicheres Weiterleitungsziel vor dem
            # Loeschen der Sitzung zwischenspeichern

            ziel = session.get("login_ziel")

            # Bisherige Sitzungsdaten entfernen

            session.clear()

            # Neue Benutzersitzung erstellen

            anmeldung_erfolgreich = login_user(
                benutzer,
                remember=False,
                fresh=True
            )

            if anmeldung_erfolgreich:

                flash(
                    "Du wurdest erfolgreich angemeldet.",
                    "success"
                )

                # Nur freigegebene interne Ziele verwenden

                if ziel == "benutzerbereich":

                    return redirect(
                        url_for("benutzerbereich")
                    )

                # Standardweiterleitung zur Startseite

                return redirect(url_for("index"))

            fehler = [
                "Die Anmeldung konnte nicht abgeschlossen werden."
            ]

        else:

            fehler = ergebnis["fehler"]

    return render_template(
        "login.html",
        formular=formular,
        fehler=fehler
    )


# ============================================================
# 4. Benutzerabmeldung
# ============================================================

@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():

    # Bisherige Sitzungsdaten entfernen

    session.clear()

    # Flask-Login-Sitzung beenden

    logout_user()

    # Bestaetigung der erfolgreichen Abmeldung

    flash(
        "Du wurdest erfolgreich abgemeldet.",
        "success"
    )

    # Weiterleitung zur oeffentlichen Startseite

    return redirect(url_for("index"))
