
import sqlite3

from time import time

from flask import (
    Flask,
    render_template,
    request,
    session,
    redirect,
    url_for,
    flash
)

from flask_login import (
    current_user,
    login_required,
    logout_user,
    user_logged_in
)

from sqlalchemy import event
from sqlalchemy.engine import Engine

from config import Config
from extensions import db, migrate, login_manager, csrf

import models

from models import Benutzer
from routes.auth import auth_bp
from routes.haushalte import haushalte_bp
from routes.einkaufslisten import einkaufslisten_bp
from routes.stammdaten import stammdaten_bp


# ============================================================
# Einkaufsliste Online
# Michael Schlicht
# Zentrale Flask-Anwendung
# ============================================================


# ============================================================
# 1. SQLite-Fremdschluessel aktivieren
# ============================================================

@event.listens_for(Engine, "connect")
def activate_sqlite_foreign_keys(
    dbapi_connection,
    connection_record
):

    if isinstance(dbapi_connection, sqlite3.Connection):

        cursor = dbapi_connection.cursor()

        cursor.execute("PRAGMA foreign_keys=ON")

        cursor.close()


# ============================================================
# 2. Flask-Anwendung erstellen
# ============================================================

def create_app():

    app = Flask(
        __name__,
        instance_path=str(Config.DATABASE_PATH.parent)
    )

    app.config.from_object(Config)


    # Sicherheitskonfiguration ueberpruefen

    if not app.config.get("SECRET_KEY"):

        raise RuntimeError(
            "Kein SECRET_KEY vorhanden. "
            "Bitte vertraulichen Datenspeicher pruefen."
        )


    # ========================================================
    # 3. Zeitlimits fuer Benutzersitzungen
    # ========================================================

    # Maximale Inaktivitaet: 30 Minuten

    app.config["SESSION_IDLE_TIMEOUT"] = 30 * 60

    # Maximale Sitzungsdauer: 12 Stunden

    app.config["SESSION_MAX_DURATION"] = 12 * 60 * 60


    # Benoetigte Verzeichnisse erstellen

    ordner = [
        Config.DATA_DIR,
        Config.DATABASE_PATH.parent,
        Config.UPLOAD_FOLDER,
        Config.RECEIPT_FOLDER,
        Config.EXPORT_FOLDER,
        Config.BACKUP_FOLDER,
        Config.LOG_FOLDER
    ]

    for pfad in ordner:

        pfad.mkdir(
            parents=True,
            exist_ok=True
        )


    # ========================================================
    # 4. Erweiterungen initialisieren
    # ========================================================

    db.init_app(app)

    migrate.init_app(
        app,
        db,
        render_as_batch=True
    )

    login_manager.init_app(app)


    # ========================================================
    # 5. Flask-Login konfigurieren
    # ========================================================

    login_manager.login_view = "auth.login"

    login_manager.login_message = (
        "Bitte melde dich an, um diese Seite aufzurufen."
    )

    login_manager.login_message_category = "error"

    login_manager.session_protection = "strong"


    # ========================================================
    # 6. Benutzer aus der Datenbank laden
    # ========================================================

    @login_manager.user_loader
    def load_user(user_id):

        try:

            benutzer = db.session.get(
                Benutzer,
                int(user_id)
            )

            if benutzer is None:
                return None

            if not benutzer.aktiv:
                return None

            return benutzer

        except (ValueError, TypeError):

            return None


    # ========================================================
    # 7. Neue Benutzersitzung initialisieren
    # ========================================================

    def sitzung_starten(sender, user, **extra):

        jetzt = int(time())

        session.permanent = False

        session["sitzungsbeginn"] = jetzt

        session["letzte_aktivitaet"] = jetzt


    user_logged_in.connect(
        sitzung_starten,
        sender=app,
        weak=False
    )


    # ========================================================
    # 8. Benutzersitzung beenden
    # ========================================================

    def sitzung_beenden(meldung):

        session.clear()

        logout_user()

        flash(
            meldung,
            "error"
        )

        # Geschuetzten Benutzerbereich als Ziel beibehalten

        if request.endpoint == "benutzerbereich":

            return redirect(
                url_for(
                    "auth.login",
                    next=url_for("benutzerbereich")
                ),
                code=303
            )

        return redirect(
            url_for("auth.login"),
            code=303
        )


    # ========================================================
    # 9. Benutzersitzung vor jeder Seitenanfrage pruefen
    # ========================================================

    @app.before_request
    def sitzung_pruefen():

        # Statische Dateien werden nicht beruecksichtigt

        if request.endpoint == "static":
            return None


        # Nicht angemeldete Benutzer

        if not current_user.is_authenticated:

            session.pop("sitzungsbeginn", None)

            session.pop("letzte_aktivitaet", None)

            return None


        jetzt = int(time())

        sitzungsbeginn = session.get(
            "sitzungsbeginn"
        )

        letzte_aktivitaet = session.get(
            "letzte_aktivitaet"
        )


        # Fehlende oder ungueltige Sitzungsdaten

        if (
            type(sitzungsbeginn) is not int
            or type(letzte_aktivitaet) is not int
            or sitzungsbeginn <= 0
            or letzte_aktivitaet < sitzungsbeginn
            or letzte_aktivitaet > jetzt
        ):

            return sitzung_beenden(
                "Deine Sitzung ist nicht mehr gueltig. "
                "Bitte melde dich erneut an."
            )


        # Maximale Sitzungsdauer pruefen

        if (
            jetzt - sitzungsbeginn
            >= app.config["SESSION_MAX_DURATION"]
        ):

            return sitzung_beenden(
                "Die maximale Sitzungsdauer wurde erreicht. "
                "Bitte melde dich erneut an."
            )


        # Inaktivitaet pruefen

        if (
            jetzt - letzte_aktivitaet
            >= app.config["SESSION_IDLE_TIMEOUT"]
        ):

            return sitzung_beenden(
                "Du wurdest wegen Inaktivitaet abgemeldet. "
                "Bitte melde dich erneut an."
            )

        return None


    # ========================================================
    # 10. Globalen CSRF-Schutz initialisieren
    # ========================================================

    @app.before_request
    def bon_limit():
        if request.endpoint == 'bons.liste' and request.method == 'POST':
            if request.content_length is None or request.content_length > 11 * 1024**2:
                return 'Bitte einen Bon bis 10 MiB auswählen.', 413

    csrf.init_app(app)


    # ========================================================
    # 11. Letzte Aktivitaet aktualisieren
    # ========================================================

    @app.after_request
    def sitzungsaktivitaet_aktualisieren(response):

        if request.endpoint in (None, "static"):

            return response

        if (
            response.status_code < 200
            or response.status_code >= 400
        ):

            return response

        if (
            current_user.is_authenticated
            and "sitzungsbeginn" in session
            and "letzte_aktivitaet" in session
        ):

            session["letzte_aktivitaet"] = int(time())

        return response


    # ========================================================
    # 12. Browser-Cache-Schutz
    # ========================================================

    @app.after_request
    def browser_cache_schutz(response):

        # Oeffentliche statische Dateien duerfen weiterhin
        # vom Browser zwischengespeichert werden.

        if request.endpoint == "static":

            return response


        # Dynamische Seiten und Weiterleitungen duerfen
        # nicht zwischengespeichert werden.

        response.headers["Cache-Control"] = (
            "no-store, no-cache, must-revalidate, "
            "private, max-age=0"
        )

        # Kompatibilitaet mit aelteren Browsern

        response.headers["Pragma"] = "no-cache"

        response.headers["Expires"] = "0"

        # Antworten koennen vom Benutzerstatus abhaengen.

        response.vary.add("Cookie")

        return response


    # ========================================================
    # 13. Blueprints registrieren
    # ========================================================

    app.register_blueprint(auth_bp)
    app.register_blueprint(haushalte_bp)
    app.register_blueprint(einkaufslisten_bp)
    app.register_blueprint(stammdaten_bp)
    from routes.geschaefte import bp as geschaefte_bp
    app.register_blueprint(geschaefte_bp)
    from routes.bons import bp as bons_bp
    app.register_blueprint(bons_bp)
    from routes.preise import bp as preise_bp
    app.register_blueprint(preise_bp)


    # ========================================================
    # 14. Oeffentliche Startseite
    # ========================================================

    @app.route("/")
    def index():

        return render_template("index.html")


    # ========================================================
    # 15. Geschuetzter Benutzerbereich
    # ========================================================

    @app.route("/benutzerbereich")
    @login_required
    def benutzerbereich():

        return render_template("benutzerbereich.html")


    return app


# ============================================================
# 16. Anwendung initialisieren
# ============================================================

app = create_app()


# ============================================================
# 17. Lokalen Entwicklungsserver starten
# ============================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
