
import sqlite3

from flask import Flask, render_template
from sqlalchemy import event
from sqlalchemy.engine import Engine

from config import Config
from extensions import db, migrate, login_manager, csrf

import models

from models import Benutzer
from routes.auth import auth_bp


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
    # 3. Erweiterungen initialisieren
    # ========================================================

    db.init_app(app)

    migrate.init_app(
        app,
        db,
        render_as_batch=True
    )

    login_manager.init_app(app)

    csrf.init_app(app)


    # ========================================================
    # 4. Flask-Login konfigurieren
    # ========================================================

    login_manager.login_view = "auth.login"

    login_manager.login_message = (
        "Bitte melde dich an, um diese Seite aufzurufen."
    )

    login_manager.login_message_category = "error"

    login_manager.session_protection = "strong"


    # ========================================================
    # 5. Benutzer aus der Datenbank laden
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
    # 6. Blueprints registrieren
    # ========================================================

    app.register_blueprint(auth_bp)


    # ========================================================
    # 7. Startseite
    # ========================================================

    @app.route("/")
    def index():

        return render_template("index.html")


    return app


# ============================================================
# 8. Anwendung initialisieren
# ============================================================

app = create_app()


# ============================================================
# 9. Lokalen Entwicklungsserver starten
# ============================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
