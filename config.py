import os
from pathlib import Path
from dotenv import load_dotenv


# Hauptverzeichnis des Projekts
BASE_DIR = Path(__file__).resolve().parent

# Umgebungsvariablen laden
load_dotenv(BASE_DIR / ".env")


class Config:

    # Anwendungsname
    APP_NAME = "Einkaufsliste Online"
    APP_OWNER = "Michael Schlicht"

    # Sicherheit
    SECRET_KEY = os.getenv("SECRET_KEY")

    # Lokale Datenbank
    DATABASE_PATH = BASE_DIR / "instance" / "einkaufsliste.db"

    # Datenbankverbindung
    DATABASE_URL = os.getenv("DATABASE_URL")

    # PostgreSQL für den späteren Onlinebetrieb
    if DATABASE_URL:
        if DATABASE_URL.startswith("postgres://"):
            DATABASE_URL = DATABASE_URL.replace(
                "postgres://", "postgresql+psycopg://", 1
            )
        elif DATABASE_URL.startswith("postgresql://"):
            DATABASE_URL = DATABASE_URL.replace(
                "postgresql://", "postgresql+psycopg://", 1
            )

    SQLALCHEMY_DATABASE_URI = (
        DATABASE_URL
        or f"sqlite:///{DATABASE_PATH.as_posix()}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Speicherordner
    UPLOAD_FOLDER = BASE_DIR / "uploads"
    RECEIPT_FOLDER = UPLOAD_FOLDER / "receipts"
    EXPORT_FOLDER = BASE_DIR / "exports"

    # Maximale Upload-Groesse: 20 MB
    MAX_CONTENT_LENGTH = 20 * 1024 * 1024

    # Erlaubte Dateiformate
    ALLOWED_EXTENSIONS = {
        "jpg",
        "jpeg",
        "png",
        "webp",
        "pdf"
    }

    # Aufbewahrungsfrist der Original-Kassenbons
    RECEIPT_RETENTION_MONTHS = 12

    # Sprache und Waehrung
    LANGUAGE = "de"
    CURRENCY = "EUR"
    TIMEZONE = "Europe/Berlin"

    # Sitzungssicherheit
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    SESSION_COOKIE_SECURE = (
        os.getenv("SESSION_COOKIE_SECURE", "false").lower()
        == "true"
    )