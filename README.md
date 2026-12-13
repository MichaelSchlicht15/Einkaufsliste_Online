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
