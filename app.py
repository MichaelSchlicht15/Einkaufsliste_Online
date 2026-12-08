import sqlite3

from flask import Flask
from sqlalchemy import event
from sqlalchemy.engine import Engine

from config import Config
from extensions import db, migrate, login_manager, csrf

import models
from models import Benutzer


# ============================================================
# SQLITE - FREMD SCHLUESSEL AKTIVIEREN
# ============================================================

@event.listens_for(Engine, "connect")
def activate_sqlite_foreign_keys(dbapi_connection, connection_record):

    if isinstance(dbapi_connection, sqlite3.Connection):

        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()


# ============================================================
# FLASK-ANWENDUNG ERSTELLEN
# ============================================================

def create_app():

    app = Flask(__name__)

    # Konfiguration laden
    app.config.from_object(Config)

    # Sicherheitsschluessel pruefen
    if not app.config.get("SECRET_KEY"):
        raise RuntimeError(
            "Kein SECRET_KEY vorhanden. Bitte .env pruefen."
        )

    # Benoetigte Ordner erstellen
    Config.DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    Config.UPLOAD_FOLDER.mkdir(
        parents=True,
        exist_ok=True
    )

    Config.RECEIPT_FOLDER.mkdir(
        parents=True,
        exist_ok=True
    )

    Config.EXPORT_FOLDER.mkdir(
        parents=True,
        exist_ok=True
    )

    # Flask-Erweiterungen initialisieren
    db.init_app(app)

    migrate.init_app(
        app,
        db,
        render_as_batch=True
    )

    login_manager.init_app(app)

    csrf.init_app(app)

    # Benutzer aus der Datenbank laden
    @login_manager.user_loader
    def load_user(user_id):

        try:
            return db.session.get(Benutzer, int(user_id))

        except (ValueError, TypeError):
            return None

    # Vorlaeufige Startseite
    @app.route("/")
    def index():

        return """
        <!DOCTYPE html>
        <html lang="de">

        <head>
            <meta charset="UTF-8">
            <meta name="viewport"
                  content="width=device-width, initial-scale=1.0">

            <title>Einkaufsliste Online</title>

            <style>

                body {
                    background-color: #121212;
                    color: white;
                    font-family: Arial, sans-serif;
                    text-align: center;
                    padding: 60px 20px;
                }

                h1 {
                    color: #ed790c;
                    font-size: 42px;
                }

                h2 {
                    color: white;
                    font-weight: normal;
                }

                .status {
                    color: #4caf50;
                    font-size: 20px;
                    margin-top: 40px;
                }

                .info {
                    color: #aaaaaa;
                    font-size: 16px;
                    margin-top: 15px;
                }

            </style>

        </head>

        <body>

            <h1>Einkaufsliste Online</h1>

            <h2>Michael Schlicht</h2>

            <p class="status">
                Flask-Webserver funktioniert.
            </p>

            <p class="status">
                Datenbankmodelle erfolgreich eingebunden.
            </p>

            <p class="info">
                Entwicklungsphase 6.3 - Datenbankaufbau
            </p>

        </body>

        </html>
        """

    return app


# ============================================================
# ANWENDUNG INITIALISIEREN
# ============================================================

app = create_app()


# ============================================================
# LOKALEN WEBSERVER STARTEN
# ============================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )