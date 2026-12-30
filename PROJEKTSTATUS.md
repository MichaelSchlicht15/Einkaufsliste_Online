# Projektstatus - Einkaufsliste Online

## 1. Allgemeine Projektinformationen

- Projekt: Einkaufsliste Online
- Stand: 09.12.2026
- Entwicklungsumgebung: Visual Studio Code
- Programmiersprache: Python
- Webframework: Flask
- Versionsverwaltung: Git und GitHub
- Zusatzkosten: 0,00 EUR

## 2. Aktueller Entwicklungsstand

| Projektphase | Fortschritt |
|---|---:|
| Phase 6 | Neuberechnung ausstehend |
| Phase 6.4 | Neuberechnung ausstehend |
| Phase 6.4.4 - Login | 100 % |
| Phase 6.4.5 - Logout | 100 % |

## 3. Implementierte Funktionen

- Benutzerregistrierung
- Benutzeranmeldung
- Passwortverarbeitung
- Sitzungsverwaltung
- Zugriffskontrolle
- CSRF-Schutz
- Logout-Funktion
- Responsive Benutzeroberflaeche

## 4. Testergebnisse

### Login

- 14 von 14 Tests bestanden
- Freigabe erteilt

### Logout

- 10 von 10 Funktionstests bestanden
- CSRF-Schutz erfolgreich geprueft
- Browser-Zurueck-Funktion geprueft
- Erneute Anmeldung erfolgreich
- Mobile Darstellung in Browser-Simulation geprueft
- Test auf einem echten Smartphone noch ausstehend
- Freigabe erteilt am 09.12.2026

## 5. Datenbank und Testdatenbereinigung

- Datenbanksicherung erfolgreich erstellt
- Dateigroesse der Sicherung: 188416 Bytes
- Integritaetspruefung bestanden
- Datenbankabhaengigkeiten geprueft
- Testbenutzer erfolgreich entfernt
- Verbleibende Benutzer: 0
- Fremdschluesselfehler: 0
- Datenbank technisch intakt

## 6. Naechste Arbeitsschritte

1. Aktualisierte Projektdokumentation sichern.
2. Git-Commit erstellen.
3. Aenderungen auf GitHub uebertragen.
4. Gesamtprojektfortschritt neu berechnen.
5. Benutzerverwaltung weiterentwickeln.

## 7. Kostenuebersicht

Bisherige Zusatzkosten: 0,00 EUR.

---

# Phase 6.4.6 - Geschuetzte Seiten und Sitzungsverwaltung

## 1. Aktueller Projektstand

- Projekt: Einkaufsliste Online
- Projektverantwortlicher: Michael Schlicht
- Datum: 10.12.2026
- Entwicklungsumgebung: Visual Studio Code
- Programmiersprache: Python
- Webframework: Flask
- Datenbank: SQLite
- Versionsverwaltung: Git und GitHub
- Zusatzkosten: 0,00 EUR

Dieser Abschnitt ersetzt inhaltlich die aelteren
Statusangaben zur Phase 6.4.6.

## 2. Entwicklungsfortschritt

| Projektphase | Fortschritt |
|---|---:|
| Phase 6 - Gesamtentwicklung (vorlaeufig) | 32,3 % |
| Phase 6.4 - Abgeschlossene Teilphasen | 55,6 % |
| Phase 6.4.4 - Login | 100 % |
| Phase 6.4.5 - Logout | 100 % |
| Phase 6.4.6 - Geschuetzte Seiten | 90,9 % vor GitHub-Sicherung |

## 3. Zielsetzung

Entwicklung eines geschuetzten Benutzerbereichs
mit sicherer Zugriffskontrolle, automatischer
Weiterleitung, Sitzungsverwaltung und Cache-Schutz.

## 4. Implementierte Funktionen

- Geschuetzter Benutzerbereich
- Zugriffskontrolle mit Flask-Login
- Personalisierte Benutzeroberflaeche
- Navigation zwischen Startseite und Benutzerbereich
- Responsive Darstellung
- Einheitliches schwarz-oranges Design
- Automatische Weiterleitung zur Anmeldung
- Weiterleitung zum urspruenglichen internen Ziel
- Schutz vor externen Weiterleitungen
- Initialisierung der Benutzersitzung
- Ueberwachung der letzten Aktivitaet
- Automatischer Sitzungsablauf
- Maximale Sitzungsdauer
- Geschuetzte Session-Cookies
- Globaler CSRF-Schutz
- Browser-Cache-Schutz
- Zugriffsschutz nach der Abmeldung

## 5. Sicherheitskonfiguration

| Einstellung | Wert |
|---|---|
| SESSION_COOKIE_HTTPONLY | True |
| SESSION_COOKIE_SAMESITE | Lax |
| SESSION_COOKIE_SECURE lokal | False |
| SESSION_COOKIE_SECURE HTTPS-Simulation | True |
| SESSION_COOKIE_DOMAIN | None |
| Effektiver Cookie-Pfad | / |
| SESSION_PROTECTION | strong |
| SESSION_IDLE_TIMEOUT | 1800 Sekunden |
| SESSION_MAX_DURATION | 43200 Sekunden |
| WTF_CSRF_ENABLED | True |
| WTF_CSRF_TIME_LIMIT | 3600 Sekunden |
| Remember-me-Funktion | Deaktiviert |

## 6. Sitzungsverwaltung

- Maximale Inaktivitaet: 30 Minuten
- Maximale Sitzungsdauer: 12 Stunden
- Pruefung bei dynamischen Anfragen
- Statische Dateien verlaengern die Sitzung nicht
- Fehlende Sitzungsdaten werden erkannt
- Ungueltige Zeitstempel werden erkannt
- Nach Sitzungsablauf ist eine Anmeldung erforderlich
- Abgelehnte Formularanfragen beenden keine gueltige Sitzung

## 7. Browser-Cache-Schutz

Implementierte HTTP-Header:

- Cache-Control: no-store
- Cache-Control: no-cache
- Cache-Control: must-revalidate
- Cache-Control: private
- Cache-Control: max-age=0
- Pragma: no-cache
- Expires: 0
- Vary: Cookie

Statische Dateien bleiben vom allgemeinen
Cache-Verbot ausgenommen.

Praktischer Browser-Zurueck-Test nach Logout:
Erfolgreich bestanden und bestaetigt.

## 8. Testergebnisse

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
| Gesamtergebnis | 81 von 81 |

Erfolgsquote der dokumentierten Testreihen: 100 %.

Die Summe enthaelt auch wiederholte Funktionspruefungen.

## 9. Abschliessende Sicherheitstests

1. Unberechtigter Zugriff wird verweigert.
2. Anmeldung ohne CSRF-Token wird blockiert.
3. Automatische Weiterleitung funktioniert.
4. Geschuetzter Benutzerbereich ist erreichbar.
5. Unabhaengige Browsersitzungen bleiben getrennt.
6. Abmeldung ueber GET wird blockiert.
7. Abmeldung ohne CSRF-Token wird blockiert.
8. Ungueltige CSRF-Token werden erkannt.
9. Gueltige Sitzung bleibt nach abgewehrten Anfragen erhalten.
10. Ordnungsgemaesse Abmeldung funktioniert.
11. Zugriff nach Logout wird verweigert.
12. Alter CSRF-Token ist in der abgemeldeten Sitzung ungueltig.

Testergebnis: 12 von 12 bestanden.

## 10. Datenbanksicherung

- Sicherungsdatum: 10.12.2026
- Sicherungsdatei: backup_20261210_192305_965171.db
- Dateigroesse: 188416 Byte
- Integritaetspruefung: OK
- Fremdschluesselverletzungen: 0
- Gepruefte Fremdschluessel: 7
- Verknuepfte Datensaetze: 0
- Sicherungsdatei bleibt lokal erhalten

## 11. Testdatenbereinigung

- Benutzer vor Loeschung: 1
- Geloeschte Testbenutzer: 1
- Benutzer nach Loeschung: 0
- Verbliebene Testbenutzer: 0
- Beeintraechtigte verknuepfte Datensaetze: 0
- Abschliessende Integritaetspruefung: OK
- Fremdschluesselverletzungen: 0
- Testdatenbereinigung erfolgreich bestaetigt

Der Testbenutzer wurde aus der aktiven Datenbank
entfernt. Er bleibt in der Sicherungsdatei enthalten.

## 12. Abschliessender Datenbankstatus

| Tabelle | Datensaetze |
|---|---:|
| alembic_version | 1 |
| artikel | 0 |
| artikel_alias | 0 |
| benutzer | 0 |
| einkaufslisten | 0 |
| einkaufspositionen | 0 |
| geschaefte | 0 |
| haushalt_mitglieder | 0 |
| haushalte | 0 |
| kassenbon_positionen | 0 |
| kassenbons | 0 |
| kategorien | 0 |
| kaufzuordnungen | 0 |

Datenbanktabellen insgesamt: 13.

Der Alembic-Versionsdatensatz bleibt erhalten.

## 13. Geaenderte Programmdateien

- app.py
- routes/auth.py
- templates/index.html
- templates/benutzerbereich.html

## 14. Arbeitsschritte

1. Anforderungsdefinition - abgeschlossen
2. Bestandsaufnahme - abgeschlossen
3. Geschuetzte Seiten - abgeschlossen
4. Automatische Weiterleitung - abgeschlossen
5. Sichere Sitzungsverwaltung - abgeschlossen
6. Automatischer Sitzungsablauf - abgeschlossen
7. Session-Cookies - abgeschlossen
8. Browser-Cache-Schutz - abgeschlossen
9. Abschliessende Sicherheitstests - abgeschlossen
10. Dokumentation und Abschlussfreigabe - abgeschlossen
11. GitHub-Sicherung - letzter Abschlussschritt

## 15. Offene Pruefungen fuer den Produktivbetrieb

- Praktischer Test auf einem echten Smartphone
- Tatsaechlicher HTTPS-Onlinebetrieb
- Serverseitige Sperrung kopierter Sitzungscookies
- Schutz gegen Wiederverwendung alter Sitzungen
  bei erneut vergebenen Benutzer-IDs
- Produktionsgeeigneter WSGI-Server
- Deaktivierung des Flask-Debugmodus
- Browseruebergreifende Sicherheitspruefungen

Der Sitzungsablauf wird bei der naechsten
dynamischen Anfrage erkannt.

Die bisherige Freigabe betrifft die lokale
Entwicklungsumgebung und keine Produktionsfreigabe.

## 16. Kostenuebersicht

Zusaetzliche Softwarekosten: 0,00 EUR
Zusaetzliche Lizenzkosten: 0,00 EUR
Bisherige Hostingkosten: 0,00 EUR

Gesamte bisherige Zusatzkosten: 0,00 EUR.

## 17. Abschlussstatus

Technische Umsetzung erfolgreich.
Dokumentierte Funktions- und Sicherheitspruefungen bestanden.
Datenbanksicherung erfolgreich.
Testdatenbereinigung erfolgreich.
Datenbankintegritaet bestaetigt.

README-Aktualisierung abgeschlossen.
Abschlussfreigabe am 10.12.2026 erteilt.
GitHub-Sicherung ist der letzte Abschlussschritt.

## 18. Offizielle Abschlussfreigabe

- Projekt: Einkaufsliste Online
- Projektphase: 6.4.6
- Bezeichnung: Geschuetzte Seiten und Sitzungsverwaltung
- Freigabedatum: 10.12.2026
- Freigabe durch: Michael Schlicht
- Technische Umsetzung: abgeschlossen
- Funktions- und Sicherheitspruefungen: 81 von 81
- Erfolgsquote: 100 Prozent
- Datenbanksicherung: erfolgreich
- Testdatenbereinigung: erfolgreich
- Verbliebene Testbenutzer: 0
- Fremdschluesselverletzungen: 0
- Projektdokumentation: abgeschlossen
- README-Dokumentation: abgeschlossen
- Abschlussfreigabe: erteilt
- Bisherige Zusatzkosten: 0,00 EUR

## 19. Abschlussbedingung

Vor GitHub-Sicherung:

- Phase 6.4.6: 90,9 Prozent
- Abgeschlossene Arbeitsschritte: 10 von 11

Nach erfolgreichem Commit, Push und
Bestaetigung des GitHub-Sicherungsstands:

- Phase 6.4.6: 100 Prozent
- Abgeschlossene Arbeitsschritte: 11 von 11
- Phase 6.4: 6 von 9 Teilphasen abgeschlossen
- Phase 6.4: 66,7 Prozent

Die Freigabe gilt ausschliesslich fuer den
lokalen Entwicklungsstand.

Die dokumentierten Anforderungen fuer den
spaeteren Produktivbetrieb bleiben bestehen.

## 20. Phase 6.4.7 - Optimierung der Benutzeroberflaeche

Projekt: Einkaufsliste Online
Projektverantwortlicher: Michael Schlicht
Bearbeitungsdatum: 10.12.2026

### 20.1 Zielsetzung

Optimierung der vorhandenen Benutzeroberflaeche
unter besonderer Beruecksichtigung von:

- Benutzerfreundlichkeit
- Einheitlicher Gestaltung
- Responsiver Darstellung
- Barrierearmer Bedienung
- Passwortvalidierung
- Datenschutz
- Technischer Stabilitaet

### 20.2 Technische Umsetzung

Folgende Funktionen wurden umgesetzt
beziehungsweise im Rahmen der Phase geprueft:

- Einheitliches Schwarz-Orange-Design
- Optimierte Login-Seite
- Optimierte Registrierungsseite
- Zentrale CSS-Farbdefinitionen
- Responsives Layout
- Passwortsichtbarkeit ueber Augensymbole
- Getrennte Steuerung beider Passwortfelder
- Dynamischer Passwortzeichenzaehler
- Live-Validierung der Passwortlaenge
- Live-Pruefung der Passwortuebereinstimmung
- Unterstuetzung von Unicode-Zeichen
- Tastaturnavigation
- Optische Hervorhebung des aktiven Elements

### 20.3 Geaenderte Programmdateien

- static/css/style.css
- static/js/script.js
- templates/login.html
- templates/register.html

Die abschliessende Kontrolle aller geaenderten
Dateien erfolgt vor der GitHub-Sicherung.

### 20.4 Pruefergebnisse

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

Die Summe enthaelt auch wiederholte
Funktions- und Sicherheitspruefungen.

### 20.5 Passwortvalidierung und Unicode

- 127 Zeichen: gueltig
- 128 Zeichen: gueltig
- 129 Zeichen: ungueltig
- 12 Umlaute: gueltig
- 11 Emojis: ungueltig
- 12 Emojis: gueltig
- Leeres Passwortfeld: neutraler Ausgangszustand

Alle sieben clientseitigen Pruefungen bestanden.

### 20.6 Tastaturnavigation und Fokus

- Vorwaertsnavigation mit Tabulator
- Rueckwaertsnavigation mit Umschalt und Tabulator
- Optische Fokusanzeige
- Erreichbarkeit der Augensymbole
- Bedienung mit Enter
- Bedienung mit Leertaste
- Passwortinhalt bleibt unveraendert
- Keine unbeabsichtigte Formularuebermittlung

Alle acht Pruefungen bestanden.

### 20.7 Passwortschutz bei Seitenwechsel

- Normales Neuladen
- Erzwungenes Neuladen
- Wechsel zur Login-Seite
- Browser-Zurueck-Funktion
- Browser-Vorwaerts-Funktion
- Zuruecksetzen der Passwortsichtbarkeit
- Schliessen und erneutes Oeffnen eines Tabs

Alle sieben Pruefungen bestanden.

In den getesteten Szenarien wurden keine
unbeabsichtigt erhaltenen Passworteingaben
festgestellt.

### 20.8 Passwortspeicherung und Protokollierung

Folgende Pruefungen wurden erfolgreich durchgefuehrt:

- Local Storage
- Session Storage
- JavaScript-lesbare Browser-Cookies
- Browserkonsole
- JavaScript-Quellcode
- Serverseitige Quellcodepruefung

Das verwendete Testpasswort wurde in den
untersuchten Browserspeichern nicht gefunden.

Die gezielte Quellcodepruefung ergab keine
Hinweise auf eine explizite Passwortausgabe.

Die Pruefung umfasste keine erneute Registrierung,
keine tatsaechliche Passwortuebermittlung und
keine erneute Kontrolle gespeicherter Passwort-Hashes.

HttpOnly-Cookies und externe Passwortmanager
waren nicht Bestandteil der Speicherpruefung.

### 20.9 Analyse der Browserfehlermeldungen

Bei der praktischen Browserpruefung wurden
zunaechst externe Fehlermeldungen festgestellt.

Folgende Browsererweiterungen wurden fuer
eine Kontrollpruefung voruebergehend deaktiviert:

- Avira Password Manager
- Avira Safe Shopping
- Bitcleaner Surfguard

Ergebnis der anschliessenden Kontrollpruefung:

- Sichtbare JavaScript-Fehlermeldungen: 0
- Sichtbare Warnmeldungen: 0
- Sichtbare Passwortausgaben: 0

Die Fehlermeldungen standen nach dem Ergebnis
der Kontrollpruefung im Zusammenhang mit
den Browsererweiterungen.

Eine Einzelzuordnung der Fehler zu bestimmten
Erweiterungen wurde nicht durchgefuehrt.

### 20.10 Entwicklungsumgebung und Einschraenkungen

Die JavaScript-Pruefungen wurden im Browser
Microsoft Edge durchgefuehrt.

Node.js war nicht installiert.
Eine separate Node.js-Syntaxpruefung
wurde daher nicht durchgefuehrt.

Die bestandenen lokalen Pruefungen stellen
keine vollstaendige Sicherheitszertifizierung
und keine Produktionsfreigabe dar.

Die bereits dokumentierten Anforderungen
fuer den spaeteren Onlinebetrieb bleiben bestehen.

### 20.11 Datenbank und Kosten

Im Rahmen der abschliessenden UI-Pruefungen
wurden keine neuen Benutzerkonten erstellt.

Aenderungen am Datenbankschema waren
nicht Bestandteil dieser Phase.

Die abschliessende Datenbankkontrolle wurde erfolgreich abgeschlossen.

Zusaetzliche Entwicklungskosten: 0,00 EUR
Bisherige Zusatzkosten gesamt: 0,00 EUR

### 20.12 Abschlussstatus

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

## 21. Phase 6.4.8 - Funktions- und Sicherheitstests

Dokumentationsstand: 12.12.2026

Projektverantwortlicher: Michael Schlicht

Die folgenden Angaben dokumentieren den aktuellen
Entwicklungsstand der Phase 6.4.8.

Fruehere Statusangaben in diesem Dokument
bleiben als historische Entwicklungsnachweise erhalten.

Der ausfuehrliche Testabschlussbericht befindet sich hier:

[TESTABSCHLUSSBERICHT_6.4.8.md](TESTABSCHLUSSBERICHT_6.4.8.md)

### 21.1 Zielsetzung

Ziel der Phase 6.4.8 ist die systematische
Ueberpruefung der implementierten Benutzerverwaltung
und der zugehoerigen Sicherheitsmechanismen.

Die Funktionen wurden einzeln sowie innerhalb
vollstaendiger Benutzerablaeufe untersucht.

Der Anwendungsquellcode wurde waehrend
dieser Testphase nicht veraendert.

Die Originaldatenbank blieb an den
dokumentierten Kontrollzeitpunkten unveraendert.

### 21.2 Gepruefter Entwicklungsstand

| Merkmal | Ergebnis |
|---|---|
| Entwicklungsstand | Phase 6.4.7 abgeschlossen |
| Git-Branch | main |
| Python | 3.13.17 |
| Flask | 3.1.3 |
| Entwicklungsumgebung | Visual Studio Code |
| Betriebssystem | Windows 11 |
| Datenbank | SQLite |
| Datenbankmigration | Alembic / Flask-Migrate |

Gepruefter Git-Commit:

`84b133629ec967aa6a0907633c0fe4bca07d20cc`

Der Commit entspricht dem gesicherten
Entwicklungsstand nach Abschluss der Phase 6.4.7.

Die Dokumentation der Phase 6.4.8 wird
in einem separaten Commit gesichert.

### 21.3 Pruefstrategie

Die Pruefungen wurden unter Verwendung
folgender Methoden durchgefuehrt:

- Automatisierte Python-unittest-Pruefungen
- Flask-Testclient
- Isolierte SQLite-Testdatenbanken
- Fiktive Testbenutzer
- Aktivierter CSRF-Schutz
- Praktische Browserpruefungen in Microsoft Edge
- Responsive Geraetesimulation
- Lesende Datenbankpruefungen
- SHA-256-Vergleiche
- Git-Status- und Commit-Kontrollen

Schreibende Funktionstests wurden ausschliesslich
in isolierten Testumgebungen durchgefuehrt.

Die verwendeten temporaeren Testdatenbanken
wurden anschliessend entfernt.

### 21.4 Gesamtergebnis des Pruefplans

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

Alle finalen Auswertungen der durchgefuehrten
regulaeren Testfaelle waren erfolgreich.

DB-09 meldete einen erfolgreichen Teststatus,
obwohl keine Logdateien zur Inhaltspruefung
vorhanden waren.

Die beiden zurueckgestellten Browserpruefungen
werden nicht als bestanden gewertet.

### 21.5 Qualitaetskennzahlen

| Kennzahl | Ergebnis |
|---|---:|
| Geplante regulaere Testfaelle | 94 |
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

Sie entspricht nicht der Anzahl unterschiedlicher
regulaerer Testfaelle dieser Phase.

Die 88 praktischen Einzelkriterien sind
Bestandteil der neun praktischen Browserpruefungen.

Die 14 zusaetzlichen technischen Abschlusskontrollen
werden separat dokumentiert.

Eine doppelte Anrechnung auf den regulaeren
Pruefplan erfolgt nicht.

### 21.6 Sicherheitspruefungen

Die vorgesehenen Tests bestaetigten:

- Serverseitige Eingabevalidierung
- Ablehnung ungueltiger Registrierungen
- Schutz vor doppelten E-Mail-Adressen
- Passwortlaengen von 12 bis 128 Zeichen
- Speicherung von Passwort-Hashes
- Verwendung individueller Salts
- Ablehnung falscher Zugangsdaten
- Ablehnung inaktiver Benutzerkonten
- Geschuetzte Anwendungsbereiche
- Nicht permanente Benutzersitzungen
- Inaktivitaetsgrenze von 1800 Sekunden
- Maximale Sitzungsdauer von 43200 Sekunden
- CSRF-Schutz bei Registrierung, Anmeldung und Abmeldung
- Behandlung ausgewaehlter manipulierter Eingaben
- HTML-Escaping der untersuchten Benutzerdaten
- Schutz vor untersuchten externen Weiterleitungszielen
- Ablehnung nicht erlaubter HTTP-Methoden
- Browser-Cache-Schutz

Das beobachtete Passwort-Hashverfahren
verwendet scrypt mit N=32768, r=8 und p=1.

Eine gesonderte Bewertung der Hashparameter
fuer den spaeteren Produktivbetrieb bleibt erforderlich.

Die bestandenen lokalen Sicherheitspruefungen
ersetzen keinen vollstaendigen Penetrationstest.

### 21.7 Benutzeroberflaeche und Browserkompatibilitaet

| Pruefnummer | Pruefung | Ergebnis |
|---|---|---|
| UI-01 | Oeffentliche Seiten | Bestanden |
| UI-02 | Statische Dateien | Bestanden |
| UI-03 | Formularattribute | Bestanden |
| UI-04 | Technische Barrierefreiheit | Bestanden |
| UI-05 | Microsoft Edge | Bestanden |
| UI-06 | Google Chrome | Zurueckgestellt |
| UI-07 | Mozilla Firefox | Zurueckgestellt |
| UI-08 | Desktop-Darstellung | Bestanden |
| UI-09 | Tablet-Darstellung | Bestanden |
| UI-10 | Smartphone-Darstellung | Bestanden |
| UI-11 | Passwortsichtbarkeit | Bestanden |
| UI-12 | Live-Passwortvalidierung | Bestanden |
| UI-13 | Tastaturnavigation und Fokus | Bestanden |
| UI-14 | Browsernavigation und Zugriffsschutz | Bestanden |
| UI-15 | Neuladen und Cache | Bestanden |

Gepruefte Bildschirmgroessen in der Geraetesimulation:

- 1920 x 1080 Pixel
- 1366 x 768 Pixel
- 768 x 1024 Pixel
- 1024 x 768 Pixel
- 390 x 844 Pixel
- 320 x 568 Pixel

Die praktischen Browserpruefungen wurden durch
den Projektverantwortlichen bestaetigt.

Tests auf physischen mobilen Endgeraeten
sowie eine vollstaendige Barrierefreiheitspruefung
stehen weiterhin aus.

### 21.8 Uebergreifende Funktionstests

Alle acht vorgesehenen End-to-End-Pruefungen
auf Anwendungsebene wurden bestanden.

| Pruefnummer | Pruefszenario | Ergebnis |
|---|---|---|
| E2E-01 | Vollstaendiger Benutzerlebenszyklus | Bestanden |
| E2E-02 | Fehlerhafte Registrierung und Korrektur | Bestanden |
| E2E-03 | Schutz vor doppelter Registrierung | Bestanden |
| E2E-04 | Getrennte Benutzersitzungen | Bestanden |
| E2E-05 | Geschuetzter Aufruf und Weiterleitung | Bestanden |
| E2E-06 | Sitzungsablauf und Wiederanmeldung | Bestanden |
| E2E-07 | CSRF-Token-Wechsel und Abmeldung | Bestanden |
| E2E-08 | Erneute Authentifizierung | Bestanden |

- Testlaufzeit: 6,399 Sekunden
- Fehler: 0
- Fehlgeschlagene Testfaelle: 0
- Uebersprungene Testfaelle: 0
- Fiktive Testbenutzer: 9
- Testdatenbankintegritaet: OK
- Fremdschluesselverletzungen: 0
- Testdatenbereinigung: erfolgreich
- Exit-Code: 0

Die E2E-Pruefungen wurden mit dem
Flask-Testclient und nicht mit einer
vollstaendigen Browserautomatisierung durchgefuehrt.

### 21.9 Datenbank und Datenschutz

Die abschliessende Datenbank- und Datenschutzkontrolle
meldete zehn von zehn erfolgreichen Testauswertungen.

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

Bestaetigter SHA-256-Pruefwert
der Originaldatenbank:

`9f39cd56e286c2271d0ab1fac17c2ee2dc85eb87d2ad6061a368c5cde65b86e2`

Die Originaldatenbank befindet sich
ausserhalb des Git-Repositorys.

Die Datenbankstruktur enthaelt eine
eindeutige Benutzer-ID als Primaerschluessel,
eine verpflichtende eindeutige E-Mail-Adresse
und ein verpflichtendes Passwort-Hash-Feld.

Es waren keine pruefbaren Logdateien vorhanden.

Daraus kann keine Aussage ueber die
Datenschutzqualitaet einer aktiven
Protokollierung abgeleitet werden.

Die Datenbank- und Datenschutzkontrolle
erfolgte ausschliesslich lesend.

### 21.10 Abweichungen und Korrekturmassnahmen

| Abweichung | Korrekturmassnahme | Status |
|---|---|---|
| Zusaetzlicher Testfall im Authentifizierungs-Erstlauf | Hilfsmethode umbenannt | Behoben |
| Fehlerhafte JavaScript-Erwartung im UI-Erstlauf | Testerwartung angepasst | Behoben |
| Unterbrochene automatische Testdatenbereinigung | Separate technische Kontrolle | Behoben |
| Zwei verbliebene Browser-Testverzeichnisse | Freigegebene gezielte Bereinigung | Behoben |

Der erste Authentifizierungs-Testlauf enthielt
13 statt der vorgesehenen 12 Testfaelle.

Der korrigierte Testlauf erreichte
12 von 12 bestandenen Testfaellen.

Der erste automatisierte UI-Testlauf erreichte
drei von vier bestandenen Testfaellen.

Der korrigierte Testlauf erreichte
vier von vier bestandenen Testfaellen.

Beim Beenden des Browser-Testservers
trat Exit-Code -1 auf.

Die anschliessende technische Kontrolle
ergab zunaechst 13 von 14 bestandenen Kontrollen.

Nach freigegebener Bereinigung beider
Testverzeichnisse wurden 14 von 14
technischen Abschlusskontrollen bestanden.

Die Originaldatenbank und der Anwendungscode
blieben unveraendert.

### 21.11 Offene Anforderungen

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

Diese offenen Anforderungen stellen
keine bestandenen Pruefungen dar.

Die aktuelle Testphase stellt keine
Produktionsfreigabe, vollstaendige
Sicherheitszertifizierung oder DSGVO-Zertifizierung dar.

### 21.12 Kostenuebersicht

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

### 21.13 Projektfortschritt und Freigabestatus

| Arbeitsschritt | Status |
|---|---|
| 6.4.8.1 - Kontrolle des Ausgangszustands | Freigegeben |
| 6.4.8.2 - Erstellung des Pruefplans | Freigegeben |
| 6.4.8.3 - Registrierung und Eingabevalidierung | Freigegeben |
| 6.4.8.4 - Passwortschutz und Hashverfahren | Freigegeben |
| 6.4.8.5 - Anmeldung und Abmeldung | Freigegeben |
| 6.4.8.6 - Zugriffsschutz und Sitzungsverwaltung | Freigegeben |
| 6.4.8.7 - CSRF-Schutz und manipulierte Eingaben | Freigegeben |
| 6.4.8.8 - Benutzeroberflaeche und Browserkompatibilitaet | Freigegeben mit Einschraenkungen |
| 6.4.8.9 - Uebergreifender Funktionstest | Freigegeben |
| 6.4.8.10 - Datenbank- und Datenschutzkontrolle | Freigegeben mit Einschraenkungen |
| 6.4.8.11 - Abschlussdokumentation | Freigegeben |
| 6.4.8.12 - Offizielle Phasenfreigabe | Freigegeben |
| 6.4.9 - Entwicklungsstand auf GitHub sichern | Ausstehend |

| Fortschrittskennzahl | Ergebnis |
|---|---:|
| Phase 6.4 - freigegebene Teilphasen | 8 von 9 |
| Phase 6.4 - Fortschritt | 88,9 % |
| Phase 6.4.8 - freigegebene Arbeitsschritte | 12 von 12 |
| Phase 6.4.8 - Fortschritt | 100 % |
| Regulaerer Pruefplan | 92 von 94 |
| Pruefplanerfuellung | 97,9 % |

### 21.14 Testnachweise und Abschlussbedingungen

Die detaillierten Testnachweise werden
im folgenden Bericht zusammengefasst:

[TESTABSCHLUSSBERICHT_6.4.8.md](TESTABSCHLUSSBERICHT_6.4.8.md)

Die Testergebnisse basieren auf den
Terminalausgaben der ausgefuehrten
Pruefskripte und den bestaetigten
praktischen Browserpruefungen.

Die automatisierten Testskripte und
urspruenglichen Rohprotokolle wurden
noch nicht vollstaendig und dauerhaft
im Repository archiviert.

Aktueller Abschlussstatus:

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

Die Phase 6.4.8 wurde nach Abschluss
der Dokumentation ausdruecklich freigegeben.

Die anschliessende GitHub-Sicherung
erfolgt im Arbeitsschritt 6.4.9.

---

### 21.15 Offizielles Phasenfreigabeprotokoll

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

## 22. Abschluss der Phase 6.4 - Benutzerverwaltung und Anmeldung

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

## 23. Phase 6.5.4 – Einkaufslisten erstellen und anzeigen

> Abschlussfassung, Stand 15.12.2026. Offizielle Abschlussfreigabe 9D nach lokaler Dokumentationsprüfung ausstehend.

### 23.1 Entwicklungsstand

Haushaltsanlage und Rollenprüfung, Listenanlage, Übersicht mit vier Filteroptionen, Detailansicht und responsive Navigation wurden umgesetzt. Die bisherigen Schritte 1–6 sind freigegeben. Schritt 7 wurde am 15.12.2026 mit 3.074 technischen Kontrollen sowie dem Gesamttest (77/77 Wiederholungstestfälle, 3.024 Einzelkontrollen) freigegeben. Schritt 8 wurde am selben Tag mit 103/103 vom Projektverantwortlichen gemeldeten praktischen Prüfungen freigegeben. Schritt 9A ist mit 151 Kontrollen und Exit-Code 0 abgeschlossen.

| Arbeitsschritt | Stand |
|---|---|
| 1–8 | Freigegeben; ergänzender Nachweis 8W2 bestanden |
| 9A | Bestandsaufnahme abgeschlossen |
| 9B | Testabschlussbericht zur lokalen Übernahme fertig |
| 9C | Dokumentationsergänzungen zur lokalen Übernahme fertig |
| 9D | Dokumentationsprüfung und Abschlussfreigabe ausstehend |

Freigabefortschritt: 8 von 9 Schritten (88,9 %). Phase 6.5: 3 von 13 Abschnitten abgeschlossen (23,1 %). Keine Produktivfreigabe.

### 23.2 Implementierung und Schutzmaßnahmen

Neue Haushalts- und Listenservices, zwei Flask-Blueprints, fünf neue beziehungsweise neu gestaltete fachliche Templates einschließlich des gemeinsamen Layouts, Anbindung an den Benutzerbereich und Erweiterung des CSS. Haushalte und Listen sind benutzer- und mitgliedschaftsbezogen zugriffsgeschützt. Neue Listen beginnen offen; der Name ist erforderlich (150 Zeichen), das Einkaufsdatum optional, die Notiz optional (2.000 Zeichen). Die Haushaltsanlage erfolgt zusammen mit der Administratorzuordnung in einer Transaktion. Eingaben werden serverseitig validiert. Bestehende CSRF-, Sitzungs- und Cache-Schutzmechanismen bleiben aktiv. Die Oberfläche verwendet Karten statt der ursprünglich vorgesehenen Desktop-Tabelle; diese Abweichung ist dokumentiert.

### 23.3 Qualitätskennzahlen

| Kennzahl | Stand |
|---|---:|
| Kumulative erfolgreiche Projektprüfungen einschließlich gemeldeter Browserprüfungen | 568 |
| Technische Kontrollen Phase 6.5 inklusive 207 Starterkontrollen | 7.102 |
| Service-, Integrations- und Regressionstests | 183/183 |
| Praktische Browserprüfungen laut Benutzerprotokollen | 103/103 |
| Separate Wiederholungskontrollen 7A/7F | 3.592 |
| Ergänzungskontrollen 8W2 | 298 |
| Wiederholungs- und Ergänzungskontrollen gesamt | 3.890 |
| Dokumentations-, Freigabe- und Git-Kontrollen einschließlich 151 Kontrollen 9A | 1.240 |
| Separate Bereinigungskontrollen | 119 |
| Zusatzkosten laut Protokollen | 0,00 EUR |

### 23.4 Bestandsaufnahme und Abweichung

35 Projektdateien, 13 Quellcode-/CSS-/JS-Prüfsummen und drei bestehende Dokumentationsprüfsummen erfolgreich geprüft. Originaldatenbank unverändert, Integrität OK, 13 Tabellen, keine fachlichen Datensätze, ein Alembic-Versionsdatensatz, keine Fremdschlüsselverletzungen. Acht archivierte Prüfberichte vorhanden und erfolgreich abgeglichen. Lokaler Branch main, erwartete HEAD- und origin/main-Referenzen, Staging leer; kein neuer GitHub-Push.

Der erste Browserabschluss wies fünf statt sechs Listen aus. Der gezielte Wiederholungslauf 8W bestätigte sechs Listen, brach jedoch bei der Detailprüfung des Haushalts A ab. Der automatische Ergänzungstest 8W2 schloss die Nachweisabweichung mit 298 bestandenen Kontrollen und Exit-Code 0: Haushalt A eine Liste, Haushalt B fünf Listen, zwei korrekte neue Listen von A und C, vier unveränderte Referenzlisten. Originaldateien und Originaldatenbank unverändert, Testumgebung entfernt. Der frühere Abbruch bleibt dokumentiert. Keine rückwirkende Bestätigung aller Browseraktionen und keine Produktivfreigabe. Die 298 Kontrollen werden separat gezählt; keine zusätzlichen unabhängigen Browserprüfungen.

### 23.5 Weitere Aufgaben

Abschlussdokumentation prüfen und final freigeben, anschließend Phase 6.5.5 – Einkaufslisten bearbeiten und löschen. Physische mobile Geräte, browserübergreifende Prüfungen, vollständige Barrierefreiheit, produktive HTTPS-Sicherheit, Last-/Parallelzugriffstests und Penetrationstest bleiben weiterführende Aufgaben. GitHub-Sicherung des gesamten Abschnitts 6.5 planmäßig in 6.5.13. Detaillierte Nachweise und Einschränkungen siehe TESTABSCHLUSSBERICHT_6.5.4.md (Abschlussfassung zur Prüfung).


## 24. Phase 6.5.5 – Einkaufslisten bearbeiten und löschen

Stand 15.12.2026. Phase 6.5.4 wurde ausdrücklich durch den Projektverantwortlichen abschließend freigegeben. Phase 6.5.5 ist technisch bestanden; offizielle Abschlussfreigabe steht aus.

### Umsetzung

- Bearbeitung offener Listen durch aktive Haushaltsmitglieder und Administratoren.
- Abschluss nur bei offenen Listen ohne unerledigte Positionen; Abschlusszeit wird gesetzt.
- Archivierung abgeschlossener Listen unter Erhalt des Abschlusszeitpunkts.
- Endgültige Löschung nur durch Administratoren, bei offener leerer Liste ohne Abschlusszeitpunkt und mit expliziter Bestätigung. Listen mit Positionen bleiben geschützt.
- Transaktionale Zugriffs-/Statusprüfung, Versionsschutz gegen veraltete Formulare, CSRF, strikte Eingabeprüfung und POST/Redirect/GET.
- Vier Dateien geändert: Einkaufslistenservice, Einkaufslistenrouten, Detailvorlage, CSS. Neue Vorlage `templates/einkaufsliste_verwalten.html`. Keine Migration, keine neuen Abhängigkeiten.

### Prüf- und Freigabestand

| Arbeitspaket | Ergebnis |
|---|---|
| Bestandsaufnahme/Design | Abgeschlossen |
| Entwicklung und automatisierte Prüfungen | 392 Kontrollen bestanden, Exit-Code 0 |
| Praktische Prüfung | 3/3 Aufgaben bestanden, 205 technische Kontrollen bestanden |
| Dokumentation | Abschlussbericht erstellt; technische Übernahme separat prüfen |
| Offizielle Abschlussfreigabe | Ausstehend |

597 technische Kontrollen dieser Phase vor Dokumentation; keine Vermischung mit unabhängigen Testfällen. Die kumulierten technischen Kontrollen der Phase 6.5 betragen damit 7.699 nach bisheriger Zählweise (7.102 + 597), Ergänzungs-/Wiederholungskontrollen 3.890 separat. Bisherige 568 erfolgreiche Projektprüfungen und 103 praktische Browserprüfungen bleiben als historischer Stand der Phase 6.5.4 erhalten; die drei neuen zusammenhängenden Bedienungsaufgaben werden separat ausgewiesen. Dokumentationskontrollen bis Phase 6.5.4: 1.423; neue Kontrollen separat im Abschlussprotokoll. Zusatzkosten 0,00 EUR.

Originaldatenbank unverändert, keine Fremdschlüsselverletzungen, Testumgebungen entfernt. 37 Projektdateien vor dieser Dokumentation; zwei Dokumente werden ergänzt und ein neuer Bericht angelegt. Prüfdetails und lokale Nachweise: [TESTABSCHLUSSBERICHT_6.5.5.md](TESTABSCHLUSSBERICHT_6.5.5.md).

Keine Produktivfreigabe. HTTPS, weitere Browser, physische Mobilgeräte und vollständige Barrierefreiheit bleiben offene Prüfbereiche. Kein Commit oder Push; GitHub-Sicherung in 6.5.13. Nach offizieller Freigabe folgt 6.5.6 – Artikel und Kategorien.


## 25. Phase 6.5.6 – Artikel und Kategorien

Stand 15.12.2026. Phase 6.5.5 offiziell freigegeben. Anforderungen und Design 6.5.6 freigegeben; Entwicklung und automatisierte Bedienungssimulation erfolgreich; Abschlussfreigabe ausstehend.

- Haushaltsbezogene Kategorien- und Artikelstammdaten einschließlich Sortierung, Suche, Filterung, Duplikat-/Barcodeprüfung und Versionsschutz.
- Aktive Mitglieder erstellen und bearbeiten Stammdaten; Administratoren deaktivieren/reaktivieren. Keine endgültige Löschung; Kategorie-/Artikelabhängigkeiten geschützt.
- Aktive Artikel können offenen Einkaufslisten einmalig hinzugefügt werden (Menge 1, gekauft 0, Standardeinheit, offen). Historische Positionen bleiben erhalten, Bezeichnung weiterhin aus aktuellen Stammdaten.
- Sieben bestehende Programmdateien geändert, fünf neue; keine Datenbankmigration und keine neuen Abhängigkeiten.

| Arbeitspaket | Ergebnis |
|---|---|
| Anforderungen und Design | Freigegeben |
| Entwicklung und isolierte Tests | 549 Kontrollen bestanden |
| Automatisierte Bedienungssimulation | 311 Kontrollen, 3/3 Aufgaben bestanden |
| Dokumentation | Abschlussbericht erstellt; Übernahme separat prüfen |
| Offizielle Abschlussfreigabe | Ausstehend |

860 technische Kontrollen vor Dokumentation; kumulativ Phase 6.5 damit 8.559 (7.699 + 860). Wiederholungs-/Ergänzungskontrollen 3.890 separat. Bisherige Dokumentations-/Freigabe-/Git-Kontrollen 1.617; neue separat im Abschlussprotokoll. Keine Umrechnung in unabhängige Testfälle. Drei simulierte Aufgaben, keine neuen manuellen oder visuellen Browserprüfungen. Zusatzkosten 0,00 EUR.

43 Projektdateien vor Dokumentationsübernahme; Originaldatenbank unverändert, isolierte Testdaten entfernt. Details: [TESTABSCHLUSSBERICHT_6.5.6.md](TESTABSCHLUSSBERICHT_6.5.6.md). Die optische Darstellung und Bedienbarkeit im realen Browser sind nicht nachgewiesen und bleiben für die übergreifende UI-/Qualitätsprüfung offen. Keine Produktivfreigabe; kein Commit/Push. GitHub-Sicherung in 6.5.13. Nach Freigabe folgt 6.5.7 – Mengen und Einheiten.


## 26. Phase 6.5.7 – Mengen und Einheiten

Stand 15.12.2026. Phase 6.5.6 offiziell freigegeben; Anforderungen und Design 6.5.7 freigegeben. Entwicklung und automatisierte Bedienungssimulation bestanden, offizielle Abschlussfreigabe ausstehend.

- Individuelle geplante Mengen beim Hinzufügen und Bearbeiten offener Einkaufspositionen; Decimal-Validierung von 0,001 bis 999.999.999,999, Dezimalpunkt oder Dezimalkomma, maximal drei Nachkommastellen.
- Standardeinheit oder individuelle Einheit (maximal 30 Zeichen); Plus-/Minus-Tasten als JavaScript-Bedienhilfe. Keine automatische Einheitenumrechnung und keine Änderung der Artikelstammdaten durch Positionsbearbeitung.
- Bestätigtes Entfernen ungeschützter offener Positionen; Status-, Haushalts-, Versions- und Kaufdatenschutz innerhalb der Schreibtransaktion. Positionen mit Kaufdaten oder Kaufzuordnung bleiben erhalten.
- Sechs bestehende Programmdateien geändert, zwei neu. Keine Datenbankmigration oder zusätzliche Abhängigkeit.

| Arbeitspaket | Ergebnis |
|---|---|
| Anforderungen und Design | Freigegeben |
| Entwicklung und isolierte Tests | 650 Kontrollen bestanden |
| Automatisierte Bedienungssimulation | 316 Kontrollen; 3/3 Aufgaben bestanden |
| Dokumentation | Übernahme separat prüfen |
| Offizielle Abschlussfreigabe | Ausstehend |

966 technische Kontrollen vor Dokumentation; kumulativ Phase 6.5: 9.525 (8.559 + 966). Wiederholungs-/Ergänzungskontrollen 3.890 separat. Bisherige Dokumentations-/Freigabe-/Git-Kontrollen 1.839; neue Dokumentationskontrollen separat im Abschlussprotokoll. Keine Umdeutung in unabhängige Testfälle. Zusatzkosten 0,00 EUR.

46 Projektdateien vor Dokumentationsübernahme; Originaldatenbank unverändert, isolierte Testdaten entfernt. Die Überschrift des Simulationsskripts nennt versehentlich 6.5.6; der geprüfte Skripthash, die 657-Berichtsdatei und die Soll-Ist-Prüfungen belegen Phase 6.5.7. Keine manuelle oder visuelle Browserprüfung. Details: [TESTABSCHLUSSBERICHT_6.5.7.md](TESTABSCHLUSSBERICHT_6.5.7.md). Visuelle Prüfungen einschließlich JavaScript-Bedienung bleiben für 6.5.10 offen. Keine Produktivfreigabe; kein Commit/Push. GitHub-Sicherung in 6.5.13. Nach Freigabe folgt 6.5.8 – Einkaufsstatus und Geschäft.


## 27. Phase 6.5.8 – Einkaufsstatus und Geschäftsauswahl

Stand 15.12.2026. Offizielle Abschlussfreigabe 6.5.7 und Anforderungen/Design 6.5.8 ausdrücklich erteilt. Programmierung, Regression, automatisierte Bedienungssimulation und Dokumentation wurden zu einem Gesamtpaket zusammengefasst.

- Einkaufsstatus wird aus gekaufter Gesamtmenge bestimmt: 0 offen, positive Teilmenge teilweise, mindestens geplante Menge erledigt. Mehrkauf bleibt erhalten. Manuelle Korrekturen und Wiederöffnung stornierter Positionen nur in offenen Listen ohne Kaufzuordnung. Stornieren nur ohne gekaufte Menge; Abschlussdaten werden bei Korrektur zurückgesetzt.
- Status, geplantes Geschäft, Restmenge und Fortschritt (erledigt plus storniert / alle Positionen; getrennte Anzahl tatsächlich erledigter Positionen); Statusfilter; Abhaken als POST mit CSRF- und Versionsschutz. Abgeschlossene oder archivierte Listen sowie Kaufzuordnungen sind vor Änderungen geschützt. Keine Änderung der geplanten Menge durch Statusbuchung.
- Geplantes Geschäft je Position; einfache Neuanlage per Name nur durch Administrator, keine Duplikate im Haushalt. Aktive Haushaltsmitglieder dürfen vorhandene aktive Geschäfte auswählen. Fremde/inaktive Geschäfte können nicht neu zugeordnet werden. Bestehende inaktive Zuordnung bleibt erkennbar. Filial-, Adress- und Standortverwaltung folgt in 6.6; der geplante Ort ist kein Nachweis des tatsächlichen Einkaufsorts.
- Sechs bestehende Programmdateien geändert, eine neue Vorlage. Keine Migration und keine zusätzlichen Abhängigkeiten. Alle drei Bedienungsabläufe über echte lokale Flask-Routen in isolierter Kopie getestet; Kaufzuordnung als synthetische Testfixture.

Die isolierte Anwendungsausführung bestätigte 319 Regressionskontrollen und 150 Kontrollen der automatisierten Bedienungssimulation (3/3 Abläufe). Gezählt werden technische Einzelkontrollen, nicht unabhängige Testfälle. Die Wiederholungsprüfungen der Vorphasen bleiben getrennt von neuen Funktionsprüfungen. Die Gesamtzahl einschließlich Vor-, Übernahme- und Dokumentationsprüfungen steht im JSON-Prüfbericht. Die visuelle Browserprüfung und JavaScript-Bedienprüfung bleiben für Phase 6.5.10 offen. Keine Produktivfreigabe. Kein Git-Commit/Push; Sicherung in Phase 6.5.13. Zusatzkosten 0,00 EUR. Offizielle Abschlussfreigabe der Phase 6.5.8 ausstehend.

Nachweis: [TESTABSCHLUSSBERICHT_6.5.8.md](TESTABSCHLUSSBERICHT_6.5.8.md). Nach Freigabe folgt Phase 6.5.9 – Benutzerzuordnung und Zugriff.


## 28. Phase 6.5.9 – Benutzerzuordnung und Zugriff

Phase 6.5.8 offiziell freigegeben. Anforderungen und Design 6.5.9 freigegeben. 469 Regressionskontrollen und 94 neue technische Simulationskontrollen bestanden (3/3 Abläufe: Hinzufügen, Rollenänderung, Entzug/Reaktivierung). Keine manuellen oder visuellen Browserprüfungen. Keine Produktivfreigabe. Kein Git-Commit/Push. 0,00 EUR. Offizielle Abschlussfreigabe 6.5.9 ausstehend.

Aktive Mitglieder sehen Namen und Rollen, nur Administratoren sehen E-Mail-Adressen und inaktive Mitgliedschaften. Hinzufügen per registrierter aktiver E-Mail-Adresse nach Einverständnis, ohne automatischen Versand oder Einladungstoken; neue Mitgliedschaft immer als Mitglied. Keine Selbständerung. Reaktivierung ausschließlich als Mitglied, keine automatische Wiederherstellung von Adminrechten. Änderungen atomar mit BEGIN IMMEDIATE, erneuter Adminprüfung und Schutz des letzten aktiven Administrators. Zustandsvergleich schützt vor abweichenden Formularzuständen, nicht vor zwischenzeitlicher Änderung mit Rückkehr zum gleichen Zustand. Keine Löschung historischer Mitgliedschaften oder Kaufdaten. Keine Migration. Visuelle Prüfung in 6.5.10; GitHub-Sicherung in 6.5.13.


## 29. Phase 6.5.10 – UI-Optimierung

Phase 6.5.9 offiziell freigegeben. Anforderungen 6.5.10 freigegeben. 563 HTTP-Regressionskontrollen bestanden. Drei bisherige Bedienungsabläufe erneut simuliert. Visuelle Browserprüfung und offizielle Abschlussfreigabe ausstehend. Keine Produktivfreigabe. Kein Git-Commit/Push. 0,00 EUR.

CSS-Ergänzung für responsive Formulare, Touch-Flächen, Fokus, Platzhalter, Fortschritt, reduzierte Bewegung und Systemkontrast. Alle HTML- und JavaScript-Dateien unverändert. Keine Änderung der Geschäftslogik oder Datenbank. Keine vollständige Barrierefreiheits- oder Performance-Zertifizierung.


### Phase 6.5.10 – Visueller Abschluss (15.12.2026)

959 automatisierte Kontrollen bestanden. Neun visuelle Pruefbereiche anhand von Screenshots und Nutzerbestaetigung abgeschlossen: Startseite Desktop/mobil, Anmeldung, Registrierung, Benutzerbereich, Haushalt/Mitglieder, Listen/Artikel, Tablet und Tastatur. Ein Artikel abgehakt (20 Prozent), Milchmenge von 2 auf 4 Liter gespeichert, Fokus sichtbar. Zwei veraltete Hinweisbereiche korrigiert (Startseite und Haushalt). Testserver beendet, Port 5001 nicht erreichbar, keine UI-Testordner im temporaeren Verzeichnis, Originaldatenbank SHA-256 unveraendert, Integritaet und Fremdschluessel OK, Fachtabellen leer. Keine vollstaendige Barrierefreiheits- oder Produktivfreigabe. Offizielle Abschlussfreigabe ausstehend. Zusatzkosten 0,00 EUR.


## 30. Phase 6.5.11 – Funktions- und Sicherheitstests

Phase 6.5.10 offiziell freigegeben. Anforderungen 6.5.11 freigegeben. 469 Regressionskontrollen, 94 Kontrollen der Mitgliedersimulation und 31 zusätzliche Sitzungskontrollen bestanden. Drei zusammenhängende Bedienungsabläufe erneut ausgeführt. Keine Programmänderung, keine Produktivfreigabe. Kein Git-Commit/Push. 0,00 EUR. Offizielle Abschlussfreigabe ausstehend.

Isolierte Flask-HTTP-Prüfungen mit echten Anmeldungen und CSRF, Rollen und Haushaltsgrenzen, Mengen und Einkaufsstatus, veralteten Formularversionen, Kaufreferenzen, Integrität und Fremdschlüsseln. Zusätzliche Prüfung von Sitzungsablauf, Logout und Cache. Keine neue visuelle Prüfung, kein vollständiger Penetrationstest, keine echte parallele Lastprüfung, keine HTTPS- oder Barrierefreiheitszertifizierung.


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

Die Migration 66a7be900001 wurde laut Aktivierungsprotokoll erfolgreich angewendet. Der Abschlusslauf greift nicht auf die Originaldatenbank zu. Für 6.6.13 gilt der Remote-Abgleich im Terminal als Nachweis.

### Messbericht 6.6.11

```text
6.6.11 | 134 HTTP-Prüfungen OK | Layoutmessung | Sichtprüfung separat
Geschäfte · 360 px · OK
Geschäfte · 768 px · OK
Geschäfte · 1366 px · OK
Neues Geschäft · 360 px · OK
Neues Geschäft · 768 px · OK
Neues Geschäft · 1366 px · OK
Filiale bearbeiten · 360 px · OK
Filiale bearbeiten · 768 px · OK
Filiale bearbeiten · 1366 px · OK
Teilkauf · 360 px · OK
Teilkauf · 768 px · OK
Teilkauf · 1366 px · OK
Liste mit zwei Einkaufsorten · 360 px · OK
Liste mit zwei Einkaufsorten · 768 px · OK
Liste mit zwei Einkaufsorten · 1366 px · OK
```


## Phase 6.7 - Kassenbons, OCR, Listenabgleich und Archiv

Die Anwendung liest JPG, PNG und PDF lokal ein. Für Bilder und Scans wird Tesseract mit dem Sprachmodell Deutsch benötigt. Unter Windows sucht die App das Modell unter `%LOCALAPPDATA%\Einkaufsliste_Online\tessdata\deu.traineddata`. Der Upload ist auf 10 MiB, fünf PDF-Seiten und 20 Megapixel je Bild begrenzt.

1. Im Haushalt **Kassenbons** öffnen und eine Datei oder ein Foto auswählen.
2. Den erkannten Text und die Beträge mit dem Original vergleichen. **Bon abgleichen** öffnen, Liste und Filiale wählen.
3. Artikel, Mengen, Einheiten und Preise prüfen. Zusatzkäufe kennzeichnen und die Vorschau berechnen. Änderungen erfordern eine neue Vorschau.
4. Übermengen ausdrücklich bestätigen. Erst **Bon verbindlich buchen** aktualisiert die Liste. Eine Stornierung bestätigter Buchungen ist bisher nicht vorgesehen.

### Aufbewahrung nach Variante B

Alle Mitglieder des Haushalts können die Bons im Archiv einsehen. Die Frist beträgt zwölf Kalendermonate ab Upload. Beim ersten regulären Zugriff und danach bei Nutzung etwa stündlich prüft die App den Ablauf. Ohne laufende Anwendung erfolgt die Bereinigung beim nächsten Zugriff. Nach Fehlern versucht die App es bei Nutzung nach fünf Minuten erneut.

Die Bereinigung entfernt die Originaldatei, den OCR-Text, den Bon, seine Positionen, Kaufzuordnungen und zugehörige OCR-Aliasnamen. Sie zieht die gebuchten Mengen von den Listen- und Filialmengen ab. Dadurch können auch ältere Positionen wieder offen sein. Manuelle Mengen, unabhängige Listen und Artikel bleiben bestehen. Externe Sicherungen und separat gespeicherte Downloads sind ausgenommen.

### Entwicklung und Prüfung am 19.12.2026

| Abschnitt | Ergebnis |
|---|---|
| 6.7.1–6.7.3 | Bestand geprüft, deutsche Texterkennung eingerichtet und OCR-Modul eingebunden |
| 6.7.4–6.7.6 | Private Ablage, Upload, Kameraauswahl und Textansicht integriert |
| 6.7.7–6.7.8 | Positionen, Preise, Rabatte und Summenprüfung umgesetzt |
| 6.7.9–6.7.10 | Zuordnung, Korrektur, Zusatzkauf, Teilkauf, Übermenge und Buchung geprüft |
| 6.7.11 | Archiv und Ablauf nach Variante B einschließlich Fehlersimulation geprüft |
| 6.7.12 | Freigegeben. Der Nutzer meldete keine Auffälligkeiten bei der Sichtprüfung. |
| 6.7.13 | Wiederholungsprüfung und Dokumentation. Maßgeblich für die Sicherung ist der abschließende Vergleich von HEAD, origin/main und GitHub. |

Die Prüfung verwendete 44 verifizierte Dateien, SQLite im Arbeitsspeicher, eine simulierte Anmeldung und künstliche Belege. 134 HTTP-Regressionsprüfungen bestanden. Die drei OCR-Musterbeträge wurden korrekt erkannt (PNG 5,99 €, JPEG 3,78 €, PDF-Scan 4,00 €). Geprüft wurden auch fehlende Berechtigungen, Dubletten, Rückabwicklung, gesperrte Dateien, Pfadschutz, Fremdschlüssel und Datenbankintegrität.

Der Browserbericht vom 19.12.2026 enthält 48 unterschiedliche Messungen ohne Hinweis. Die statischen Ansichten umfassen Upload, Listenauswahl, Korrektur, Vorschau, Summenfehler, Übermenge, Bestätigung und Archiv mit jeweils 320, 360, 412, 768, 1366 und 1920 Pixeln.

### Offene Praxistests

Der vollständige Betrieb mit regulärer Anmeldung, die Kamera des Samsung S23 Plus und die Erkennungsqualität echter Supermarktbelege sind gesondert zu prüfen. Die OCR ist regelbasiert und erfordert menschliche Kontrolle. Keine Produktionsfreigabe. Die Sicherung enthält Quellcode und Dokumentation. Datenbank, Belegdateien, Sprachmodelle und lokale Testprotokolle bleiben außerhalb des Commits.


## Phase 6.8 - Preisdaten, Dashboard, Budget und Exporte

Das Dashboard wertet bestätigte EUR-Bons des eigenen Haushalts aus. Zeitraum, Filiale, Kategorie, Artikel, Rabatte und Zusatzkäufe lassen sich eingrenzen. Bei Artikelfiltern entfallen separate Rabatt- und Pfandzeilen.

Haushaltsadministratoren verwalten das monatliche Budget. Die Ampel zeigt unter 70 % Grün, ab 70 % Gelb, ab 90 % Orange und ab 100 % Rot. Dashboardfilter ändern die Budgetberechnung nicht. Bons ohne Einkaufsdatum bleiben dabei außen vor.

Excel mit neun Tabellenblättern benötigt openpyxl. Die Positions-CSV verwendet UTF-8 mit BOM, Semikolon und Dezimalkomma. Heruntergeladene Kopien müssen selbst geschützt und gelöscht werden.

Die Bonbereinigung nach zwölf Kalendermonaten begrenzt die Preishistorie. Sie läuft bei Zugriff oder per Bereinigungsbefehl. Die Budgetdaten bleiben separat in instance/monatsbudget.sqlite3 gespeichert.


### Stand und Freigabe am 19.12.2026

| Abschnitt | Ergebnis |
|---|---|
| 6.8.1–4 | Datenbasis, Kennzahlen, Monatsausgaben, Artikel- und Filialvergleich |
| 6.8.5–7 | Preisverlauf, Einsparpotenzial, Rabatte, Planung, Kategorien und Zusatzkäufe |
| 6.8.8 | Wiederkehrendes Monatsbudget, Berechtigungen und Ampel |
| 6.8.9–11 | Neun Kennzahlenkarten, acht Diagramme, erweiterte Filter, Excel und CSV |
| 6.8.12 | Automatische Prüfungen bestanden, Sichtprüfung und Excel durch Michael Schlicht ohne Auffälligkeiten freigegeben |
| 6.8.13 | Wiederholungstests, Dokumentation und versionierte Sicherung |

### Prüfprotokoll 6.8.12

49 Projektdateien verifiziert, 134 HTTP-Prüfungen im Regressionstest sowie Bon-, OCR-, Rechte- und Exporttests. Simulierte Anmeldung und künstliche Daten. Abbruch- und Dateifehler wurden gezielt ausgelöst.

Der Test über zwölf Monate umfasste 1.000 Bons, 100 Artikel, 15 Kategorien, zehn Filialen, sechs Benutzer und drei Haushalte. 10.250 Positionen einschließlich 250 Rabattzeilen ergaben in Dashboard, Excel und CSV jeweils 65.905,36 EUR. Differenz 0,00 EUR. 20.500 Positionsbeträge geprüft. Fünf Budgetzustände und acht Grenzfälle getestet.

Alle 72 Browsermessungen bestanden. Zwölf Ansichten wurden jeweils bei 320, 360, 412, 768, 1366 und 1920 Pixeln geprüft. Lokale Laufzeiten im Test betrugen 1,728 s für das Dashboard, 11,902 s für Excel und 1,398 s für CSV.

### Grenzen und nächste Prüfungen

Keine Produktionsfreigabe. Für Phase 6.9 bleiben reguläre Anmeldung, Kameratest am Samsung S23 Plus, echte Bons, Sicherheitsprüfung und Wiederherstellung von Hauptdatenbank, Budgetdatenbank und Bondateien offen. Excel-Laufzeit und Fortschrittsanzeige prüfen. Die Git-Sicherung umfasst nur Quelltext und Dokumentation. Der Push ist erst nach Abgleich der Commit-IDs bestätigt.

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
