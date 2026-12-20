"""Privates HTTPS-Betriebsprofil. Nur hinter einem vertrauenswürdigen lokalen TLS-Proxy."""
import os
import re
from pathlib import Path


def load_private_app():
    from config import Config
    from werkzeug.wrappers import Response

    raw = os.getenv("EINKAUFSLISTE_DATA_DIR", "")
    host = os.getenv("EINKAUFSLISTE_PRIVATE_HOST", "").lower()
    data = Config.DATA_DIR
    if not raw or not Path(raw).is_absolute() or data.is_relative_to(Config.BASE_DIR):
        raise RuntimeError("Separaten absoluten Datenspeicher festlegen.")
    if not re.fullmatch(r"[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?", host) or ".." in host:
        raise RuntimeError("Genau einen erlaubten HTTPS-Host festlegen.")
    if Config.DATABASE_URL or not Config.SECRET_KEY or len(Config.SECRET_KEY) < 32 or not Config.SESSION_COOKIE_SECURE:
        raise RuntimeError("SQLite, starker SECRET_KEY und SESSION_COOKIE_SECURE=true erforderlich.")
    dbfile = data / "instance" / "einkaufsliste.db"
    if not dbfile.is_file() or dbfile.resolve() != dbfile:
        raise RuntimeError("Initialisierte SQLite-Datenbank im separaten Datenordner erforderlich.")
    for p in (data/"instance", data/"instance"/"bons", data/"instance"/"monatsbudget.sqlite3",
              Config.UPLOAD_FOLDER, Config.RECEIPT_FOLDER, Config.EXPORT_FOLDER,
              Config.BACKUP_FOLDER, Config.LOG_FOLDER):
        if p.resolve() != p or not p.is_relative_to(data):
            raise RuntimeError("Unerwarteter Datenspeicherpfad.")
    from app import app
    from flask import abort
    if app.debug or app.testing or not app.config.get("WTF_CSRF_ENABLED", True) or "csrf" not in app.extensions:
        raise RuntimeError("Unsicheres Anwendungsprofil.")
    app.config.update(TRUSTED_HOSTS=[host], SESSION_COOKIE_SECURE=True,
                      SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
                      WTF_CSRF_SSL_STRICT=True)

    def registration_disabled():
        abort(403)

    app.view_functions["auth.register"] = registration_disabled

    @app.after_request
    def private_headers(response):
        response.headers["Strict-Transport-Security"] = "max-age=31536000"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "same-origin"
        return response

    original = app.wsgi_app
    def only_https(environ, start_response):
        if environ.get("wsgi.url_scheme") != "https":
            return Response("HTTPS erforderlich.", status=403, headers={"Cache-Control":"no-store"})(environ, start_response)
        return original(environ, start_response)
    app.wsgi_app = only_https
    return app


def create_private_server(port=8050):
    from waitress import create_server
    # Nur lokale Verbindungen. Der vertrauenswürdige TLS-Proxy muss den
    # Forwarded-Proto-Header selbst setzen/überschreiben, nie ungeprüft weiterreichen.
    return create_server(load_private_app(), host="127.0.0.1", port=port, threads=4,
                         trusted_proxy="127.0.0.1",
                         trusted_proxy_headers={"x-forwarded-proto"},
                         clear_untrusted_proxy_headers=True)


if __name__ == "__main__":
    create_private_server().run()
