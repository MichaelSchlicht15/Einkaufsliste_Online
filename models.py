from datetime import datetime, timezone

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db


def utc_now():
    return datetime.now(timezone.utc)


# ============================================================
# 01 - BENUTZER
# ============================================================

class Benutzer(UserMixin, db.Model):

    __tablename__ = "benutzer"

    id = db.Column(db.Integer, primary_key=True)

    vorname = db.Column(db.String(100), nullable=False)
    nachname = db.Column(db.String(100), nullable=False)

    email = db.Column(
        db.String(255),
        unique=True,
        nullable=False,
        index=True
    )

    passwort_hash = db.Column(db.String(512), nullable=False)

    aktiv = db.Column(db.Boolean, default=True, nullable=False)

    erstellt_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    letzter_login = db.Column(db.DateTime(timezone=True))

    mitgliedschaften = db.relationship(
        "HaushaltMitglied",
        back_populates="benutzer"
    )

    @property
    def is_active(self):
        return self.aktiv

    def passwort_setzen(self, passwort):
        self.passwort_hash = generate_password_hash(passwort)

    def passwort_pruefen(self, passwort):
        return check_password_hash(self.passwort_hash, passwort)


# ============================================================
# 02 - HAUSHALTE
# ============================================================

class Haushalt(db.Model):

    __tablename__ = "haushalte"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(150), nullable=False)

    erstellt_von_id = db.Column(
        db.Integer,
        db.ForeignKey("benutzer.id"),
        nullable=False
    )

    erstellt_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    aktiv = db.Column(db.Boolean, default=True, nullable=False)

    erstellt_von = db.relationship("Benutzer")

    mitglieder = db.relationship(
        "HaushaltMitglied",
        back_populates="haushalt"
    )

    einkaufslisten = db.relationship(
        "Einkaufsliste",
        back_populates="haushalt"
    )


# ============================================================
# 03 - HAUSHALT-MITGLIEDER
# ============================================================

class HaushaltMitglied(db.Model):

    __tablename__ = "haushalt_mitglieder"

    id = db.Column(db.Integer, primary_key=True)

    haushalt_id = db.Column(
        db.Integer,
        db.ForeignKey("haushalte.id"),
        nullable=False,
        index=True
    )

    benutzer_id = db.Column(
        db.Integer,
        db.ForeignKey("benutzer.id"),
        nullable=False,
        index=True
    )

    rolle = db.Column(
        db.String(30),
        default="mitglied",
        nullable=False
    )

    beigetreten_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    aktiv = db.Column(db.Boolean, default=True, nullable=False)

    haushalt = db.relationship(
        "Haushalt",
        back_populates="mitglieder"
    )

    benutzer = db.relationship(
        "Benutzer",
        back_populates="mitgliedschaften"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "haushalt_id",
            "benutzer_id",
            name="uq_haushalt_benutzer"
        ),
        db.CheckConstraint(
            "rolle IN ('administrator', 'mitglied')",
            name="ck_mitglied_rolle"
        ),
    )


# ============================================================
# 04 - KATEGORIEN
# ============================================================

class Kategorie(db.Model):

    __tablename__ = "kategorien"

    id = db.Column(db.Integer, primary_key=True)

    haushalt_id = db.Column(
        db.Integer,
        db.ForeignKey("haushalte.id"),
        nullable=False,
        index=True
    )

    name = db.Column(db.String(100), nullable=False)

    beschreibung = db.Column(db.String(255))

    symbol = db.Column(db.String(50))

    sortierung = db.Column(db.Integer, default=0, nullable=False)

    aktiv = db.Column(db.Boolean, default=True, nullable=False)

    haushalt = db.relationship("Haushalt")

    artikel = db.relationship(
        "Artikel",
        back_populates="kategorie"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "haushalt_id",
            "name",
            name="uq_kategorie_haushalt_name"
        ),
    )


# ============================================================
# 05 - ARTIKEL
# ============================================================

class Artikel(db.Model):

    __tablename__ = "artikel"

    id = db.Column(db.Integer, primary_key=True)

    haushalt_id = db.Column(
        db.Integer,
        db.ForeignKey("haushalte.id"),
        nullable=False,
        index=True
    )

    kategorie_id = db.Column(
        db.Integer,
        db.ForeignKey("kategorien.id"),
        index=True
    )

    name = db.Column(db.String(200), nullable=False)

    marke = db.Column(db.String(100))

    barcode = db.Column(db.String(50), index=True)

    standard_einheit = db.Column(
        db.String(30),
        default="Stueck",
        nullable=False
    )

    beschreibung = db.Column(db.Text)

    aktiv = db.Column(db.Boolean, default=True, nullable=False)

    erstellt_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    haushalt = db.relationship("Haushalt")

    kategorie = db.relationship(
        "Kategorie",
        back_populates="artikel"
    )

    aliasnamen = db.relationship(
        "ArtikelAlias",
        back_populates="artikel"
    )


# ============================================================
# 06 - GESCHAEFTE
# ============================================================

class Geschaeft(db.Model):

    __tablename__ = "geschaefte"

    id = db.Column(db.Integer, primary_key=True)

    haushalt_id = db.Column(
        db.Integer,
        db.ForeignKey("haushalte.id"),
        nullable=False,
        index=True
    )

    name = db.Column(db.String(150), nullable=False)

    filiale = db.Column(db.String(150))

    strasse = db.Column(db.String(150))

    hausnummer = db.Column(db.String(20))

    postleitzahl = db.Column(db.String(20))

    ort = db.Column(db.String(100))

    land = db.Column(db.String(100), default="Deutschland")

    breitengrad = db.Column(db.Numeric(9, 6))

    laengengrad = db.Column(db.Numeric(9, 6))

    aktiv = db.Column(db.Boolean, default=True, nullable=False)

    erstellt_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    haushalt = db.relationship("Haushalt")

    __table_args__ = (
        db.CheckConstraint(
            "breitengrad BETWEEN -90 AND 90",
            name="ck_geschaeft_breitengrad"
        ),
        db.CheckConstraint(
            "laengengrad BETWEEN -180 AND 180",
            name="ck_geschaeft_laengengrad"
        ),
    )


# ============================================================
# 07 - EINKAUFSLISTEN
# ============================================================

class Einkaufsliste(db.Model):

    __tablename__ = "einkaufslisten"

    id = db.Column(db.Integer, primary_key=True)

    haushalt_id = db.Column(
        db.Integer,
        db.ForeignKey("haushalte.id"),
        nullable=False,
        index=True
    )

    erstellt_von_id = db.Column(
        db.Integer,
        db.ForeignKey("benutzer.id"),
        nullable=False
    )

    name = db.Column(db.String(150), nullable=False)

    status = db.Column(
        db.String(30),
        default="offen",
        nullable=False
    )

    geplant_am = db.Column(db.Date)

    abgeschlossen_am = db.Column(db.DateTime(timezone=True))

    notiz = db.Column(db.Text)

    erstellt_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    aktualisiert_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        onupdate=utc_now,
        nullable=False
    )

    haushalt = db.relationship(
        "Haushalt",
        back_populates="einkaufslisten"
    )

    erstellt_von = db.relationship("Benutzer")

    positionen = db.relationship(
        "Einkaufsposition",
        back_populates="einkaufsliste"
    )

    __table_args__ = (
        db.CheckConstraint(
            "status IN ('offen', 'abgeschlossen', 'archiviert')",
            name="ck_einkaufsliste_status"
        ),
    )


# ============================================================
# 08 - EINKAUFSPOSITIONEN
# ============================================================

class Einkaufsposition(db.Model):

    __tablename__ = "einkaufspositionen"

    id = db.Column(db.Integer, primary_key=True)

    einkaufsliste_id = db.Column(
        db.Integer,
        db.ForeignKey("einkaufslisten.id"),
        nullable=False,
        index=True
    )

    artikel_id = db.Column(
        db.Integer,
        db.ForeignKey("artikel.id"),
        nullable=False,
        index=True
    )

    geplantes_geschaeft_id = db.Column(
        db.Integer,
        db.ForeignKey("geschaefte.id")
    )

    hinzugefuegt_von_id = db.Column(
        db.Integer,
        db.ForeignKey("benutzer.id"),
        nullable=False
    )

    erledigt_von_id = db.Column(
        db.Integer,
        db.ForeignKey("benutzer.id")
    )

    menge_geplant = db.Column(
        db.Numeric(12, 3),
        default=1,
        nullable=False
    )

    menge_gekauft = db.Column(
        db.Numeric(12, 3),
        default=0,
        nullable=False
    )

    einheit = db.Column(
        db.String(30),
        default="Stueck",
        nullable=False
    )

    preis_geplant = db.Column(db.Numeric(12, 4))

    angebot = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    angebotspreis = db.Column(db.Numeric(12, 4))

    angebot_gueltig_bis = db.Column(db.Date)

    status = db.Column(
        db.String(30),
        default="offen",
        nullable=False
    )

    prioritaet = db.Column(db.Integer, default=0, nullable=False)

    notiz = db.Column(db.Text)

    erstellt_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    erledigt_am = db.Column(db.DateTime(timezone=True))

    einkaufsliste = db.relationship(
        "Einkaufsliste",
        back_populates="positionen"
    )

    artikel = db.relationship("Artikel")

    geplantes_geschaeft = db.relationship("Geschaeft")

    hinzugefuegt_von = db.relationship(
        "Benutzer",
        foreign_keys=[hinzugefuegt_von_id]
    )

    erledigt_von = db.relationship(
        "Benutzer",
        foreign_keys=[erledigt_von_id]
    )

    kaufzuordnungen = db.relationship(
        "Kaufzuordnung",
        back_populates="einkaufsposition"
    )

    __table_args__ = (
        db.CheckConstraint(
            "menge_geplant > 0",
            name="ck_einkaufsposition_menge_geplant"
        ),
        db.CheckConstraint(
            "menge_gekauft >= 0",
            name="ck_einkaufsposition_menge_gekauft"
        ),
        db.CheckConstraint(
            "preis_geplant >= 0",
            name="ck_einkaufsposition_preis"
        ),
        db.CheckConstraint(
            "angebotspreis >= 0",
            name="ck_einkaufsposition_angebotspreis"
        ),
        db.CheckConstraint(
            "status IN ('offen', 'teilweise', 'erledigt', 'storniert')",
            name="ck_einkaufsposition_status"
        ),
    )


# ============================================================
# 09 - KASSENBONS
# ============================================================

class Kassenbon(db.Model):

    __tablename__ = "kassenbons"

    id = db.Column(db.Integer, primary_key=True)

    haushalt_id = db.Column(
        db.Integer,
        db.ForeignKey("haushalte.id"),
        nullable=False,
        index=True
    )

    geschaeft_id = db.Column(
        db.Integer,
        db.ForeignKey("geschaefte.id"),
        index=True
    )

    hochgeladen_von_id = db.Column(
        db.Integer,
        db.ForeignKey("benutzer.id"),
        nullable=False
    )

    einkaufsdatum = db.Column(db.Date, index=True)

    einkaufszeit = db.Column(db.Time)

    bonnummer = db.Column(db.String(100))

    gesamtbetrag = db.Column(db.Numeric(12, 2))

    waehrung = db.Column(
        db.String(3),
        default="EUR",
        nullable=False
    )

    original_dateiname = db.Column(db.String(255))

    dateipfad = db.Column(db.String(500))

    dateityp = db.Column(db.String(30))

    dateigroesse = db.Column(db.Integer)

    datei_hash = db.Column(db.String(64), index=True)

    ocr_text = db.Column(db.Text)

    ocr_status = db.Column(
        db.String(30),
        default="offen",
        nullable=False
    )

    bestaetigt = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    bestaetigt_am = db.Column(db.DateTime(timezone=True))

    hochgeladen_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    loeschen_am = db.Column(
        db.DateTime(timezone=True),
        index=True
    )

    datei_geloescht_am = db.Column(
        db.DateTime(timezone=True)
    )

    haushalt = db.relationship("Haushalt")

    geschaeft = db.relationship("Geschaeft")

    hochgeladen_von = db.relationship("Benutzer")

    positionen = db.relationship(
        "KassenbonPosition",
        back_populates="kassenbon"
    )

    __table_args__ = (
        db.CheckConstraint(
            "ocr_status IN ('offen', 'verarbeitet', 'fehler', 'bestaetigt')",
            name="ck_kassenbon_ocr_status"
        ),
        db.CheckConstraint(
            "dateigroesse >= 0",
            name="ck_kassenbon_dateigroesse"
        ),
    )


# ============================================================
# 10 - KASSENBON-POSITIONEN
# ============================================================

class KassenbonPosition(db.Model):

    __tablename__ = "kassenbon_positionen"

    id = db.Column(db.Integer, primary_key=True)

    kassenbon_id = db.Column(
        db.Integer,
        db.ForeignKey("kassenbons.id"),
        nullable=False,
        index=True
    )

    artikel_id = db.Column(
        db.Integer,
        db.ForeignKey("artikel.id"),
        index=True
    )

    positionsnummer = db.Column(db.Integer, nullable=False)

    original_bezeichnung = db.Column(
        db.String(255),
        nullable=False
    )

    menge = db.Column(db.Numeric(12, 3))

    einheit = db.Column(db.String(30))

    einzelpreis = db.Column(db.Numeric(12, 4))

    gesamtpreis = db.Column(db.Numeric(12, 2))

    rabatt = db.Column(
        db.Numeric(12, 2),
        default=0,
        nullable=False
    )

    angebot = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    positionsart = db.Column(
        db.String(30),
        default="artikel",
        nullable=False
    )

    ocr_sicherheit = db.Column(db.Numeric(5, 2))

    bestaetigt = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    kassenbon = db.relationship(
        "Kassenbon",
        back_populates="positionen"
    )

    artikel = db.relationship("Artikel")

    kaufzuordnungen = db.relationship(
        "Kaufzuordnung",
        back_populates="kassenbon_position"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "kassenbon_id",
            "positionsnummer",
            name="uq_kassenbon_positionsnummer"
        ),
        db.CheckConstraint(
            "ocr_sicherheit BETWEEN 0 AND 100",
            name="ck_kassenbonposition_ocr_sicherheit"
        ),
        db.CheckConstraint(
            "positionsart IN ('artikel', 'rabatt', 'pfand', 'retoure', 'sonstiges')",
            name="ck_kassenbonposition_art"
        ),
    )


# ============================================================
# 11 - KAUFZUORDNUNGEN
# ============================================================

class Kaufzuordnung(db.Model):

    __tablename__ = "kaufzuordnungen"

    id = db.Column(db.Integer, primary_key=True)

    einkaufsposition_id = db.Column(
        db.Integer,
        db.ForeignKey("einkaufspositionen.id"),
        index=True
    )

    kassenbon_position_id = db.Column(
        db.Integer,
        db.ForeignKey("kassenbon_positionen.id"),
        nullable=False,
        index=True
    )

    zugeordnete_menge = db.Column(
        db.Numeric(12, 3),
        nullable=False
    )

    zugeordneter_betrag = db.Column(db.Numeric(12, 2))

    zuordnungsart = db.Column(
        db.String(30),
        default="manuell",
        nullable=False
    )

    uebereinstimmung = db.Column(db.Numeric(5, 2))

    zusatzkauf = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    bestaetigt = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    bestaetigt_von_id = db.Column(
        db.Integer,
        db.ForeignKey("benutzer.id")
    )

    bestaetigt_am = db.Column(db.DateTime(timezone=True))

    erstellt_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    einkaufsposition = db.relationship(
        "Einkaufsposition",
        back_populates="kaufzuordnungen"
    )

    kassenbon_position = db.relationship(
        "KassenbonPosition",
        back_populates="kaufzuordnungen"
    )

    bestaetigt_von = db.relationship("Benutzer")

    __table_args__ = (
        db.CheckConstraint(
            "zugeordnete_menge > 0",
            name="ck_kaufzuordnung_menge"
        ),
        db.CheckConstraint(
            "uebereinstimmung BETWEEN 0 AND 100",
            name="ck_kaufzuordnung_uebereinstimmung"
        ),
        db.CheckConstraint(
            "zuordnungsart IN ('automatisch', 'manuell')",
            name="ck_kaufzuordnung_art"
        ),
        db.CheckConstraint(
            "(zusatzkauf = true AND einkaufsposition_id IS NULL) OR "
            "(zusatzkauf = false AND einkaufsposition_id IS NOT NULL)",
            name="ck_kaufzuordnung_zusatzkauf"
        ),
    )


# ============================================================
# 12 - ARTIKEL-ALIAS
# ============================================================

class ArtikelAlias(db.Model):

    __tablename__ = "artikel_alias"

    id = db.Column(db.Integer, primary_key=True)

    artikel_id = db.Column(
        db.Integer,
        db.ForeignKey("artikel.id"),
        nullable=False,
        index=True
    )

    geschaeft_id = db.Column(
        db.Integer,
        db.ForeignKey("geschaefte.id"),
        index=True
    )

    aliasname = db.Column(
        db.String(255),
        nullable=False,
        index=True
    )

    alias_normalisiert = db.Column(
        db.String(255),
        nullable=False,
        index=True
    )

    quelle = db.Column(
        db.String(30),
        default="manuell",
        nullable=False
    )

    verwendungen = db.Column(
        db.Integer,
        default=0,
        nullable=False
    )

    bestaetigt = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    erstellt_am = db.Column(
        db.DateTime(timezone=True),
        default=utc_now,
        nullable=False
    )

    artikel = db.relationship(
        "Artikel",
        back_populates="aliasnamen"
    )

    geschaeft = db.relationship("Geschaeft")

    __table_args__ = (
        db.CheckConstraint(
            "verwendungen >= 0",
            name="ck_artikel_alias_verwendungen"
        ),
        db.CheckConstraint(
            "quelle IN ('manuell', 'ocr')",
            name="ck_artikel_alias_quelle"
        ),
    )

class Einkaufsort(db.Model):
    """Manuell erfasste Menge pro Filiale, unabhängig vom geplanten Geschäft."""
    __tablename__ = 'einkaufsorte'
    position_id = db.Column(db.Integer, db.ForeignKey('einkaufspositionen.id'), primary_key=True)
    geschaeft_id = db.Column(db.Integer, db.ForeignKey('geschaefte.id'), primary_key=True, index=True)
    menge = db.Column(db.Numeric(12, 3), nullable=False)
    __table_args__ = (db.CheckConstraint('menge > 0 AND menge <= 999999999.999',
                                         name='ck_einkaufsort_menge'),)
