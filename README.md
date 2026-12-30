# Einkaufsliste Online

## Aktueller Stand – 20.12.2026

**Entwicklungsstand:** Abschlussprüfung Phase 6.11 durchgeführt; Gesamtabschlussfreigabe nach bestätigter GitHub-Sicherung ausstehend. Die produktive Online-Bereitstellung und Produktionsfreigabe sind offen.

- [PROJEKTABSCHLUSS_611.md](PROJEKTABSCHLUSS_611.md) – Projektziele, Funktions- und Testnachweise
- [BENUTZERHANDBUCH.md](BENUTZERHANDBUCH.md) – lokaler Start, Bedienung und fachliche Grenzen
- [BETRIEBSUEBERGABE.md](BETRIEBSUEBERGABE.md) – technische Übergabe, Sicherung und offene Produktionsabnahmen
- [BETRIEBSKONZEPT_610.md](BETRIEBSKONZEPT_610.md) – ursprünglicher Hostingvergleich
- [BETRIEB_610789.md](BETRIEB_610789.md) – Betriebs- und Sicherungsvorlagen

Die nachfolgenden Entwicklungsabschnitte dokumentieren historische Zwischenstände. Insbesondere frühere Aufzählungen geplanter Funktionen und Tabellengrößen entsprechen dem jeweiligen historischen Stand.


## 1. Projektbeschreibung

Einkaufsliste Online ist eine browserbasierte
Webanwendung zur digitalen Organisation,
Verwaltung und Auswertung von Einkaeufen.

Die Anwendung wird schrittweise entwickelt
und soll zukuenftig sowohl am Computer als
auch auf mobilen Endgeraeten nutzbar sein.

Projektverantwortlicher: Michael Schlicht

## 2. Projektziele

- Digitale Verwaltung von Einkaufslisten
- Gemeinsame Nutzung innerhalb eines Haushalts
- Benutzerbezogene Zugriffskontrolle
- Zentrale Artikelverwaltung
- Verwaltung von Geschaeften und Kategorien
- Dokumentation getaetigter Einkaeufe
- Digitale Verarbeitung von Kassenbons
- Auswertung von Einkaufsdaten
- Responsive Benutzeroberflaeche
- Moeglichst geringe laufende Kosten

## 3. Technische Architektur

| Komponente | Technologie |
|---|---|
| Programmiersprache | Python |
| Backend | Flask |
| Frontend | HTML, CSS, Jinja2 |
| Datenbank | SQLite |
| Datenbankzugriff | SQLAlchemy |
| Datenbankmigration | Flask-Migrate / Alembic |
| Benutzerverwaltung | Flask-Login |
| Formularschutz | Flask-WTF / CSRF |
| Entwicklungsumgebung | Visual Studio Code |
| Versionsverwaltung | Git |
| Repository | GitHub |

## 4. Bereits implementierte Funktionen

### Benutzerverwaltung

- Benutzerregistrierung
- Passwort-Hashing
- Benutzeranmeldung
- Benutzerabmeldung
- Geschuetzter Benutzerbereich
- Personalisierte Benutzerbegruessung
- Automatische Weiterleitung
- Zugriffskontrolle
- Sichere Sitzungsverwaltung
- Automatischer Sitzungsablauf

### Benutzeroberflaeche

- Einheitliches schwarz-oranges Design
- Responsive Darstellung
- Oeffentliche Startseite
- Registrierungsseite
- Anmeldeseite
- Geschuetzter Benutzerbereich
- Navigation zwischen den Seiten
- Rueckmeldungen zu Benutzeraktionen

### Datenbank

- Relationale Datenbankstruktur
- 13 Datenbanktabellen inklusive Alembic-Versionstabelle
- Fremdschluesselbeziehungen
- Datenbankmigrationen
- Datenbanksicherungen
- Integritaetspruefungen
- Kontrollierte Testdatenbereinigung

## 5. Geplanter Funktionsumfang

Die folgenden Funktionen befinden sich
noch in der Planung oder weiteren Entwicklung:

- Haushaltsverwaltung
- Gemeinsame Einkaufslisten
- Artikelverwaltung
- Kategorienverwaltung
- Geschaefteverwaltung
- Verwaltung von Einkaufspositionen
- Kassenbonverwaltung
- Automatisierte Kassenbonverarbeitung
- Kaufzuordnungen
- Einkaufsstatistiken
- Mobile Nutzung ausserhalb des Heimnetzwerks
- Onlinebereitstellung

## 6. Sicherheitskonzept

### Benutzeranmeldung

- Passwoerter werden nicht im Klartext gespeichert.
- Geschuetzte Seiten erfordern eine Anmeldung.
- Nicht angemeldete Benutzer werden weitergeleitet.
- Externe Weiterleitungsziele werden abgewiesen.

### Sitzungsverwaltung

| Sicherheitsmerkmal | Einstellung |
|---|---|
| Maximale Inaktivitaet | 30 Minuten |
| Maximale Sitzungsdauer | 12 Stunden |
| Session-Schutz | strong |
| HttpOnly | Aktiv |
| SameSite | Lax |
| Secure im lokalen HTTP-Betrieb | Inaktiv |
| Secure im HTTPS-Testbetrieb | Aktiv |
| Remember-me | Deaktiviert |
| CSRF-Schutz | Aktiv |
| Browser-Cache-Schutz | Aktiv |

Der Sitzungsablauf wird bei der naechsten
dynamischen Anfrage erkannt.

### Browser-Cache-Schutz

Dynamische Seiten erhalten HTTP-Header,
welche die Speicherung im regulaeren
HTTP-Cache untersagen.

Nach der Abmeldung ist fuer den erneuten
serverseitigen Zugriff auf geschuetzte
Inhalte eine Anmeldung erforderlich.

Die Browser-Zurueck-Funktion wurde im
lokalen Testbrowser erfolgreich geprueft.

### Vertrauliche Daten

Datenbanken, Sicherungsdateien, geheime
Schluessel und Zugangsdaten gehoeren
nicht in das GitHub-Repository.

## 7. Projektstruktur

    Einkaufsliste_Online/
    |
    |-- app.py
    |-- config.py
    |-- extensions.py
    |-- models/
    |-- routes/
    |   |-- auth.py
    |-- services/
    |   |-- auth_service.py
    |-- templates/
    |   |-- index.html
    |   |-- login.html
    |   |-- register.html
    |   |-- benutzerbereich.html
    |-- static/
    |   |-- css/
    |       |-- style.css
    |-- migrations/
    |-- PROJEKTSTATUS.md
    |-- README.md

Die Darstellung zeigt die wesentlichen
Projektbestandteile und ist nicht vollstaendig.

## 8. Anwendung lokal starten

Voraussetzung ist eine bereits eingerichtete
Python-Umgebung mit installierten Abhaengigkeiten,
konfiguriertem geheimem Schluessel und
initialisierter Datenbank.

Virtuelle Umgebung unter Windows aktivieren:

    .\.venv\Scripts\Activate.ps1

Anwendung starten:

    python app.py

Anwendung im Browser aufrufen:

    http://127.0.0.1:5000

Entwicklungsserver beenden:

    STRG + C

Der Flask-Entwicklungsserver ist nicht
fuer den produktiven Onlinebetrieb vorgesehen.

## 9. Testergebnisse

### Phase 6.4.6

| Testreihe | Bestanden |
|---|---:|
| Geschuetzter Benutzerbereich | 11 von 11 |
| Technische Weiterleitungstests | 8 von 8 |
| Automatisierte Sitzungsverwaltung | 10 von 10 |
| Praktische Sitzungstests | 5 von 5 |
| Session-Cookies | 18 von 18 |
| Automatisierter Browser-Cache-Schutz | 12 von 12 |
| Praktischer Browser-Cache-Schutz | 5 von 5 |
| Abschliessende Sicherheitstests | 12 von 12 |
| Gesamt | 81 von 81 |

Erfolgsquote der dokumentierten Testreihen: 100 %.

Die Summe enthaelt auch wiederholte
Funktionspruefungen.

## 10. Datenbankstatus

Stand: 10.12.2026

- Datenbanktabellen: 13
- Registrierte Benutzer: 0
- Verbliebene Testbenutzer: 0
- Fremdschluesselverletzungen: 0
- Integritaetspruefung: bestanden
- Datenbanksicherung: erfolgreich
- Testdatenbereinigung: erfolgreich

Der notwendige Alembic-Versionsdatensatz
bleibt erhalten.

## 11. Entwicklungsstand

| Entwicklungsbereich | Status |
|---|---|
| Benutzerregistrierung | Implementiert |
| Benutzeranmeldung | Freigegeben |
| Benutzerabmeldung | Freigegeben |
| Geschuetzte Seiten | Implementiert und getestet |
| Sitzungsverwaltung | Implementiert und getestet |
| Session-Cookies | Implementiert und getestet |
| Browser-Cache-Schutz | Implementiert und getestet |
| Abschliessende Sicherheitstests | Bestanden |
| Haushaltsverwaltung | Weitere Entwicklung |
| Einkaufslistenverwaltung | Weitere Entwicklung |
| Onlinebereitstellung | Ausstehend |

## 12. Offene Sicherheitsanforderungen

Vor einer produktiven Onlinebereitstellung
sind weitere Massnahmen erforderlich:

- Tatsächlicher HTTPS-Onlinebetrieb
- Serverseitige Sperrung kopierter Sitzungscookies
- Schutz gegen Wiederverwendung alter Sitzungen
  bei erneut vergebenen Benutzer-IDs
- Produktionsgeeigneter WSGI-Server
- Deaktivierung des Debugmodus
- Browseruebergreifende Sicherheitspruefungen
- Tests auf echten mobilen Endgeraeten
- Schutz vor automatisierten Anmeldeversuchen
- Pruefung der Zugriffskontrolle auf zukuenftige
  Haushalts- und Einkaufsdaten

Bestandene lokale Tests stellen keine
vollstaendige Produktionsfreigabe dar.

## 13. Kostenuebersicht

| Kostenbereich | Bisherige Zusatzkosten |
|---|---:|
| Entwicklungssoftware | 0,00 EUR |
| Python und Flask | 0,00 EUR |
| SQLite | 0,00 EUR |
| Git und GitHub | 0,00 EUR |
| Hosting | 0,00 EUR |
| Gesamt | 0,00 EUR |

Zukuenftige Hostingkosten sind noch nicht festgelegt.

## 14. Projektdokumentation

Weitere technische Informationen,
Entwicklungsfortschritte und Pruefergebnisse
befinden sich in der Datei:

[PROJEKTSTATUS.md](PROJEKTSTATUS.md)

## 15. Projektverantwortlicher

Michael Schlicht

Projekt: Einkaufsliste Online

Entwicklungsstand: 10.12.2026

Status: In Entwicklung

## 16. Abschlussfreigabe Phase 6.4.6

Freigabedatum: 10.12.2026

Freigabe durch: Michael Schlicht

- Geschuetzte Seiten: freigegeben
- Sitzungsverwaltung: freigegeben
- Session-Cookies: freigegeben
- Browser-Cache-Schutz: freigegeben
- Funktions- und Sicherheitspruefungen: 81 von 81 bestanden
- Dokumentation: abgeschlossen
- Datenbankbereinigung: abgeschlossen

Die Phase ist mit erfolgreicher und
bestaetigter GitHub-Sicherung vollstaendig
abgeschlossen.

Die Freigabe gilt fuer die lokale
Entwicklungsumgebung.

## 17. Phase 6.4.7 - Optimierung der Benutzeroberflaeche

Bearbeitungsdatum: 10.12.2026
Projektverantwortlicher: Michael Schlicht

### 17.1 Technische Neuerungen

Die bestehende Benutzeroberflaeche wurde
weiterentwickelt und optimiert.

Umgesetzte Funktionen:

- Einheitliches Schwarz-Orange-Design
- Zentrale CSS-Farbdefinitionen
- Optimierte Login-Seite
- Optimierte Registrierungsseite
- Responsives Layout
- Verbesserte Benutzerfreundlichkeit
- Passwortsichtbarkeit ueber Augensymbole
- Separate Steuerung beider Passwortfelder
- Dynamischer Passwortzeichenzaehler
- Live-Validierung der Passwortanforderungen
- Live-Pruefung der Passwortuebereinstimmung
- Unterstuetzung von Unicode-Zeichen
- Tastaturnavigation
- Optische Fokusanzeige

### 17.2 Passwortanforderungen

- Mindestlaenge: 12 Zeichen
- Maximallaenge: 128 Zeichen
- Unterstuetzung von Umlauten
- Unterstuetzung von Emojis
- Uebereinstimmung beider Passwortfelder
- Dynamische Anzeige der erfuellten Anforderungen
- Sichtbare Rueckmeldung bei ungueltigen Eingaben

Die genannten Funktionen wurden im Rahmen
der clientseitigen Validierung geprueft.

### 17.3 Geaenderte Programmdateien

| Datei | Beschreibung |
|---|---|
| static/css/style.css | Gestaltung und responsives Layout |
| static/js/script.js | Benutzerinteraktion und Live-Validierung |
| templates/login.html | Optimierte Anmeldeseite |
| templates/register.html | Optimierte Registrierungsseite |

### 17.4 Testergebnisse

| Pruefbereich | Bestanden |
|---|---:|
| Vorheriger dokumentierter Projektstand | 81 von 81 |
| Benutzeroberflaeche und Funktionspruefungen | 33 von 33 |
| Passwortgrenzen und Unicode | 7 von 7 |
| Tastaturnavigation und Fokus | 8 von 8 |
| Passwortschutz bei Seitenwechsel | 7 von 7 |
| Passwortspeicherung und Protokollierung | 6 von 6 |
| Neue Pruefungen der Phase 6.4.7 | 61 von 61 |
| Gesamter dokumentierter Pruefstand | 142 von 142 |

Erfolgsquote: 100 Prozent

Die Gesamtsumme enthaelt auch wiederholte
Funktions- und Sicherheitspruefungen.

### 17.5 Datenschutz und Passwortschutz

Folgende Bereiche wurden untersucht:

- Local Storage
- Session Storage
- JavaScript-lesbare Browser-Cookies
- Browserkonsole
- JavaScript-Quellcode
- Serverseitiger Quellcode
- Passwortschutz bei Seitenwechseln
- Passwortschutz beim Neuladen
- Passwortschutz bei Browsernavigation

In den untersuchten Browserspeichern
wurde das Testpasswort nicht gefunden.

Die gezielte Quellcodepruefung ergab
keine Hinweise auf eine explizite
Passwortausgabe.

Eine erneute Passwortuebermittlung,
die Kontrolle gespeicherter Passwort-Hashes
und die Untersuchung von HttpOnly-Cookies
waren nicht Bestandteil dieser Testreihe.

### 17.6 Browserkompatibilitaet

Die praktischen Pruefungen wurden mit
Microsoft Edge durchgefuehrt.

Zunaechst festgestellte Browserfehlermeldungen
standen nach einer Kontrollpruefung im
Zusammenhang mit Browsererweiterungen.

Nach voruebergehender Deaktivierung
der betreffenden Erweiterungen:

- Sichtbare JavaScript-Fehlermeldungen: 0
- Sichtbare Warnmeldungen: 0
- Sichtbare Passwortausgaben: 0

Die Zuordnung einzelner Fehlermeldungen
zu bestimmten Erweiterungen wurde
nicht separat untersucht.

Node.js war nicht installiert.
Die praktische JavaScript-Pruefung
erfolgte im Browser.

### 17.7 Datenbank und Kosten

- Keine neuen Benutzerkonten bei den
  abschliessenden UI-Pruefungen
- Keine vorgesehenen Aenderungen am Datenbankschema
- Abschliessende Datenbankpruefung: bestanden
- Zusaetzliche Entwicklungskosten: 0,00 EUR
- Bisherige Zusatzkosten gesamt: 0,00 EUR

### 17.8 Einschraenkungen

Die bestandenen lokalen Pruefungen
stellen keine vollstaendige
Sicherheitszertifizierung dar.

Die Anwendung ist weiterhin
in der Entwicklungsphase.

Die bereits dokumentierten
Sicherheitsanforderungen fuer den
spaeteren Produktivbetrieb bleiben bestehen.

Weitere browseruebergreifende Pruefungen
und Tests auf echten mobilen Endgeraeten
sind weiterhin erforderlich.

### 17.9 Abschlussstatus

- Technische Umsetzung: abgeschlossen
- Dokumentierte Funktionspruefungen: bestanden
- Freigabe Schritt 6.5.1: erteilt
- Freigabe Schritt 6.5.2: erteilt
- Freigabe Schritt 6.5.3: erteilt
- Freigabe Schritt 6.5.4: erteilt
- Abschlussdokumentation: abgeschlossen
- Abschliessende Git-Pruefung: bestanden
- Abschliessende Datenbankpruefung: bestanden
- Offizielle Phasenfreigabe: erteilt am 10.12.2026 durch Michael Schlicht
- Git-Commit: erfolgreich erstellt (d08c597)
- GitHub-Sicherung: erfolgreich bestaetigt

Die Phase 6.4.7 wurde technisch abgeschlossen, offiziell freigegeben und erfolgreich auf GitHub gesichert.

Weitere technische Informationen befinden
sich in der PROJEKTSTATUS.md.

### Ergebnisse der abschliessenden Kontrollen

- Git-Formatierungspruefung: Exit-Code 0
- Git-Geheimnismusterpruefung: 6 Dateien
- Verdaechtige Muster: 0
- Datenbanktabellen gesamt: 13
- Fachliche Tabellen: 12
- Registrierte Benutzer: 0
- Fachliche Datensaetze: 0
- Alembic-Versionsdatensaetze: 1
- Datenbankintegritaet: OK
- Fremdschluesselverletzungen: 0
- Datenbankpruefung: Exit-Code 0
- Zusaetzliche Entwicklungskosten: 0,00 EUR

Die Datenbankpruefung erfolgte ausschliesslich
im Lesemodus.

Die automatisierte Geheimnismusterpruefung
ersetzt keine vollstaendige Sicherheitsanalyse.

### Bestaetigung der GitHub-Sicherung

- Sicherungsdatum: 10.12.2026
- Entwicklungscommit: d08c5979dc9eb1ba1561d230a05f34a5622bd1ea
- Branch: main
- GitHub-Push: erfolgreich
- Git Fetch: erfolgreich
- Lokale und externe Commit-ID: identisch
- Working Tree nach Entwicklungscommit: clean
- Offizielle Phasenfreigabe: erteilt
- Technischer Entwicklungsstand: abgeschlossen

Die abschliessende Dokumentation wird
in einem separaten Dokumentationscommit gesichert.

---

## 18. Phase 6.4.8 - Funktions- und Sicherheitstests

Dokumentationsstand: 12.12.2026

Projektverantwortlicher: Michael Schlicht

Die Phase 6.4.8 dient der systematischen
Ueberpruefung der implementierten Benutzerverwaltung
und der zugehoerigen Sicherheitsmechanismen.

Dieser Abschnitt dokumentiert den neuen Entwicklungsstand.
Fruehere Statusangaben bleiben als historische
Entwicklungsnachweise erhalten.

### 18.1 Zielsetzung und Pruefstrategie

Die vorhandenen Funktionen wurden einzeln
und innerhalb vollstaendiger Benutzerablaeufe
untersucht.

Die Pruefungen erfolgten unter Verwendung von:

- Python unittest
- Flask-Testclient
- Isolierten SQLite-Testdatenbanken
- Fiktiven Testbenutzern
- Aktiviertem CSRF-Schutz
- Praktischen Browserpruefungen in Microsoft Edge
- Responsiver Geraetesimulation
- Lesenden Datenbankpruefungen
- SHA-256-Vergleichen
- Git-Status- und Commit-Kontrollen

Gepruefter Entwicklungscommit:

`84b133629ec967aa6a0907633c0fe4bca07d20cc`

Der Anwendungscode wurde waehrend
der Testphase nicht veraendert.

Die Originaldatenbank blieb an den
dokumentierten Kontrollzeitpunkten unveraendert.

### 18.2 Gesamtergebnis des Pruefplans

| Pruefbereich | Geplant | Bestanden | Zurueckgestellt |
|---|---:|---:|---:|
| Registrierung und Eingabevalidierung | 15 | 15 | 0 |
| Passwortschutz und Hashverfahren | 10 | 10 | 0 |
| Anmeldung und Abmeldung | 12 | 12 | 0 |
| Zugriffsschutz und Sitzungsverwaltung | 12 | 12 | 0 |
| CSRF-Schutz und manipulierte Eingaben | 12 | 12 | 0 |
| Benutzeroberflaeche und Browserkompatibilitaet | 15 | 13 | 2 |
| Uebergreifender Funktionstest | 8 | 8 | 0 |
| Datenbank- und Datenschutzkontrolle | 10 | 10 | 0 |
| Gesamt | 94 | 92 | 2 |

| Qualitaetskennzahl | Ergebnis |
|---|---:|
| Regulaere geplante Testfaelle | 94 |
| Erfolgreiche regulaere Testfaelle | 92 |
| Erfolgreiche automatisierte Testfaelle | 83 |
| Erfolgreiche praktische Browserpruefungen | 9 |
| Bestaetigte praktische Einzelkriterien | 88 |
| Zurueckgestellte Browserpruefungen | 2 |
| Pruefplanerfuellung | 97,9 % |
| Erfolgsquote finaler regulaerer Testauswertungen | 100 % |
| Zusaetzliche technische Abschlusskontrollen | 14 von 14 |
| Kumulative erfolgreiche Projektpruefungen | 263 |

Die kumulative Kennzahl von 263 enthaelt
fruehere Projektpruefungen und Wiederholungspruefungen.

Die 88 praktischen Einzelkriterien und die
14 zusaetzlichen technischen Abschlusskontrollen
werden nicht erneut zum regulaeren Pruefplan addiert.

DB-09 meldete einen erfolgreichen Teststatus,
obwohl keine Logdateien zur Inhaltspruefung
vorhanden waren.

Die beiden zurueckgestellten Browserpruefungen
werden nicht als bestanden gewertet.

### 18.3 Funktions- und Sicherheitspruefungen

Die vorgesehenen Tests bestaetigten unter anderem:

- Benutzerregistrierung und Eingabevalidierung
- Schutz vor doppelten E-Mail-Adressen
- Passwortlaengen von 12 bis 128 Zeichen
- Speicherung von Passwort-Hashes
- Verwendung individueller Salts
- Anmeldung und Abmeldung
- Ablehnung falscher Zugangsdaten
- Ablehnung inaktiver Benutzerkonten
- Zugriffsschutz geschuetzter Seiten
- Nicht permanente Benutzersitzungen
- Inaktivitaetsgrenze von 1800 Sekunden
- Maximale Sitzungsdauer von 43200 Sekunden
- CSRF-Schutz
- Behandlung ausgewaehlter manipulierter Eingaben
- HTML-Escaping
- Schutz vor untersuchten externen Weiterleitungszielen
- Browser-Cache-Schutz

Alle acht uebergreifenden Funktionstests
auf Anwendungsebene wurden bestanden.

Das beobachtete Passwort-Hashverfahren
verwendet scrypt mit N=32768, r=8 und p=1.

Eine gesonderte Bewertung der Hashparameter
fuer den spaeteren Produktivbetrieb bleibt erforderlich.

Die uebergreifenden Funktionstests erfolgten
mit dem Flask-Testclient und nicht mit
einer vollstaendigen Browserautomatisierung.

### 18.4 Browserkompatibilitaet

| Browser oder Darstellungsart | Ergebnis |
|---|---|
| Microsoft Edge | Bestanden |
| Google Chrome | Zurueckgestellt |
| Mozilla Firefox | Zurueckgestellt |
| Desktop-Darstellung | Bestanden |
| Tablet-Simulation | Bestanden |
| Smartphone-Simulation | Bestanden |
| Passwortsichtbarkeit | Bestanden |
| Live-Passwortvalidierung | Bestanden |
| Tastaturnavigation und Fokus | Bestanden |
| Browsernavigation und Zugriffsschutz | Bestanden |
| Neuladen und Cache | Bestanden |

Gepruefte Bildschirmgroessen:

- 1920 x 1080 Pixel
- 1366 x 768 Pixel
- 768 x 1024 Pixel
- 1024 x 768 Pixel
- 390 x 844 Pixel
- 320 x 568 Pixel

Die praktischen Browserpruefungen wurden
in Microsoft Edge durchgefuehrt.

Die Tablet- und Smartphone-Darstellungen
wurden mittels Browser-Geraetesimulation getestet.

Physische mobile Endgeraete wurden
in dieser Testphase nicht geprueft.

### 18.5 Datenbank und Datenschutz

| Merkmal | Ergebnis |
|---|---|
| Datenbanktabellen gesamt | 13 |
| Fachliche Tabellen | 12 |
| Fremdschluesseldefinitionen laut Pragma-Auswertung | 24 |
| Fremdschluesselverletzungen | 0 |
| Registrierte Benutzer | 0 |
| Fachliche Datensaetze | 0 |
| Alembic-Versionsdatensaetze | 1 |
| Alembic-Revision | f7c4eff41ea3 |
| Lokaler Migrations-Head | Uebereinstimmend |
| Datenbankintegritaet | OK |
| SQLite-Nebendateien | 0 |
| Verbliebene temporaere Testobjekte | 0 |
| Gepruefte Git-Dateien zum Testzeitpunkt | 26 |
| Auffaellige Dateinamen | 0 |
| Pruefbare Logdateien | 0 |

Die Originaldatenbank befindet sich
ausserhalb des Git-Repositorys.

Die Datenbankkontrollen erfolgten lesend.

Die SHA-256-Vergleiche bestaetigten
den unveraenderten Datenbankstand.

Die temporaeren Testdatenbanken wurden entfernt.

Es waren keine pruefbaren Logdateien vorhanden.
Eine Aussage zur Datenschutzqualitaet
der aktiven Protokollierung ist daher nicht moeglich.

Die Kontrolle sensibler Dateitypen ersetzt
keine vollstaendige Geheimnispruefung
der Dateiinhalte oder der gesamten Git-Historie.

### 18.6 Abweichungen und Korrekturmassnahmen

| Abweichung | Korrekturmassnahme | Status |
|---|---|---|
| Zusaetzlicher Testfall im Authentifizierungs-Erstlauf | Hilfsmethode umbenannt | Behoben |
| Fehlerhafte JavaScript-Erwartung im UI-Erstlauf | Testerwartung angepasst | Behoben |
| Unterbrochene automatische Testdatenbereinigung | Separate technische Kontrolle | Behoben |
| Zwei verbliebene Browser-Testverzeichnisse | Freigegebene gezielte Bereinigung | Behoben |

Die korrigierten Testauswertungen
wurden erfolgreich abgeschlossen.

Nach der gezielten Testdatenbereinigung
wurden 14 von 14 technischen
Abschlusskontrollen bestanden.

Aenderungen am Anwendungscode
waren zur Behebung nicht erforderlich.

### 18.7 Offene Anforderungen

Fuer den spaeteren Produktivbetrieb
bleiben insbesondere folgende Punkte offen:

- Google Chrome und Mozilla Firefox
- Tests auf physischen mobilen Endgeraeten
- Vollstaendige Barrierefreiheitspruefung
- Reale HTTPS- und TLS-Pruefungen
- Bewertung der Passwort-Hashparameter
- Weiterfuehrende Cookie- und Sitzungssicherheitspruefungen
- Dynamische Pruefung exakter Sitzungszeitgrenzen
- Pruefung abgelaufener und sitzungsfremder CSRF-Token
- Schutz vor Brute-Force-Angriffen
- Content Security Policy
- Vollstaendiger Penetrationstest
- Inhaltspruefung aktiver Logdateien
- Vollstaendige Geheimnispruefung der Git-Historie
- Fremdschluesseldurchsetzung bei schreibenden Verbindungen
- Wiederherstellung aus Datensicherungen
- Vollstaendige datenschutzrechtliche Bewertung
- Produktionssicherheitspruefung
- Dauerhafte Speicherung reproduzierbarer Testskripte
- Archivierung der urspruenglichen Rohprotokolle
- Kontrollierter Beendigungsmechanismus fuer Testserver

Die bestandenen lokalen Pruefungen stellen
keine Produktionsfreigabe, vollstaendige
Sicherheitszertifizierung oder DSGVO-Zertifizierung dar.

### 18.8 Kostenuebersicht

| Kostenposition | Zusatzkosten |
|---|---:|
| Automatisierte Funktionstests | 0,00 EUR |
| Automatisierte Sicherheitstests | 0,00 EUR |
| Praktische Browserpruefungen | 0,00 EUR |
| Datenbankpruefungen | 0,00 EUR |
| Testdatenbereinigung | 0,00 EUR |
| Zusaetzliche Software | 0,00 EUR |
| Zusatzkosten dieser Phase gesamt | 0,00 EUR |
| Bisherige Zusatzkosten gesamt | 0,00 EUR |

Bestehende Lizenzkosten und persoenlicher
Zeitaufwand sind nicht Bestandteil
dieser Zusatzkostenrechnung.

### 18.9 Entwicklungsstand und Freigabe

| Fortschrittskennzahl | Ergebnis |
|---|---:|
| Phase 6.4 - freigegebene Teilphasen | 8 von 9 |
| Phase 6.4 - Fortschritt | 88,9 % |
| Phase 6.4.8 - freigegebene Arbeitsschritte | 12 von 12 |
| Phase 6.4.8 - Fortschritt | 100 % |
| Regulaerer Pruefplan | 92 von 94 |
| Pruefplanerfuellung | 97,9 % |

Aktueller Abschlussstatus:

- Arbeitsschritte 6.4.8.1 bis 6.4.8.12: freigegeben
- Regulaere durchgefuehrte Testfaelle: erfolgreich
- Zurueckgestellte Browserpruefungen: 2
- Technische Abschlusskontrollen: bestanden
- Testdatenbereinigung: abgeschlossen
- Originaldatenbank: unveraendert
- Anwendungscode: unveraendert
- Testabschlussbericht: erstellt
- Abschlussdokumentation: freigegeben am 12.12.2026
- Offizielle Freigabe Phase 6.4.8: erteilt am 12.12.2026
- Git-Commit der Abschlussdokumentation: ausstehend
- GitHub-Sicherung: ausstehend

Naechste Arbeitsschritte:

- 6.4.9 - Entwicklungsstand auf GitHub sichern

### 18.10 Weiterfuehrende Dokumentation

Weitere technische Informationen und
detaillierte Testergebnisse befinden sich in:

- [PROJEKTSTATUS.md](PROJEKTSTATUS.md)
- [TESTABSCHLUSSBERICHT_6.4.8.md](TESTABSCHLUSSBERICHT_6.4.8.md)

Die Testergebnisse basieren auf den
Terminalausgaben der ausgefuehrten Pruefskripte
und den bestaetigten praktischen Browserpruefungen.

Die automatisierten Testskripte und
urspruenglichen Rohprotokolle wurden
noch nicht vollstaendig und dauerhaft
im Repository archiviert.

Die Phase 6.4.8 wurde nach Abschluss
der Dokumentation ausdruecklich freigegeben.

Die anschliessende GitHub-Sicherung
erfolgt im Arbeitsschritt 6.4.9.

---

### 18.11 Offizielles Phasenfreigabeprotokoll

Offizielle Entwicklungsfreigabe der Phase 6.4.8

| Merkmal | Ergebnis |
|---|---|
| Freigabedatum | 12.12.2026 |
| Projektverantwortlicher | Michael Schlicht |
| Abschlussdokumentation 6.4.8.11 | Freigegeben |
| Offizielle Phasenfreigabe 6.4.8.12 | Freigegeben |
| Phase 6.4.8 | 12 von 12 Arbeitsschritten |
| Fortschritt Phase 6.4.8 | 100 % |
| Fortschritt Phase 6.4 | 88,9 % |
| Freigegebene Teilphasen Phase 6.4 | 8 von 9 |
| Regulaerer Pruefplan | 92 von 94 |
| Pruefplanerfuellung | 97,9 % |
| Automatisierte Testfaelle | 83 von 83 |
| Praktische Browserpruefungen | 9 von 9 |
| Praktische Einzelkriterien | 88 von 88 |
| Technische Abschlusskontrollen | 14 von 14 |
| Nachtraegliche Dokumentationskontrollen | 47 von 47 |
| Abschliessende Dokumentationskontrollen | 205 von 205 |
| Dokumentationskontrollen zusammen | 252 von 252 |
| Kumulative erfolgreiche Projektpruefungen | 263 |
| Zurueckgestellte Browserpruefungen | 2 |
| Originaldatenbank | Unveraendert |
| Anwendungscode | Unveraendert |
| Zusatzkosten | 0,00 EUR |
| Git-Commit der Dokumentation | Ausstehend |
| GitHub-Sicherung | Ausstehend |

Die 252 Dokumentationskontrollen werden separat
gefuehrt und nicht zu den 263 kumulativen
Projektpruefungen addiert.

Die Ergebnisse 47 von 47 und 205 von 205
beziehen sich auf die dokumentierten Kontrollen
vor Eintragung der endgueltigen Freigabevermerke.

### Nachtraegliche Dokumentationskontrolle

Bei der Aktualisierung der PROJEKTSTATUS.md
wich der Git-Arbeitsstand vom erwarteten
Ausgangszustand ab.

Der Sicherheitsmechanismus verhinderte
eine weitere Dateiaenderung.

Der bereits vorhandene Abschnitt 21 wurde
anschliessend ausschliesslich lesend kontrolliert.

Ergebnis:

- 47 von 47 Kontrollen bestanden
- Abweichungen: 0
- Exit-Code: 0
- Historischer Dateiinhalt vollstaendig erhalten
- Keine doppelte Ergaenzung
- Originaldatenbank unveraendert

### Abschliessende Dokumentationskontrolle

Alle drei Dokumentationsdateien wurden
dokumentuebergreifend kontrolliert.

Ergebnis:

- 205 von 205 Kontrollen bestanden
- Abweichungen: 0
- Exit-Code: 0
- Pruefkennzahlen uebereinstimmend
- Historische Dokumentation vollstaendig erhalten
- Relative Markdown-Verlinkungen gueltig
- Keine Treffer bei geprueften Geheimnismustern
- Datenbankintegritaet: OK
- Fremdschluesselverletzungen: 0
- Keine fachlichen Datensaetze
- Keine temporaeren Testobjekte
- Anwendungscode unveraendert

### Offizielle Freigabeentscheidung

Michael Schlicht hat am 12.12.2026
die Abschlussdokumentation und die gesamte
Phase 6.4.8 unter Beruecksichtigung aller
dokumentierten Einschraenkungen freigegeben.

Google Chrome und Mozilla Firefox bleiben
zurueckgestellt.

DB-09 meldete einen erfolgreichen Teststatus.
Mangels pruefbarer Logdateien konnte jedoch
keine inhaltliche Bewertung der aktiven
Protokollierung vorgenommen werden.

Alle weiteren dokumentierten offenen
Sicherheits- und Datenschutzanforderungen
bleiben bestehen.

Die Freigabe ist eine lokale Entwicklungsfreigabe
und keine Produktionsfreigabe, vollstaendige
Sicherheitszertifizierung oder DSGVO-Zertifizierung.

Naechster Arbeitsschritt:

6.4.9 - Entwicklungsstand auf GitHub sichern

Die Phase 6.4 erreicht erst nach erfolgreicher
GitHub-Sicherung ihren vollstaendigen Abschluss.

---

## 19. Abschluss der Phase 6.4 - Benutzerverwaltung und Anmeldung

### Offizieller Abschlussvermerk

Stand: 13.12.2026

Projekt: Einkaufsliste Online

Projektverantwortlicher: Michael Schlicht

Dieser Abschlussvermerk ersetzt die frueheren
Fortschritts- und Freigabeangaben dieser Phase.

Alle vorherigen Angaben bleiben als historische
Dokumentation des jeweiligen Entwicklungsstands
unveraendert erhalten.

### Offizielle Freigabeentscheidung

Michael Schlicht hat am 13.12.2026 die Phase
6.4.9 - GitHub-Sicherung sowie die gesamte
Phase 6.4 - Benutzerverwaltung und Anmeldung
unter Beruecksichtigung aller dokumentierten
Einschraenkungen offiziell freigegeben.

Die Freigabe umfasst den geprueften und
versionierten Entwicklungsstand.

Die endgueltige technische Abschlussbedingung
ist der erfolgreiche Commit, Push und
Synchronisationsnachweis dieses Abschlussvermerks.

### Phasenfortschritt

| Phase | Freigabestand |
|---|---|
| Phase 6.4.8 | 12 von 12 Arbeitsschritten freigegeben |
| Phase 6.4.8 | 100 % |
| Phase 6.4.9 | Offizielle Freigabe erteilt |
| Phase 6.4 | Offizielle Freigabe erteilt |

Nach erfolgreicher abschliessender GitHub-Sicherung:

| Phase | Abgeschlossener Zielstand |
|---|---|
| Phase 6.4.9 | 8 von 8 Arbeitsschritten |
| Fortschritt Phase 6.4.9 | 100 % |
| Phase 6.4 | 9 von 9 Teilphasen |
| Fortschritt Phase 6.4 | 100 % |

Die genannten Zielwerte gelten nach erfolgreicher
abschliessender Synchronisationskontrolle.

### Ergebnisse der Phase 6.4.9

| Arbeitsschritt | Kontrollen | Bestanden |
|---|---:|---:|
| 1. Kontrolle des freigegebenen Stands | 86 | 86 |
| 2. Git-Differenz- und Formatierungspruefung | 73 | 73 |
| 3. Geheimnismusterpruefung | 52 | 52 |
| 4. Gezieltes Git-Staging | 52 | 52 |
| 5. Git-Commit | 70 | 70 |
| 6. GitHub-Push | 55 | 55 |
| 7. Unabhaengiger Commit-Vergleich | 64 | 64 |
| Gesamt vor finalem Abschlussvermerk | 452 | 452 |

Erfolgsquote: 100 %

Abweichungen: 0

### Gesamte Qualitaetskennzahlen

| Kennzahl | Ergebnis |
|---|---|
| Regulaerer Pruefplan | 92 von 94 |
| Pruefplanerfuellung | 97,9 % |
| Automatisierte Testfaelle | 83 von 83 |
| Praktische Browserpruefungen | 9 von 9 |
| Praktische Einzelkriterien | 88 von 88 |
| Technische Abschlusskontrollen | 14 von 14 |
| Kumulative erfolgreiche Projektpruefungen | 263 |
| Nachtraegliche Dokumentationskontrollen | 47 von 47 |
| Abschliessende Dokumentationskontrollen | 205 von 205 |
| Phasenfreigabekontrollen | 133 von 133 |
| Git-Kontrollen Phase 6.4.9 vor Abschlussvermerk | 452 von 452 |
| Dokumentations-, Freigabe- und Git-Kontrollen | 837 von 837 |
| Zurueckgestellte Browserpruefungen | 2 |
| Verdaechtige Geheimnistreffer der Musterpruefung | 0 |
| Fremdschluesselverletzungen | 0 |
| Fachliche Datensaetze | 0 |
| Verbliebene temporaere Testobjekte | 0 |
| Zusatzkosten | 0,00 EUR |

Die 837 dokumentierten Kontrollen enthalten
Wiederholungspruefungen und werden getrennt
von den 263 kumulativen Projektpruefungen gefuehrt.

Die 14 technischen Abschlusskontrollen und
88 praktischen Einzelkriterien werden ebenfalls
separat ausgewiesen.

Die Kontrollen des finalen Abschlussvermerks
werden im abschliessenden Terminalprotokoll
zusaetzlich ausgewiesen.

### Bestaetigte GitHub-Sicherung

Repository:

https://github.com/MichaelSchlicht15/Einkaufsliste_Online

Branch: main

Bereits erfolgreich gesicherter Entwicklungsstand:

024891d57347bd790f39f3bfcd4f526d77369cc6

Vorgaengercommit:

84b133629ec967aa6a0907633c0fe4bca07d20cc

Commit-Nachricht:

Phase 6.4.8 - Funktions- und Sicherheitstests
abgeschlossen und freigegeben

Commit-Datum:

12.12.2026, 21:42:24 Uhr MEZ

| Sicherungsmerkmal | Ergebnis |
|---|---|
| Git-Commit | Erfolgreich |
| GitHub-Push | Erfolgreich |
| Git Fetch | Erfolgreich |
| Identische Commit-Referenzen | 4 von 4 |
| Lokaler HEAD | Identisch |
| origin/main | Identisch |
| FETCH_HEAD | Identisch |
| Tatsaechlicher GitHub-Branch main | Identisch |
| Vorausliegende Commits | 0 |
| Fehlende Commits | 0 |
| Working Tree | Clean |
| Git-Staging | Leer |
| Versionierte Dateien | 27 |
| Gesicherte Dokumentationsdateien | 3 |
| Dokumentationszeilen | 3001 |
| Neu hinzugefuegte Dokumentationszeilen | 1892 |
| Entfernte bisherige Dokumentationszeilen | 0 |

Die Angaben beziehen sich auf den bereits
verifizierten Commit 024891d.

Dieser Abschlussvermerk wird mit einem
separaten Dokumentationscommit gespeichert.

Dessen eigene Commit-ID und abschliessender
Synchronisationsnachweis werden nach dem
Commit im Terminalprotokoll ausgegeben.

### Datenbank- und Aenderungsschutz

Die Originaldatenbank wurde waehrend der
Funktions- und Sicherheitstests sowie der
GitHub-Sicherung unveraendert erhalten.

Bestaetigter SHA-256-Pruefwert:

9f39cd56e286c2271d0ab1fac17c2ee2dc85eb87d2ad6061a368c5cde65b86e2

| Pruefmerkmal | Ergebnis |
|---|---|
| Datenbankintegritaet | OK |
| Fremdschluesselverletzungen | 0 |
| Datenbanktabellen | 13 |
| Fachliche Tabellen | 12 |
| Fachliche Datensaetze | 0 |
| Alembic-Versionsdatensaetze | 1 |
| Alembic-Revision | f7c4eff41ea3 |
| Originaldatenbank im Git-Repository | Nein |
| Anwendungscode waehrend Abschlussphase | Unveraendert |

Die GitHub-Sicherung umfasst ausschliesslich
den versionierten Entwicklungsstand.

Sie ersetzt keine Datensicherung der ausserhalb
des Repositorys gespeicherten SQLite-Datenbank.

### Offene Anforderungen und Einschraenkungen

Die folgenden Anforderungen bleiben bestehen:

- Google Chrome: zurueckgestellt.
- Mozilla Firefox: zurueckgestellt.
- Physische Smartphones und Tablets.
- Vollstaendige Barrierefreiheitspruefung.
- Reale HTTPS- und TLS-Pruefungen.
- Bewertung der Passwort-Hashparameter.
- Erweiterte Sitzungs- und Cookie-Sicherheit.
- Erweiterte CSRF-Pruefungen.
- Brute-Force-Schutz.
- Content Security Policy.
- Vollstaendiger Penetrationstest.
- Datenschutzpruefung aktiver Logdateien.
- Geheimnispruefung der gesamten Git-Historie.
- Fremdschluesseldurchsetzung bei Schreibzugriffen.
- Wiederherstellung aus Datensicherungen.
- Vollstaendige datenschutzrechtliche Bewertung.
- Produktionssicherheitspruefung.
- Dauerhafte Archivierung der Testskripte.
- Archivierung der urspruenglichen Rohprotokolle.
- Kontrollierte Beendigung kuenftiger Testserver.

DB-09 meldete einen erfolgreichen Teststatus.
Mangels pruefbarer Logdateien war jedoch keine
inhaltliche Bewertung aktiver Logdateien moeglich.

Die Geheimnismusterpruefung untersuchte alle
3001 Dokumentationszeilen anhand von 12 Mustern
sowie die 27 vorgesehenen Dateinamen.

Sie ist keine vollstaendige Geheimnispruefung
saemtlicher Programmdateien und der Git-Historie.

Der Git Fetch bestaetigte den Remote-Stand.
Ein vollstaendiger Wiederherstellungstest
mittels frischem Git-Klon wurde nicht durchgefuehrt.

### Offizielle Abschlussbewertung

Die Phase 6.4 wurde vom Projektverantwortlichen
unter Beruecksichtigung aller dokumentierten
Einschraenkungen zur Entwicklung freigegeben.

Die Freigabe stellt keine Produktionsfreigabe,
vollstaendige Sicherheitszertifizierung oder
DSGVO-Zertifizierung dar.

Nach erfolgreichem finalem Commit, Push und
Synchronisationsnachweis gilt die Phase 6.4.9
technisch als abgeschlossen.

Damit ist auch die gesamte Phase 6.4 -
Benutzerverwaltung und Anmeldung abgeschlossen.

Die weitere Projektentwicklung beginnt auf
Grundlage des abschliessend gesicherten Stands.

Zusatzkosten dieser Entwicklungsphase:

0,00 EUR

Ende des offiziellen Abschlussvermerks.

## 20. Phase 6.5.4 – Einkaufslisten erstellen und anzeigen

> Abschlussfassung, Stand 15.12.2026; offizielle Abschlussfreigabe der Phase nach lokaler Dokumentationsprüfung ausstehend.

### 20.1 Funktionsumfang

Nach Anmeldung im Benutzerbereich kann ein Haushalt eingerichtet werden. Berechtigte Haushaltsmitglieder können die gemeinsamen Einkaufslisten anzeigen und neue Listen anlegen. Die Übersicht bietet die Filter Alle, Offen, Abgeschlossen und Archiviert. Die Detailansicht zeigt die gespeicherten Listeninformationen, einschließlich einer optionalen mehrzeiligen Notiz. Die nachträgliche Bearbeitung, Löschung, Statusänderung und Artikelverwaltung sind noch nicht Bestandteil dieses Abschnitts.

### 20.2 Bedienung

1. Anmelden und Benutzerbereich öffnen.
2. Haushalte beziehungsweise Einkaufslisten auswählen. Beim ersten Zugriff ohne Haushalt einen Haushaltsnamen eingeben und speichern.
3. In der Haushaltsübersicht den berechtigten Haushalt auswählen.
4. Neue Einkaufsliste öffnen. Listenname (Pflichtfeld, höchstens 150 Zeichen), optionales Einkaufsdatum und optionale Notiz (höchstens 2.000 Zeichen) eingeben.
5. Speichern. Nach erfolgreicher Anlage wird die Detailansicht geöffnet; der Anfangsstatus ist Offen.
6. Zur Listenübersicht zurückkehren oder einen Statusfilter wählen. Bei Abbrechen ohne Speicherung wird keine Liste erzeugt.
7. Zum Beenden über Abmelden die Sitzung verlassen.

Die Oberfläche verwendet ein responsives Kartenlayout: bis 759 CSS-Pixel einspaltig, 760 bis 1.099 zweispaltig und ab 1.100 dreispaltig. Navigation, Statusfilter, Formulare und Detailansicht sind per Tastatur bedienbar; die gemeldeten praktischen Prüfungen umfassen Browserzoom bis 200 %.

### 20.3 Technische Struktur

| Pfad | Funktion |
|---|---|
| `services/haushalt_service.py` | Haushalts- und Zugriffslogik |
| `services/einkaufslisten_service.py` | Listenlogik, Validierung und Speicherung |
| `routes/haushalte.py` | Haushaltsübersicht und Einrichtung |
| `routes/einkaufslisten.py` | Listenübersicht, Filter, Formular und Detailansicht |
| `templates/base.html` | Navigation, gemeinsames Layout und Meldungen |
| `templates/haushalte.html` | Haushaltsübersicht |
| `templates/einkaufslisten.html` | Listenkarten und Statusfilter |
| `templates/einkaufsliste_formular.html` | Anlageformular |
| `templates/einkaufsliste_detail.html` | Detailansicht |
| `templates/benutzerbereich.html` | Funktionsnavigation |
| `static/css/style.css` | Responsive Darstellung und Fokusgestaltung |

### 20.4 Sicherheit und Tests

Die fachlichen Routen sind durch Anmeldung und Haushaltsberechtigungen geschützt. Eingaben werden serverseitig validiert. CSRF-Schutz und Sitzungsverwaltung werden weiterhin verwendet. Das Inaktivitätslimit beträgt 30 Minuten, die maximale Sitzungsdauer 12 Stunden. Lokales HTTP ist ausschließlich für die isolierte Entwicklungsumgebung bestimmt; produktiver HTTPS-Betrieb mit Secure-Cookies ist gesondert zu prüfen.

Schritt 7: 61/61 Testfälle der fünf Einzelpakete, 3.074 technische Kontrollen einschließlich übergeordneter Gesamttestkontrollen; 77/77 Testfälle und 3.024 Einzelkontrollen in der separaten Wiederholung. Schritt 8: 103/103 praktisch bestandene Prüfungen laut Benutzerprotokollen, 207 technische Starterkontrollen. Schritt 9A: 151 Kontrollen bestanden. Die Originaldatenbank blieb laut vorliegenden Protokollen unverändert.

Die ursprüngliche Differenz von fünf statt sechs Testlisten wurde durch eine gezielte Browserwiederholung und den automatisierten HTTP-Ergänzungstest 8W2 geklärt. 8W2: 298 Kontrollen bestanden, sechs Listen (A: 1, B: 5), korrekte Anlage durch A und C, vier unveränderte Referenzlisten. Der frühere Abbruch einer zusätzlichen Detailkontrolle in 8W bleibt im Testabschlussbericht dokumentiert. Keine Produktivfreigabe. Physische Mobilgeräte, weitere Browser, vollständige Barrierefreiheit und produktive Sicherheitsprüfungen sind nicht abschließend nachgewiesen.

### 20.5 Nächster Entwicklungsabschnitt

Nach Dokumentationsfreigabe folgt Phase 6.5.5 – Einkaufslisten bearbeiten und löschen. Die GitHub-Sicherung der Phase 6.5 ist für 6.5.13 vorgesehen.


## 21. Einkaufslisten bearbeiten und löschen (Phase 6.5.5)

Nach der Anmeldung im eigenen Haushalt die Einkaufslistenübersicht und die gewünschte Liste öffnen. Die Detailansicht zeigt die für die Rolle und den aktuellen Status erlaubten Aktionen.

| Aktion | Bedienung |
|---|---|
| Bearbeiten | Bei offener Liste Name, Datum oder Notiz ändern und speichern. |
| Abschließen | Offene Liste ohne unerledigte Positionen abschließen. |
| Archivieren | Abgeschlossene Liste archivieren; historische Daten bleiben erhalten. |
| Löschen | Als Administrator eine offene, leere Liste ohne Abschlusszeitpunkt öffnen, Löschen wählen und ausdrücklich bestätigen. |

Mitglieder können offene Listen gemeinsam bearbeiten, abschließen und abgeschlossene Listen archivieren, aber nicht endgültig löschen. Listen mit Positionen sind vor endgültiger Löschung geschützt. Abgeschlossene und archivierte Listen können derzeit weder wiedereröffnet noch bearbeitet oder gelöscht werden. Bei einem Konflikt durch zwischenzeitliche Änderung die Liste erneut öffnen und den aktuellen Stand prüfen.

Neue Verwaltungsrouten unter `/einkaufslisten/<id>/verwalten/<aktion>` verwenden den bestehenden Login- und CSRF-Schutz; jede Änderung wird per POST und mit erneuter serverseitiger Haushalts-, Status- und Versionsprüfung ausgeführt. Die bisherigen Wege zur Anlage, Übersicht und Filterung bleiben erhalten. Es ist keine Datenbankmigration und keine zusätzliche Installation erforderlich.

Die technische Umsetzung und die drei praktischen Bedienungsaufgaben wurden am 15.12.2026 erfolgreich geprüft (392 + 205 technische Kontrollen). Phase 6.5.4 ist offiziell freigegeben; Abschlussfreigabe 6.5.5 steht aus. Details siehe [Testabschlussbericht 6.5.5](TESTABSCHLUSSBERICHT_6.5.5.md). Noch keine Produktivfreigabe. Die GitHub-Sicherung erfolgt in Phase 6.5.13.


## 22. Artikel und Kategorien (Phase 6.5.6)

Nach Anmeldung im eigenen Haushalt die Artikel- und Kategorienverwaltung öffnen. Neue Kategorien können mit Name, optionalem Symbol und Beschreibung sowie Sortierung angelegt werden. Artikel erhalten Name, optionale Kategorie, Marke, Barcode, Standardeinheit und Beschreibung. Suche und Kategorien-/Aktivitätsfilter helfen beim Auffinden vorhandener Artikel. Doppelte Stammdaten werden abgewiesen.

Aktive Haushaltsmitglieder dürfen erstellen und bearbeiten. Nur Administratoren dürfen deaktivieren oder reaktivieren. Vor Deaktivierung einer Kategorie deren aktive Artikel umsortieren oder deaktivieren. Vor Reaktivierung eines Artikels gegebenenfalls seine Kategorie reaktivieren. Deaktivierte Stammdaten bleiben gespeichert und in historischen Listen sichtbar. Die angezeigte Bezeichnung wird aus dem aktuellen Artikelstamm gelesen.

In einer offenen Einkaufsliste „Artikel hinzufügen“ wählen, einen verfügbaren Artikel auswählen und speichern. Die Position startet mit Menge 1, gekaufter Menge 0, Standardeinheit und Status offen. Keine doppelte Artikelposition; inaktive Artikel sind nicht auswählbar. Mengenbearbeitung folgt in 6.5.7. Bei veraltetem Formular Seite neu laden.

Phase 6.5.5 ist offiziell freigegeben. Phase 6.5.6: 549 Entwicklungs- und 311 Simulationskontrollen erfolgreich, 3/3 Bedienungsaufgaben automatisiert. Keine manuelle/visuelle Browserprüfung durchgeführt; diese bleibt offen. Details siehe [Testabschlussbericht 6.5.6](TESTABSCHLUSSBERICHT_6.5.6.md). Keine Migration, keine Zusatzkosten, noch keine Produktivfreigabe. Offizielle Abschlussfreigabe 6.5.6 ausstehend. GitHub-Sicherung in 6.5.13.


## 23. Mengen und Einheiten (Phase 6.5.7)

In einer offenen Einkaufsliste einen Artikel auswählen und die geplante Menge sowie optional eine individuelle Einheit angeben. Ohne individuelle Einheit wird die Standardeinheit übernommen. Positive Mengen von 0,001 bis 999.999.999,999 mit bis zu drei Nachkommastellen sind zulässig; Komma und Punkt werden akzeptiert. Individuelle Einheiten dürfen maximal 30 Zeichen enthalten. Die Plus-/Minus-Bedienhilfe ergänzt die direkte Mengeneingabe. Es erfolgt keine automatische Einheitenumrechnung.

Über die Positionsbearbeitung können aktive Haushaltsmitglieder Menge und Einheit einer ungeschützten offenen Position ändern. Die Artikelstammdaten bleiben dabei unverändert. Eine ungeschützte offene Position kann nach ausdrücklicher Bestätigung entfernt werden. Abgeschlossene/archivierte Listen, nicht offene Positionen und Positionen mit Kaufdaten oder Kaufzuordnungen sind geschützt. Bei veraltetem Formular Seite neu laden.

Phase 6.5.6 ist offiziell freigegeben. Phase 6.5.7: 650 Entwicklungs- und 316 Simulationskontrollen erfolgreich, 3/3 Bedienungsaufgaben automatisiert. Keine manuelle/visuelle Browserprüfung; diese bleibt für 6.5.10 offen. Die falsche Phasennummer in der Simulationsüberschrift ist ein dokumentierter Anzeigefehler. Details im [Testabschlussbericht 6.5.7](TESTABSCHLUSSBERICHT_6.5.7.md). Keine Migration, keine Zusatzkosten, noch keine Produktivfreigabe. Offizielle Abschlussfreigabe 6.5.7 ausstehend. GitHub-Sicherung in 6.5.13.


## 24. Einkaufsstatus und Geschäftsauswahl (Phase 6.5.8)

In der Detailansicht einer offenen Einkaufsliste „Einkaufsstatus / Geschäft“ auswählen. Die gekaufte Gesamtmenge eingeben (keine zusätzliche Menge): 0 = offen, weniger als geplant = teilweise, mindestens geplant = erledigt. Mehrkauf wird gespeichert; Restmenge ist mindestens 0. „Abhaken“ setzt die gekaufte Menge auf die geplante Menge. Stornieren ist nur ohne gekaufte Menge möglich; Speichern mit 0 öffnet eine manuell stornierte Position wieder. Verknüpfte Kaufdaten und geschlossene Listen werden nicht geändert.

Geplantes Geschäft aus dem Haushalt auswählen oder die Zuordnung entfernen. Administratoren können ein Geschäft per Name anlegen; dafür „Nicht festgelegt“ auswählen und den neuen Namen eingeben. Keine Adress-/Standortverwaltung vor Phase 6.6, keine Erfassung des tatsächlichen Einkaufsorts durch diese Auswahl.

Der Fortschritt zählt erledigte und stornierte Positionen als bearbeitet, zeigt beide Zahlen getrennt und verwendet alle Positionen unabhängig vom Filter. Abschluss bleibt gesperrt, solange offene oder teilweise erledigte Positionen vorliegen. Bei veralteten Formularen neu laden. Mengen und Einheiten der Artikelstammdaten bleiben unverändert.

Phase 6.5.7 offiziell freigegeben. Die isolierte Anwendungsausführung bestätigte 319 Regressionskontrollen und 150 Kontrollen der automatisierten Bedienungssimulation (3/3 Abläufe). Gezählt werden technische Einzelkontrollen, nicht unabhängige Testfälle. Die Wiederholungsprüfungen der Vorphasen bleiben getrennt von neuen Funktionsprüfungen. Die Gesamtzahl einschließlich Vor-, Übernahme- und Dokumentationsprüfungen steht im JSON-Prüfbericht. Die visuelle Browserprüfung und JavaScript-Bedienprüfung bleiben für Phase 6.5.10 offen. Keine Produktivfreigabe. Kein Git-Commit/Push; Sicherung in Phase 6.5.13. Zusatzkosten 0,00 EUR. Offizielle Abschlussfreigabe der Phase 6.5.8 ausstehend. Details im [Testabschlussbericht 6.5.8](TESTABSCHLUSSBERICHT_6.5.8.md).


## 25. Mitgliederverwaltung (Phase 6.5.9)

Im Haushalt Mitgliederverwaltung öffnen. Aktive Mitglieder sehen Namen und Rollen, nur Administratoren sehen E-Mail-Adressen und inaktive Mitgliedschaften. Hinzufügen per registrierter aktiver E-Mail-Adresse nach Einverständnis, ohne automatischen Versand oder Einladungstoken; neue Mitgliedschaft immer als Mitglied. Keine Selbständerung. Reaktivierung ausschließlich als Mitglied, keine automatische Wiederherstellung von Adminrechten. Änderungen atomar mit BEGIN IMMEDIATE, erneuter Adminprüfung und Schutz des letzten aktiven Administrators. Zustandsvergleich schützt vor abweichenden Formularzuständen, nicht vor zwischenzeitlicher Änderung mit Rückkehr zum gleichen Zustand. Keine Löschung historischer Mitgliedschaften oder Kaufdaten. Keine Migration. Visuelle Prüfung in 6.5.10; GitHub-Sicherung in 6.5.13.

Phase 6.5.8 offiziell freigegeben. Anforderungen und Design 6.5.9 freigegeben. 469 Regressionskontrollen und 94 neue technische Simulationskontrollen bestanden (3/3 Abläufe: Hinzufügen, Rollenänderung, Entzug/Reaktivierung). Keine manuellen oder visuellen Browserprüfungen. Keine Produktivfreigabe. Kein Git-Commit/Push. 0,00 EUR. Offizielle Abschlussfreigabe 6.5.9 ausstehend.


## 26. UI-Optimierung (Phase 6.5.10)

CSS-Ergänzung für responsive Formulare, Touch-Flächen, Fokus, Platzhalter, Fortschritt, reduzierte Bewegung und Systemkontrast. Alle HTML- und JavaScript-Dateien unverändert. Keine Änderung der Geschäftslogik oder Datenbank. Keine vollständige Barrierefreiheits- oder Performance-Zertifizierung.

Phase 6.5.9 offiziell freigegeben. Anforderungen 6.5.10 freigegeben. 563 HTTP-Regressionskontrollen bestanden. Drei bisherige Bedienungsabläufe erneut simuliert. Visuelle Browserprüfung und offizielle Abschlussfreigabe ausstehend. Keine Produktivfreigabe. Kein Git-Commit/Push. 0,00 EUR.


### Phase 6.5.10 – Visueller Abschluss (15.12.2026)

959 automatisierte Kontrollen bestanden. Neun visuelle Pruefbereiche anhand von Screenshots und Nutzerbestaetigung abgeschlossen: Startseite Desktop/mobil, Anmeldung, Registrierung, Benutzerbereich, Haushalt/Mitglieder, Listen/Artikel, Tablet und Tastatur. Ein Artikel abgehakt (20 Prozent), Milchmenge von 2 auf 4 Liter gespeichert, Fokus sichtbar. Zwei veraltete Hinweisbereiche korrigiert (Startseite und Haushalt). Testserver beendet, Port 5001 nicht erreichbar, keine UI-Testordner im temporaeren Verzeichnis, Originaldatenbank SHA-256 unveraendert, Integritaet und Fremdschluessel OK, Fachtabellen leer. Keine vollstaendige Barrierefreiheits- oder Produktivfreigabe. Offizielle Abschlussfreigabe ausstehend. Zusatzkosten 0,00 EUR.


## 27. Funktions- und Sicherheitstests (Phase 6.5.11)

Isolierte Flask-HTTP-Prüfungen mit echten Anmeldungen und CSRF, Rollen und Haushaltsgrenzen, Mengen und Einkaufsstatus, veralteten Formularversionen, Kaufreferenzen, Integrität und Fremdschlüsseln. Zusätzliche Prüfung von Sitzungsablauf, Logout und Cache. Keine neue visuelle Prüfung, kein vollständiger Penetrationstest, keine echte parallele Lastprüfung, keine HTTPS- oder Barrierefreiheitszertifizierung.

Phase 6.5.10 offiziell freigegeben. Anforderungen 6.5.11 freigegeben. 469 Regressionskontrollen, 94 Kontrollen der Mitgliedersimulation und 31 zusätzliche Sitzungskontrollen bestanden. Drei zusammenhängende Bedienungsabläufe erneut ausgeführt. Keine Programmänderung, keine Produktivfreigabe. Kein Git-Commit/Push. 0,00 EUR. Offizielle Abschlussfreigabe ausstehend.


## Phase 6.5 – Abschlussbewertung (15.12.2026)

Phase 6.5.11 offiziell freigegeben. Phase 6.5.12 und 6.5.13 zur Durchführung einschließlich GitHub-Push freigegeben.

Die Einkaufslistenverwaltung umfasst Haushalte und Rollen, Listen, Artikel und Kategorien, Mengen und Einheiten, Einkaufsstatus und geplante Geschäfte. Die vollständige Geschäfts- und Standortverwaltung folgt in 6.6.

Letzter Testlauf 6.5.11: 994 Kontrollen (469 Regression, 94 Bedienungssimulation, 31 Sitzungskontrollen, 400 Vorbereitung/Übernahme/Dokumentation), 3/3 simulierte Aufgaben. Phase 6.5.10: 959 automatisierte Kontrollen, 9/9 visuelle Prüfbereiche, zwei Hinweisbereiche korrigiert, Testumgebung bereinigt. Wiederholte Kontrollen sind keine unabhängigen Testfälle. Beim Abschluss wurden zehn Markdown-Zeilen in fünf früheren Testberichten von doppelten Leerzeichen auf explizite Markdown-Zeilenumbrüche umgestellt; keine Programmänderung.

Originaldatenbank: 13 Tabellen, keine Fachdaten, Revision f7c4eff41ea3, Integrität und Fremdschlüssel geprüft. Die Datenbank ist nicht Bestandteil der Git-Sicherung.

Einschränkungen: keine Produktivfreigabe, kein vollständiger Penetrationstest, keine parallele Lastprüfung, keine vollständige Barrierefreiheits- oder Datenschutzprüfung, keine physische Mobilgeräteprüfung oder produktive HTTPS-Prüfung. Geheimnisprüfung nur anhand ausgewählter Muster im aktuellen Dateibestand, keine vollständige Historienprüfung.

GitHub-Sicherung vorgesehen; tatsächlicher Commit und Remote-Abgleich werden im externen Abschlussprotokoll nachgewiesen. Offizielle Gesamtabschlussfreigabe durch den Nutzer nach Ergebnisprüfung ausstehend. Zusatzkosten: 0,00 EUR.


## Phase 6.6 - Geschäfte, Einkaufsorte und Teilkäufe

Die Geschäftsverwaltung unterscheidet den geplanten Einkaufsort von den tatsächlichen Einkaufsorten. Teilmengen lassen sich auf mehrere Filialen verteilen.

6.6.10 und 6.6.11 freigegeben, zuletzt am 19.12.2026. Die Abschlussprüfung 6.6.12 verifiziert 36 Dateien und wiederholt 134 HTTP-Prüfungen mit simulierter Anmeldung und SQLite im Speicher. Die Browserprüfung nutzt statische Vorschauen. Echte Standortabfragen und produktive Käufe sind damit nicht geprüft. Keine Produktionsfreigabe.


## Phase 6.7 - Kassenbons, OCR, Listenabgleich und Archiv

Die Anwendung liest JPG, PNG und PDF lokal ein. Für Bilder und Scans wird Tesseract mit dem Sprachmodell Deutsch benötigt. Unter Windows sucht die App das Modell unter `%LOCALAPPDATA%\Einkaufsliste_Online\tessdata\deu.traineddata`. Der Upload ist auf 10 MiB, fünf PDF-Seiten und 20 Megapixel je Bild begrenzt.

1. Im Haushalt **Kassenbons** öffnen und eine Datei oder ein Foto auswählen.
2. Den erkannten Text und die Beträge mit dem Original vergleichen. **Bon abgleichen** öffnen, Liste und Filiale wählen.
3. Artikel, Mengen, Einheiten und Preise prüfen. Zusatzkäufe kennzeichnen und die Vorschau berechnen. Änderungen erfordern eine neue Vorschau.
4. Übermengen ausdrücklich bestätigen. Erst **Bon verbindlich buchen** aktualisiert die Liste. Eine Stornierung bestätigter Buchungen ist bisher nicht vorgesehen.

### Aufbewahrung nach Variante B

Alle Mitglieder des Haushalts können die Bons im Archiv einsehen. Die Frist beträgt zwölf Kalendermonate ab Upload. Beim ersten regulären Zugriff und danach bei Nutzung etwa stündlich prüft die App den Ablauf. Ohne laufende Anwendung erfolgt die Bereinigung beim nächsten Zugriff. Nach Fehlern versucht die App es bei Nutzung nach fünf Minuten erneut.

Die Bereinigung entfernt die Originaldatei, den OCR-Text, den Bon, seine Positionen, Kaufzuordnungen und zugehörige OCR-Aliasnamen. Sie zieht die gebuchten Mengen von den Listen- und Filialmengen ab. Dadurch können auch ältere Positionen wieder offen sein. Manuelle Mengen, unabhängige Listen und Artikel bleiben bestehen. Externe Sicherungen und separat gespeicherte Downloads sind ausgenommen.


## Phase 6.8 - Preisdaten, Dashboard, Budget und Exporte

Das Dashboard wertet bestätigte EUR-Bons des eigenen Haushalts aus. Zeitraum, Filiale, Kategorie, Artikel, Rabatte und Zusatzkäufe lassen sich eingrenzen. Bei Artikelfiltern entfallen separate Rabatt- und Pfandzeilen.

Haushaltsadministratoren verwalten das monatliche Budget. Die Ampel zeigt unter 70 % Grün, ab 70 % Gelb, ab 90 % Orange und ab 100 % Rot. Dashboardfilter ändern die Budgetberechnung nicht. Bons ohne Einkaufsdatum bleiben dabei außen vor.

Excel mit neun Tabellenblättern benötigt openpyxl. Die Positions-CSV verwendet UTF-8 mit BOM, Semikolon und Dezimalkomma. Heruntergeladene Kopien müssen selbst geschützt und gelöscht werden.

Die Bonbereinigung nach zwölf Kalendermonaten begrenzt die Preishistorie. Sie läuft bei Zugriff oder per Bereinigungsbefehl. Die Budgetdaten bleiben separat in instance/monatsbudget.sqlite3 gespeichert.

## Phase 6.9 – Abschluss der Testphase

Stand: 19.12.2026. Abschnitte 6.9.1 bis 6.9.11 durch den Projektverantwortlichen unter den dokumentierten Einschränkungen freigegeben. Gesamtfreigabe nach verifizierter GitHub-Sicherung separat.

- 6.9.1–3: 162 HTTP-Prüfungen; Lasttest mit 1.000 Musterbons und 10.250 Zeilen, 12 Monate, Kontrollsumme 65.905,36 EUR.
- 6.9.4–6: isolierte Sicherung und Wiederherstellung, Integritäts- und Pfadschutzprüfungen; keine produktive Sicherung oder App-Integration.
- 6.9.7–9: Anmeldung, Berechtigungen, Musterbon, Dashboard und Excel-Export geprüft.
- 6.9.10–11: Edge/Playwright, sechs Bildschirmbreiten, 72 Browserkontrollen, simulierter Foto-Upload und drei OCR-Musterbilder; Laufzeit 26,48 Sekunden laut Terminalprotokoll.
- Offen: physisches Smartphone, echte Kamera, reale Bons, manuelle Screenshot-Sichtprüfung, produktive Sicherheit. Keine Produktionsfreigabe.
- 6.9.12–13: Dokumentation, Quellcodearchiv, Git-Abschlussprüfung und GitHub-Sicherung.

Prüfnachweise (lokale Dateien im Downloads-Ordner):

- `Pruefung_691_693_20261219_135712_365068.txt` – SHA-256: `a46aef9d6ba4bfe0ae43b005abfe0e836e606a463433440d46fc91f954e59f65`
- `Pruefung_694_696_20261219_141955_579734.txt` – SHA-256: `7f95dce8471c479ce3c54ad2130138a8d47f90dc278eacccbceb34f34f0fbf6f`
- `Pruefung_697_699_20261219_142416_476246.txt` – SHA-256: `3ffdfc53c114009fe77adae69d105bb69089d4e9308941ab77e997609fb9eba9`
- `Pruefung_6910_6911_20261219_143836_174681.txt` – SHA-256: `e91f931b8dd172512413c95519c4e04e3e221004586ffb0f18d9f49c71da875d`

## Phase 6.10 – Online-Bereitstellung (6.10.1 bis 6.10.3)

Michael Schlicht hat Phase 6.9 unter den dokumentierten Einschränkungen insgesamt freigegeben.
Abschlusscommit `f6f32e440e42fad5a91f8d26d431f17968a486cf`. Keine Produktionsfreigabe.

- 6.10.1 – Bestand und Betriebsanforderungen geprüft. SQLite bleibt für den ersten Test erforderlich.
- 6.10.2 – Isolierter Start über Waitress mit temporärem Datenordner und Migration auf leerer SQLite-Datenbank.
- 6.10.3 – HTTP-Prüfung über 127.0.0.1 mit Startseite, Anmeldeformular, Cookie-Attributen, Cache-Schutz, Zugriffsumleitung, CSRF und Logout-Methode.

Das Testprofil setzt Secure nur für diesen Lauf. TLS, eine angemeldete Sitzung über HTTPS und Fernzugriff sind offen.
Für den Betrieb müssen Hauptdatenbank, Monatsbudget und Bondateien dauerhaft gespeichert und gemeinsam wiederherstellbar sein.
Nächster Vorschlag: privaten Zugang und Registrierung festlegen, HTTPS und Wiederanlauf testen.
Weiter offen sind reale Bons, Kamera am Samsung S23 Plus, manuelle Sichtprüfung und produktive Sicherheit.
Lokaler Bericht `Pruefung_6101_6103_20261220_121622_534043.txt`. Freigabe 6.10.1 bis 6.10.3 ausstehend.

## Phase 6.10 – Gesamtpaket 6.10.4 bis 6.10.6

6.10.1 bis 6.10.3 von Michael Schlicht unter den dokumentierten Einschränkungen freigegeben.
6.10.4: Betriebskonzept und Kostenvergleich in BETRIEBSKONZEPT_610.md. Keine Buchung.
6.10.5: Persistenz der Hauptdatenbank, Budgetdatenbank und Muster-Bondatei nach getrenntem Prozessstart im temporären Speicher geprüft.
6.10.6: Separates privates HTTPS-Profil serve_private.py mit Hostprüfung, Registrierungsblockade, CSRF, Login, Logout und Haushaltszugriff geprüft.
Echter lokaler TLS-Test: bestanden (temporärer Testproxy).
TLS des Zielhosts, privater Fernzugriff, Kontenverwaltung, Rate-Limits, Host-Firewall, Dauerbetrieb, Sicherung und Wiederanlauf bleiben offen.
Keine Produktionsfreigabe. Prüfbericht Pruefung_6104_6106_20261220_122920_794716.txt. Freigabe 6.10.4 bis 6.10.6 ausstehend.

## Phase 6.10 – Gesamtpaket 6.10.7 bis 6.10.9

6.10.4 bis 6.10.6 von Michael Schlicht unter den dokumentierten Einschränkungen freigegeben.
6.10.7: betrieb_610.py und systemd-Vorlagen für Dauerbetrieb und Neustart vorbereitet; isolierter Prozessabbruch und Wiederanlauf simuliert.
6.10.8: Konsistente, geprüfte SQLite- und Bon-Sicherung, separate Wiederherstellung und Negativprüfungen. Timer- und Wartungsvorlagen vorbereitet. Archiv nicht selbst verschlüsselt, Produktions- und externe Sicherung offen.
6.10.9: Privater Mobilzugang vorbereitet, lokale TLS-Verbindung, Cookie/CSRF-Login, Bonabruf und Logout mit Smartphone-User-Agent geprüft.
Offen: Auswahl und Einrichtung des Zielhosts, echte systemd-Dienst-/Timer-Tests, verschlüsselte externe Sicherung, privates Netzwerk, physisches Smartphone, Mobilfunk, Kamera und reale Bons. Keine Produktionsfreigabe.
Prüfbericht Pruefung_6107_6109_20261220_123851_909181.txt. Freigabe 6.10.7 bis 6.10.9 ausstehend.

## Phase 6.10 – Gesamtpaket 6.10.10 und 6.10.11

6.10.7 bis 6.10.9 von Michael Schlicht unter den dokumentierten Einschränkungen freigegeben.
6.10.10: Lokaler Edge-Browsertest über isolierten TLS-Testproxy mit 360, 412 und 1366 Pixel Breite, Musterfoto mit echter OCR, PDF-Musterbon, Anmeldung und Abmeldung. 4 Screenshots aus Testdaten. Browser toleriert nur das temporäre Testzertifikat; separate HTTPS-Clients prüfen das Zertifikat.
6.10.11: Zugriffsschutz, CSRF, Cookie- und HTTP-Header, Upload-Validierung, Fremdhaushaltszugriff und Originalbonabruf über HTTPS geprüft. 120 bestätigte Musterbons, 240 Positionen, Kontrollsumme 453,60 EUR. Sechs gleichzeitige Clients, 144 GET-Anfragen ohne HTTP-Fehler, sechs Schreibvorgänge, P95 2.108 s, Maximum 2.170 s, gesamte Lasttestlaufzeit inklusive Logins/Schreiben 60.585 s. Lokaler kleiner Testbestand; keine Aussage über Produktionskapazität.
Offen: tatsächlicher Zielhost, realer VPN-/Mobilfunk-/Smartphone-/Kamera-Test, reale Bons und manuelle Sichtprüfung der Screenshots, produktive TLS-/Proxy-/Firewall-/ACL- und Rate-Limit-Prüfung, tatsächliche Dienst-/Timer- und externe verschlüsselte Backup-Tests. Keine Produktionsfreigabe.
Prüfbericht Pruefung_61010_61011_20261220_124649_915163.txt. Freigabe 6.10.10 und 6.10.11 ausstehend.

## Phase 6.10 – Abschluss der vorbereitenden Online-Bereitstellung

Stand 20.12.2026. Michael Schlicht hat die Abschnitte 6.10.1 bis 6.10.11 unter den dokumentierten Einschränkungen freigegeben. Abschluss der Entwicklungsvorbereitung, keine produktive Online-Bereitstellung oder Produktionsfreigabe. Die Gesamtfreigabe dieser Phase folgt nach verifiziertem GitHub-Push gesondert.

- 6.10.1–3: 14 Kontrollpunkte. Isolierter Waitress-Start, SQLite-Migration und Zugriffsschutz.
- 6.10.4–6: 31 Kontrollpunkte. Betriebskonzept, Persistenz über Prozesse und privates HTTPS-Profil mit echtem lokalem TLS-Test.
- 6.10.7–9: 27 Kontrollpunkte. Simulierter Wiederanlauf, gemeinsame Datensicherung und separate Wiederherstellung, Dienst- und Timer-Vorlagen, HTTPS-Mobilzugang getestet.
- 6.10.10–11: 73 Kontrollpunkte. Edge-Ansichten bei 360, 412, 1366 Pixel Breite, synthetischer JPEG- und PDF-Bon, echte OCR, Sicherheitsprüfungen, 6 parallele Sitzungen mit 144 erfolgreichen HTTPS-GETs und 6 Schreibvorgängen. 120 bestätigte Musterbons, 240 Positionen, 453,60 EUR Kontrollsumme. P95 2,108 s, Maximum 2,170 s. Vier Screenshots, manuelle Sichtprüfung ausstehend.
- Insgesamt 145 protokollierte Kontrollpunkte in vier Paketen. Zusatzkosten bis zum lokalen Testabschluss 0,00 EUR.
- 6.10.12–13: Abschlussprüfung, Dokumentation, lokales Quellcodearchiv, Git-Commit und GitHub-Sicherung. Der tatsächliche Push wird im lokalen Abschlussprüfbericht bestätigt.

### Offene Arbeiten vor der produktiven Nutzung

- Zielhost auswählen und bereitstellen, Betriebssystem-/Paketkompatibilität, Tesseract und dauerhaften Speicher prüfen.
- Privaten Zugang auf dem Zielhost konfigurieren; reale TLS-Kette, Proxy-Header, Firewall, Gerätezutritt, Kontoanlage, Rate-Limits und Sicherheit testen.
- systemd-Dienst, Boot-Neustart und Backup-Timer auf dem tatsächlichen Host prüfen.
- Verschlüsselte externe Sicherung, Wiederherstellung und Aufbewahrung im Betrieb prüfen; ZIP allein ist keine Verschlüsselung.
- Samsung S23 Plus über Mobilfunk/VPN mit echter Kamera und realen Kassenbons testen; manuelle Bildschirmprüfung.
- Erst nach diesen Nachweisen eine gesonderte Produktionsfreigabe erteilen. Keine Hostingbuchung und keine Internetfreigabe erfolgt.

### Prüfnachweise

Lokale Berichte im Downloads-Ordner (SHA-256):

- `Pruefung_6101_6103_20261220_121622_534043.txt` – `35c320de056db10e7b234e68f4f4e7a0e2c519fc74e568167cbc181a0df343c8`
- `Pruefung_6104_6106_20261220_122920_794716.txt` – `06e6a76afeff911d8c244ec41d2d70bfcbd6d25e25514264500b9c7b6c33a0d6`
- `Pruefung_6107_6109_20261220_123851_909181.txt` – `40d5e6d99e1826fa25a71e73863e159382511d60db061f699fcfc95fe1199dc2`
- `Pruefung_61010_61011_20261220_124649_915163.txt` – `027a18733b503ed0025024472ae8aea9473421e3e3282c7c76b81f9468702bda`

Abschlussprüfbericht `Pruefung_61012_61013_20261220_125607_577814.txt`.

## Phase 6.11 – Projektabschluss (6.11.1 bis 6.11.3)

Michael Schlicht hat Phase 6.10 unter dokumentierten Einschränkungen insgesamt freigegeben. Verifizierter GitHub-Abschlusscommit `efb9f0565ca2e74251d931fe4220a14d2957f97c`. Die vorbereitende Online-Bereitstellung ist abgeschlossen, der produktive Fernzugriff und die Produktionsfreigabe sind offen.

- 6.11.1 – Zielerreichung und geprüfter Entwicklungsstand in PROJEKTABSCHLUSS_611.md zusammengefasst.
- 6.11.2 – BENUTZERHANDBUCH.md erstellt und wesentliche lokale Bedienwege in isolierter Umgebung erneut ausgeführt.
- 6.11.3 – BETRIEBSUEBERGABE.md mit Architektur, Datenablage, Datensicherung, Übergabe und offenen Produktionsabnahmen erstellt.
- 6.11.4 – abschließende Projekt- und Freigabeprüfung vorgesehen.
- 6.11.5 – Abschlussdokumentation, GitHub-Sicherung und Gesamtfreigabe vorgesehen.

Prüfbericht `Pruefung_6111_6113_20261220_131241_739720.txt`. Freigabe 6.11.1 bis 6.11.3 ausstehend. Kein Commit oder Push. Keine Produktionsfreigabe.

## Phase 6.11 – Abschluss der Entwicklung und Übergabe

Stand 20.12.2026. Michael Schlicht hat die Teilphasen 6.10 und 6.11.1 bis 6.11.3 unter den dokumentierten Einschränkungen freigegeben.

- 6.11.1–3: 36/36 protokollierte Kontrollpunkte bestanden. Zielerreichung, Benutzerhandbuch, technische Betriebsübergabe und Produktionsgrenzen dokumentiert.
- 6.11.4: Abschlussprüfung des freigegebenen Entwicklungsstands, erneute isolierte Bedienprobe einschließlich Datenbankmigration, Anmeldung, Haushalts- und Listenfunktionen, Logout und Integrität.
- 6.11.5: Abschlussdokumentation, geprüftes lokales Quellcodearchiv, Git-Commit der fünf freigegebenen Dokumente und GitHub-Abgleich. Der Erfolg der Sicherung wird ausschließlich im Abschlussprüfbericht bestätigt.
- 243 bisherige protokollierte Kontrollen aus 6.10 und 6.11.1–3 (207 + 36, einschließlich Wiederholungsprüfungen). Keine Aussage über die Anzahl unabhängiger Testfälle im Gesamtprojekt.
- Entwicklungsphase 6: 10 von 11 Teilphasen bereits freigegeben. Nach erfolgreicher 6.11-Abschlussprüfung und ausdrücklicher Gesamtfreigabe durch den Projektverantwortlichen ist die Entwicklungsphase mit 11/11 Teilphasen abgeschlossen.
- Zusatzkosten der bisherigen Entwicklung laut Projektprotokoll: 0,00 EUR. Keine Hostingbuchung, kein produktiver Fernzugriff, keine Produktionsfreigabe.

### Offene Produktionsabnahme

Zielhost und Betriebskosten klären, private HTTPS-Bereitstellung und reale Zugriffsschutzmaßnahmen einschließlich Firewall, ACL und Rate-Limits prüfen, Dienst-/Timer- und Bootprüfung auf dem Zielhost durchführen, externe verschlüsselte Datensicherung mit Rücksicherung und Alarmierung testen, realen Mobilfunk-/Kameratest auf Samsung S23 Plus sowie manuelle Sichtprüfung durchführen. Datenschutz, Sicherheitsrisiken und Betriebsbedingungen abschließend bewerten. Produktionsfreigabe gesondert erteilen. Quellen auf GitHub ersetzen keine fachliche Datensicherung.

### Prüfnachweise

- `Pruefung_61012_61013_20261220_125607_577814.txt` – SHA-256 `5fb2c93a86506cfbed9f438266b40905b650c04e813be36cf58ef87eb8ef008e`
- `Pruefung_6111_6113_20261220_131241_739720.txt` – SHA-256 `2f15ef7c4786369c02404686b4bd500bd82974c18d6f90485576aff75b97a77f`
- Abschlussprüfbericht `Pruefung_6114_6115_20261220_131710_827039.txt` (lokal im Downloads-Ordner).

Gesamtabschlussfreigabe Phase 6.11 und Entwicklungsphase 6 nach erfolgreicher GitHub-Sicherung ausstehend.

## Betriebsdokumentation Phase 11.7

- [Betrieb und Datensicherung](docs/BETRIEB_DATENSICHERUNG_PHASE11.md)
- [Notfall- und Wiederherstellungsanleitung](docs/NOTFALL_WIEDERHERSTELLUNG_PHASE11.md)
- [Abschluss der Wiederherstellungspruefung](docs/ABSCHLUSS_PHASE11_7.md)

## Phase 12.8 - Betriebsabschluss

Stand: 2026-12-28. Phase 12.7 wurde am 28.12.2026 freigegeben.
Die technische Abschlusspruefung 12.8 wurde ausgefuehrt.
Betrieb und Sicherungen: OK. 5 verschluesselte Tagesarchive
stimmen mit dem Oracle-Bestand ueberein. Kostenanzeige 0,00 EUR und
Free Tier ohne Upgrade durch den Betreiber manuell bestaetigt.
Formelle Gesamtfreigabe der Phase 12 folgt separat.

Details: [Abschluss Phase 12](docs/ABSCHLUSS_PHASE12.md).

## Phase 13.6 - Free-Tier-Langzeitrisiken

Stand 30.12.2026: Technische Abschlusspruefung und manuelle OCI-Pruefung
abgeschlossen. 31/31 Selbsttests, 7/7 externe Archivabgleiche, GPG 2.4.9
verfuegbar. Kostenanzeige Dezember: 0,00 EUR. Erhoehtes langfristiges
Rueckforderungsrisiko bleibt bestehen. Formelle Betreiberfreigabe ausstehend.

Details: [Abschlussbericht Phase 13.6](docs/ABSCHLUSS_PHASE_13_6.md).

Naechste Schritte nach Gesamtfreigabe: Phase 13.7 (50 bereits
freigegebene Standardkategorien), danach Phase 14 (Notfallplan).

## Phase 13.7 - Standardkategorien

Phase 13.6 vom Betreiber am 30.12.2026 einschliesslich Einschränkungen freigegeben.
Phase 13.7: 50 Standardkategorien je aktivem Haushalt produktiv bereitgestellt.
100 Kategorien in zwei aktiven Haushalten ergänzt, keine fehlenden
Standardkategorien im Kontrollplan. Automatisierte Tests, produktive Sicherungen,
Dienstprüfung und praktische Funktionstests erfolgreich am 30.12.2026.
Keine zusätzlichen kostenpflichtigen Ressourcen eingerichtet.
Formelle Gesamtabschlussfreigabe am 30.12.2026 erteilt.

[Details Phase 13.7](docs/PHASE_13_7_STANDARDKATEGORIEN.md).


## Phase 14 - Notfall- und Wiederanlaufkonzept

Phase 13.7 am 30.12.2026 formell freigegeben. Phase 14: Notfallplan, isolierte Wiederherstellung und Anwendungstest dokumentiert. Keine zusätzlichen kostenpflichtigen Ressourcen eingerichtet. Formelle Phase-14-Freigabe nach Abschlussprüfung separat.

[Notfall- und Wiederanlaufkonzept](docs/PHASE_14_NOTFALL_UND_WIEDERANLAUF.md).
