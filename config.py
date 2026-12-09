import os
from pathlib import Path
from dotenv import load_dotenv


# ============================================================
# PROJEKTVERZEICHNIS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent


# ============================================================
# VERTRAULICHER DATENSPEICHER
# ============================================================

DATA_DIR = Path(
    os.getenv("EINKAUFSLISTE_DATA_DIR")
    or (
        Path(os.getenv("LOCALAPPDATA") or Path.home())
        / "Einkaufsliste_Online"
    )
).resolve()

ENV_PATH = DATA_DIR / ".env"

# Umgebungsvariablen aus geschuetztem Speicher laden
load_dotenv(ENV_PATH)


# ============================================================
# ANWENDUNGSKONFIGURATION
# ============================================================

class Config:

    # Anwendungsname
    APP_NAME = "Einkaufsliste Online"
    APP_OWNER = "Michael Schlicht"

    # Speicherorte
    BASE_DIR = BASE_DIR
    DATA_DIR = DATA_DIR
    ENV_PATH = ENV_PATH

    # Sicherheit
    SECRET_KEY = os.getenv("SECRET_KEY")

    # Lokale Datenbank
    DATABASE_PATH = DATA_DIR / "instance" / "einkaufsliste.db"

    # Datenbankverbindung
    DATABASE_URL = os.getenv("DATABASE_URL")

    # PostgreSQL fuer den spaeteren Onlinebetrieb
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

    # Vertrauliche Speicherordner
    UPLOAD_FOLDER = DATA_DIR / "uploads"
    RECEIPT_FOLDER = UPLOAD_FOLDER / "receipts"
    EXPORT_FOLDER = DATA_DIR / "exports"
    BACKUP_FOLDER = DATA_DIR / "backups"
    LOG_FOLDER = DATA_DIR / "logs"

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