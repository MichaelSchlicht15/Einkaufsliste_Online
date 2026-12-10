# Einkaufsliste Online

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
