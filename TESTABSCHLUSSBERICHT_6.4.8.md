# Testabschlussbericht - Einkaufsliste Online

## Phase 6.4.8 - Funktions- und Sicherheitstests

---

## 1. Allgemeine Projektinformationen

| Merkmal | Information |
|---|---|
| Projekt | Einkaufsliste Online |
| Projektverantwortlicher | Michael Schlicht |
| Dokumentationsstand | 12.12.2026 |
| Projektphase | 6.4.8 |
| Arbeitsschritt | 6.4.8.11 - Abschlussdokumentation |
| Entwicklungsumgebung | Visual Studio Code |
| Betriebssystem | Windows 11 |
| Programmiersprache | Python 3.13.17 |
| Webframework | Flask 3.1.3 |
| Datenbank | SQLite |
| Datenbankmigration | Alembic / Flask-Migrate |
| Versionsverwaltung | Git und GitHub |
| Git-Branch | main |
| Dokumentenstatus | Freigegeben mit Einschraenkungen |
| Zusaetzliche Entwicklungskosten | 0,00 EUR |

### 1.1 Gepruefter Entwicklungsstand

Der Funktions- und Sicherheitstest bezieht sich auf
folgenden Entwicklungscommit:

`84b133629ec967aa6a0907633c0fe4bca07d20cc`

Der Anwendungscode wurde waehrend der Testphase
nicht veraendert.

Die Originaldatenbank wurde nicht veraendert.

Die Dokumentation dieser Testphase wurde separat
erstellt und am 12.12.2026 freigegeben.
Die anschliessende Versionierung steht noch aus.

---

## 2. Zielsetzung

Ziel der Phase 6.4.8 ist die systematische Pruefung
der implementierten Benutzerverwaltung und
der zugehoerigen Sicherheitsfunktionen.

Die Pruefung umfasst insbesondere:

- Benutzerregistrierung
- Eingabevalidierung
- Passwortverarbeitung
- Authentifizierung
- Anmeldung und Abmeldung
- Zugriffsschutz
- Sitzungsverwaltung
- CSRF-Schutz
- Schutz vor manipulierten Eingaben
- Responsive Benutzeroberflaeche
- Browsernavigation
- Datenbankintegritaet
- Technische Datenschutzmassnahmen
- Vollstaendige Benutzerablaeufe

Die Testphase stellt keine Produktionsfreigabe
oder vollstaendige Sicherheitszertifizierung dar.

---

## 3. Pruefstrategie und Testumgebung

### 3.1 Automatisierte Pruefungen

Die automatisierten Funktionstests wurden mit
Python unittest und dem Flask-Testclient ausgefuehrt.

Die Pruefungen verwenden die vorhandenen
Anwendungsrouten und Sicherheitsmechanismen.

Die CSRF-Pruefung blieb aktiviert.

Fuer schreibende Funktionstests wurden separate,
temporaere SQLite-Testdatenbanken verwendet.

Die Testdatenbanken wurden mit ausschliesslich
fiktiven Benutzerkonten befuellt.

Vor Testbeginn wurde die Trennung von Test- und
Originaldatenbank ueberprueft.

### 3.2 Praktische Browserpruefungen

Die praktischen Browserpruefungen wurden in
Microsoft Edge durch den Projektverantwortlichen
durchgefuehrt und bestaetigt.

Hierfuer wurde ein isolierter Browser-Testserver
mit separater Testdatenbank verwendet.

Der Debug-Modus war deaktiviert.

Die Server waren ausschliesslich ueber
die lokale Loopback-Adresse erreichbar.

Desktop-, Tablet- und Smartphone-Darstellungen
wurden mittels Browser-Geraetesimulation getestet.

Google Chrome und Mozilla Firefox wurden
auf Wunsch des Projektverantwortlichen
zurueckgestellt.

### 3.3 Lesende Datenbankpruefungen

Die Originaldatenbank wurde fuer die
abschliessenden Datenbankpruefungen
ausschliesslich lesend geoeffnet.

Die Datenbankintegritaet und der SHA-256-Pruefwert
wurden vor beziehungsweise nach den relevanten
Pruefungen kontrolliert.

---

## 4. Gesamtergebnis des Pruefplans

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

### 4.1 Qualitaetskennzahlen

| Kennzahl | Ergebnis |
|---|---:|
| Regulaere geplante Testfaelle | 94 |
| Erfolgreiche regulaere Testfaelle | 92 |
| Erfolgreiche automatisierte Testfaelle | 83 |
| Erfolgreiche praktische Browserpruefungen | 9 |
| Zurueckgestellte Browserpruefungen | 2 |
| Pruefplanerfuellung | 97,9 % |
| Erfolgsquote der regulaeren finalen Testauswertungen | 100 % |
| Zusaetzliche technische Abschlusskontrollen | 14 von 14 |
| Kumulative erfolgreiche Projektpruefungen | 263 |
| Zusaetzliche Kosten | 0,00 EUR |

Die kumulative Kennzahl von 263 enthaelt
fruehere Projektpruefungen und Wiederholungspruefungen.

Sie entspricht nicht der Anzahl unterschiedlicher
regulaerer Testfaelle dieser Phase.

Die 14 zusaetzlichen technischen Abschlusskontrollen
werden separat gefuehrt und nicht erneut addiert.

Die Erfolgsquote bezieht sich auf die finalen
Auswertungen und nicht auf saemtliche Erstlaeufe.

Zurueckgestellte Pruefungen werden nicht
als bestanden gewertet.

DB-09 meldet einen erfolgreichen Teststatus,
obwohl keine Logdateien zur Inhaltspruefung
vorhanden waren.

---

## 5. Registrierung und Eingabevalidierung

### 5.1 Pruefergebnis

- Geplante Testfaelle: 15
- Bestandene Testfaelle: 15
- Testerfolgsquote: 100 %
- Laufzeit: 1,699 Sekunden
- Exit-Code: 0

### 5.2 Gepruefte Funktionen

- Aufruf der Registrierungsseite
- Erfolgreiche Registrierung
- Bereinigung von Leerzeichen bei Benutzerdaten
- Normalisierung von E-Mail-Adressen
- Ablehnung leerer Formulare
- Pruefung erforderlicher Eingaben
- Ablehnung ungueltiger E-Mail-Adressen
- Ablehnung bereits registrierter E-Mail-Adressen
- Beruecksichtigung der Gross- und Kleinschreibung
- Fehlende Passwortfelder
- Abweichende Passwortwiederholung
- Maximale Eingabelaengen
- Verarbeitung von Unicode-Zeichen
- Datenbankkontrolle nach fehlerhaften Eingaben

### 5.3 Ergebnis

Die Registrierungsfunktionen und serverseitigen
Eingabevalidierungen wurden in den vorgesehenen
Tests erfolgreich geprueft.

Die Freigabe fuer diesen Arbeitsschritt wurde erteilt.

---

## 6. Passwortschutz und Hashverfahren

### 6.1 Pruefergebnis

- Geplante Testfaelle: 10
- Bestandene Testfaelle: 10
- Testerfolgsquote: 100 %
- Laufzeit: 3,415 Sekunden
- Exit-Code: 0

### 6.2 Gepruefte Funktionen

- Ablehnung von Passwoertern mit 11 Zeichen
- Annahme von Passwoertern mit 12 Zeichen
- Annahme von Passwoertern mit 128 Zeichen
- Ablehnung von Passwoertern mit 129 Zeichen
- Pruefung der Passwortwiederholung
- Verarbeitung von Unicode und Emojis
- Speicherung eines Passwort-Hashes
- Unterschiedliche Hashes durch individuelle Salts
- Ablehnung falscher Passwoerter
- Unveraenderte Verarbeitung von Leerzeichen

### 6.3 Technisches Ergebnis

Das verwendete Passwort-Hashverfahren wurde
als scrypt mit folgenden Parametern identifiziert:

- N: 32768
- r: 8
- p: 1
- Salt-Laenge im beobachteten Hash: 16 Zeichen

Die Testpasswoerter wurden in den untersuchten
Benutzerdatensaetzen nicht im Klartext gespeichert.

Eine gesonderte Bewertung der Hashparameter
fuer den spaeteren Produktivbetrieb bleibt erforderlich.

Die Freigabe fuer diesen Arbeitsschritt wurde erteilt.

---

## 7. Anmeldung und Abmeldung

### 7.1 Pruefergebnis

- Geplante Testfaelle: 12
- Bestandene Testfaelle im finalen Lauf: 12
- Testerfolgsquote im finalen Lauf: 100 %
- Laufzeit: 4,416 Sekunden
- Exit-Code: 0

### 7.2 Gepruefte Funktionen

- Aufruf der Anmeldeseite
- Anmeldung mit gueltigen Zugangsdaten
- Ablehnung falscher Passwoerter
- Ablehnung unbekannter E-Mail-Adressen
- Ablehnung leerer Formulare
- Ablehnung inaktiver Benutzerkonten
- Anmeldung mit normalisierter E-Mail-Adresse
- Aktualisierung des letzten Anmeldezeitpunkts
- Abmeldung mittels POST
- Ablehnung der Abmeldung mittels GET
- Zugriffsschutz nach der Abmeldung
- Erneute Anmeldung nach erfolgter Abmeldung

### 7.3 Abweichung im Erstlauf

Im ersten automatisierten Testlauf wurde
eine Hilfsmethode unbeabsichtigt als
zusaetzlicher Testfall erkannt.

Dadurch wurden 13 statt 12 Testfaelle ausgefuehrt
und ein zusaetzlicher Testbenutzer angelegt.

Die Testfallanzahl entsprach nicht dem Pruefplan.

Die Hilfsmethode wurde umbenannt.

Der korrigierte Testlauf enthielt exakt
12 Testfaelle und neun erwartete Testbenutzer.

Alle 12 vorgesehenen Testfaelle wurden bestanden.

Eine Aenderung am Anwendungscode war nicht erforderlich.

Die Freigabe fuer diesen Arbeitsschritt wurde erteilt.

---

## 8. Zugriffsschutz und Sitzungsverwaltung

### 8.1 Pruefergebnis

- Geplante Testfaelle: 12
- Bestandene Testfaelle: 12
- Testerfolgsquote: 100 %
- Laufzeit: 4,252 Sekunden
- Exit-Code: 0

### 8.2 Gepruefte Funktionen

- Zugriffsschutz ohne Anmeldung
- Zugriff bei aktiver Anmeldung
- Speicherung erforderlicher Sitzungszeitstempel
- Nicht permanente Benutzersitzung
- Kein Remember-Me-Cookie
- Inaktivitaetsgrenze von 1800 Sekunden
- Maximale Sitzungsdauer von 43200 Sekunden
- Aktualisierung der letzten Benutzeraktivitaet
- Keine Verlaengerung durch statische Ressourcen
- Cookie-Sicherheitsattribute
- Browser-Cache-Schutz

### 8.3 Einschraenkungen

Die Zeitgrenzen wurden durch manipulierte
Zeitstempel innerhalb isolierter Testsitzungen
simuliert.

Die exakten Grenzsekunden wurden nicht
als eigenstaendige dynamische Tests ausgefuehrt.

Das Secure-Cookie-Verhalten wurde
in einer simulierten HTTPS-Konfiguration geprueft.

Eine reale TLS-Verbindung war nicht
Bestandteil dieser Pruefung.

Die Freigabe fuer diesen Arbeitsschritt wurde erteilt.

---

## 9. CSRF-Schutz und manipulierte Eingaben

### 9.1 Pruefergebnis

- Geplante Testfaelle: 12
- Bestandene Testfaelle: 12
- Testerfolgsquote: 100 %
- Laufzeit: 3,537 Sekunden
- Exit-Code: 0

### 9.2 Gepruefte Funktionen

- Fehlende CSRF-Token bei Registrierung
- Ungueltige CSRF-Token bei Registrierung
- Fehlende CSRF-Token bei Anmeldung
- Ungueltige CSRF-Token bei Anmeldung
- Fehlende CSRF-Token bei Abmeldung
- Ungueltige CSRF-Token bei Abmeldung
- SQL-aehnliche Eingaben
- Sichere Behandlung von Test-Script-Markern
- HTML-Escaping bei ausgegebenen Benutzerdaten
- Schutz vor externen Weiterleitungszielen
- Ablehnung nicht erlaubter HTTP-Methoden

### 9.3 Einschraenkungen

Die Tests stellen keinen vollstaendigen
Penetrationstest dar.

Weitere Pruefungen von abgelaufenen oder
sitzungsfremden CSRF-Token, Brute-Force-Schutz,
CSP und realen HTTPS-Verbindungen bleiben offen.

Die Freigabe fuer diesen Arbeitsschritt wurde erteilt.

---

## 10. Benutzeroberflaeche und Browserkompatibilitaet

### 10.1 Einzelpruefungen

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

### 10.2 Responsive Benutzeroberflaeche

| Geraetesimulation | Aufloesung | Ergebnis |
|---|---|---|
| Desktop | 1920 x 1080 | Bestanden |
| Notebook | 1366 x 768 | Bestanden |
| Tablet Hochformat | 768 x 1024 | Bestanden |
| Tablet Querformat | 1024 x 768 | Bestanden |
| Smartphone | 390 x 844 | Bestanden |
| Kleines Smartphone | 320 x 568 | Bestanden |

Die vier betrachteten Seiten waren:

- Startseite
- Anmeldeseite
- Registrierungsseite
- Geschuetzter Benutzerbereich

Die Ergebnisse beziehen sich auf die
Geraetesimulation in Microsoft Edge.

### 10.3 Praktische Pruefergebnisse

- UI-05: 8 von 8 Einzelkriterien bestanden
- UI-08: 10 von 10 Einzelkriterien bestanden
- UI-09: 10 von 10 Einzelkriterien bestanden
- UI-10: 10 von 10 Einzelkriterien bestanden
- UI-11: 10 von 10 Einzelkriterien bestanden
- UI-12: 10 von 10 Einzelkriterien bestanden
- UI-13: 10 von 10 Einzelkriterien bestanden
- UI-14: 10 von 10 Einzelkriterien bestanden
- UI-15: 10 von 10 Einzelkriterien bestanden

Die 88 bestaetigten praktischen Einzelkriterien
sind in neun regulaeren Browserpruefungen
zusammengefasst.

Sie werden nicht zusaetzlich zum regulaeren
Pruefplan addiert.

### 10.4 Abweichung im automatisierten Erstlauf

Bei der ersten automatisierten UI-Pruefung
wurde JavaScript auch auf der Startseite erwartet.

Die vorhandene Implementierung benoetigt
die Passwortfunktionen jedoch nur auf der
Anmelde- und Registrierungsseite.

Die Testerwartung wurde entsprechend korrigiert.

Der erste Lauf erreichte drei von vier Tests.

Der korrigierte Lauf erreichte vier von vier Tests
in 0,442 Sekunden mit Exit-Code 0.

Der Anwendungscode wurde nicht veraendert.

### 10.5 Bereinigung der Browser-Testumgebungen

Beim Beenden des Browser-Testservers
mittels STRG+C wurde die automatische
Abschlussbereinigung unterbrochen.

Der Vorgang endete mit Exit-Code -1.

Die nachtraegliche technische Kontrolle
ergab 13 von 14 bestandenen Kontrollen.

Zwei temporaere Testverzeichnisse waren
noch vorhanden.

Die gezielte Bereinigung wurde durch
Michael Schlicht ausdruecklich freigegeben.

Vor der Loeschung wurden beide Testdatenbanken
auf Integritaet und Fremdschluesselverletzungen
geprueft.

Beide Testdatenbanken enthielten jeweils
einen fiktiven Testbenutzer und keine
sonstigen fachlichen Datensaetze.

Beide Testverzeichnisse wurden erfolgreich entfernt.

Die wiederholte technische Abschlusskontrolle
ergab 14 von 14 bestandene Kontrollen.

Der abschliessende Exit-Code lautete 0.

Die Originaldatenbank blieb unveraendert.

### 10.6 Freigabe und Einschraenkungen

- Regulaere UI-Pruefungen: 13 von 15 bestanden
- Zurueckgestellte Browserpruefungen: 2
- Pruefplanerfuellung: 86,7 %
- Erfolgsquote finaler durchgefuehrter Tests: 100 %

Die Freigabe wurde unter Beruecksichtigung
der dokumentierten Einschraenkungen erteilt.

---

## 11. Uebergreifender Funktionstest

### 11.1 Pruefergebnis

- Geplante Testfaelle: 8
- Bestandene Testfaelle: 8
- Testerfolgsquote: 100 %
- Laufzeit: 6,399 Sekunden
- Fehler: 0
- Fehlgeschlagene Testfaelle: 0
- Uebersprungene Testfaelle: 0
- Exit-Code: 0

### 11.2 Einzelpruefungen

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

### 11.3 Testdaten

- Erwartete Testtabellen: 12
- Fiktive Testbenutzer: 9
- Sonstige fachliche Testdaten: 0
- Datenbankintegritaet: OK
- Fremdschluesselverletzungen: 0
- Temporaeres Testverzeichnis: entfernt
- Originaldatenbank: unveraendert

Die E2E-Pruefungen erfolgten auf Anwendungsebene
mit dem Flask-Testclient und nicht in einem
vollstaendig automatisierten echten Browser.

Die Freigabe fuer diesen Arbeitsschritt wurde erteilt.

---

## 12. Datenbank- und Datenschutzkontrolle

### 12.1 Pruefergebnis

- Geplante Testfaelle: 10
- Erfolgreiche Testauswertungen: 10
- Laufzeit: 0,175 Sekunden
- Fehler: 0
- Fehlgeschlagene Testfaelle: 0
- Uebersprungene Testfaelle laut unittest: 0
- Exit-Code: 0

### 12.2 Einzelpruefungen

| Pruefnummer | Pruefung | Ergebnis |
|---|---|---|
| DB-01 | Originaldatenbank und SHA-256 | Bestanden |
| DB-02 | SQLite-Datenbankintegritaet | Bestanden |
| DB-03 | Fremdschluessel | Bestanden |
| DB-04 | Tabellenstruktur und Migrationsstand | Bestanden |
| DB-05 | Keine fachlichen Testdaten | Bestanden |
| DB-06 | Benutzerdatenbankanforderungen | Bestanden |
| DB-07 | Getrennte Datenspeicherung | Bestanden |
| DB-08 | Sensible Dateitypen im Repository | Bestanden |
| DB-09 | Logdateien auf Testdaten | Bestanden mit Einschraenkung |
| DB-10 | Temporaere Testverzeichnisse | Bestanden |

Bei DB-09 waren keine pruefbaren Logdateien
vorhanden.

Eine Aussage ueber die Datenschutzqualitaet
der aktiven Protokollierung ist daraus
nicht ableitbar.

### 12.3 Technischer Datenbankstatus

| Merkmal | Ergebnis |
|---|---|
| Datenbankdatei | einkaufsliste.db |
| Datenbanktabellen gesamt | 13 |
| Fachliche Tabellen | 12 |
| Fremdschluesseldefinitionen laut Pragma-Auswertung | 24 |
| Fremdschluesselverletzungen | 0 |
| Registrierte Benutzer | 0 |
| Fachliche Datensaetze | 0 |
| Alembic-Versionsdatensaetze | 1 |
| Alembic-Revision | f7c4eff41ea3 |
| Lokale Migrationsdateien | 1 |
| Lokaler Migrations-Head | Uebereinstimmend |
| SQLite-Nebendateien | 0 |
| Verbliebene temporaere Testobjekte | 0 |
| Datenbankintegritaet | OK |

### 12.4 Tabellenbestand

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

### 12.5 Benutzerdatenbankanforderungen

- Benutzer-ID als Primaerschluessel
- E-Mail-Adresse mit NOT NULL und UNIQUE
- Passwort-Hash mit NOT NULL
- Keine Spalte namens passwort oder password
- Originaldatenbank ausserhalb des Git-Repositorys

### 12.6 Repository-Kontrolle

- Gepruefte versionierte Dateien: 26
- Auffaellige Dateinamen: 0

Die Pruefung umfasste ausgewaehlte sensible
Dateinamen und Dateiendungen.

Sie ersetzt keine vollstaendige Geheimnispruefung
der Dateiinhalte oder der gesamten Git-Historie.

Die Freigabe fuer diesen Arbeitsschritt wurde
unter Beruecksichtigung der Einschraenkungen erteilt.

---

## 13. Schutz der Originaldatenbank

Die Originaldatenbank wurde waehrend der
Funktionstests nicht fuer schreibende
Testoperationen verwendet.

Die SHA-256-Vergleiche bestaetigten
den unveraenderten Datenbankstand
an den jeweiligen Kontrollzeitpunkten.

Bestaetigter SHA-256-Pruefwert:

`9f39cd56e286c2271d0ab1fac17c2ee2dc85eb87d2ad6061a368c5cde65b86e2`

Die abschliessende Integritaetspruefung
ergab keine Datenbankfehler.

Die Testdatenbanken wurden entfernt.

---

## 14. Abweichungen und Korrekturmassnahmen

| Abweichung | Korrekturmassnahme | Status |
|---|---|---|
| Zusaetzlicher Testfall beim Authentifizierungs-Erstlauf | Hilfsmethode umbenannt | Behoben |
| Fehlerhafte JavaScript-Erwartung im UI-Erstlauf | Testerwartung angepasst | Behoben |
| Automatische Browser-Testdatenbereinigung unterbrochen | Separate Sicherheitskontrolle | Behoben |
| Zwei verbliebene Browser-Testverzeichnisse | Gezielte freigegebene Bereinigung | Behoben |

Die vorgenannten Abweichungen betrafen
die Testausfuehrung beziehungsweise
die Testumgebung.

Zur Behebung wurden keine Aenderungen
am Anwendungscode vorgenommen.

Fehlerhafte Erstlaeufe werden nicht
aus der Dokumentation entfernt.

---

## 15. Offene Pruefungen und Sicherheitsanforderungen

Fuer den spaeteren Produktivbetrieb bleiben
insbesondere folgende Punkte offen:

- Browserpruefung in Google Chrome
- Browserpruefung in Mozilla Firefox
- Tests auf physischen Smartphones und Tablets
- Vollstaendige Barrierefreiheitspruefung
- Reale HTTPS- und TLS-Pruefungen
- Bewertung der Passwort-Hashparameter
- Weiterfuehrende Session- und Cookie-Sicherheitspruefung
- Pruefung abgelaufener und sitzungsfremder CSRF-Token
- Schutz vor Brute-Force-Angriffen
- Pruefung einer Content Security Policy
- Vollstaendiger Penetrationstest
- Inhaltspruefung aktiver Logdateien
- Vollstaendige Geheimnispruefung der Git-Historie
- Fremdschluesseldurchsetzung bei schreibenden Verbindungen
- Wiederherstellung aus Datensicherungen
- Vollstaendige datenschutzrechtliche Bewertung
- Produktionssicherheitspruefung
- Dauerhafte Speicherung reproduzierbarer Testskripte
- Kontrollierter Beendigungsmechanismus fuer Testserver

Die genannten offenen Anforderungen werden
nicht als bestandene Pruefungen gewertet.

Die aktuelle Phase erteilt keine
Produktionsfreigabe oder DSGVO-Zertifizierung.

---

## 16. Kostenuebersicht

| Kostenposition | Zusatzkosten |
|---|---:|
| Automatisierte Funktionstests | 0,00 EUR |
| Automatisierte Sicherheitstests | 0,00 EUR |
| Praktische Browserpruefungen | 0,00 EUR |
| Datenbankpruefungen | 0,00 EUR |
| Testdatenbereinigung | 0,00 EUR |
| Zusaetzliche Software | 0,00 EUR |
| Zusatzkosten dieser Phase gesamt | 0,00 EUR |

Bestehende Lizenzkosten und persoenlicher
Zeitaufwand sind nicht Bestandteil
dieser Zusatzkostenrechnung.

---

## 17. Freigabestatus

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

### 17.1 Aktueller Projektfortschritt

- Phase 6.4: 8 von 9 Teilphasen freigegeben
- Phase 6.4: 88,9 %
- Phase 6.4.8: 12 von 12 Arbeitsschritten freigegeben
- Phase 6.4.8: 100 %
- Regulaerer Pruefplan: 92 von 94 Testfaellen
- Pruefplanerfuellung: 97,9 %

---

## 18. Testnachweise und Reproduzierbarkeit

Die Pruefnachweise basieren auf den
Terminalausgaben der ausgefuehrten
automatisierten Testskripte sowie den
bestaetigten praktischen Browserpruefungen.

Die automatisierten Testskripte wurden
bisher direkt im Terminal ausgefuehrt.

Sie sind noch nicht vollstaendig als
dauerhaft reproduzierbare Testdateien
im Repository gespeichert.

Dieser Bericht fasst die dokumentierten
Pruefergebnisse zusammen.

Eine vollstaendige Archivierung der
urspruenglichen Testskripte und Rohprotokolle
ist damit noch nicht erfolgt.

---

## 19. Abschlussbewertung

Die durchgefuehrten Funktions- und Sicherheitstests
bestaetigen die vorgesehenen Benutzerablaeufe
innerhalb der untersuchten lokalen Testumgebung.

Die finalen Auswertungen der 92 durchgefuehrten
regulaeren Testfaelle waren erfolgreich.

Zwei Browserpruefungen bleiben zurueckgestellt.

Die Originaldatenbank blieb unveraendert.

Der Anwendungscode blieb unveraendert.

Es wurden keine zusaetzlichen Kosten verursacht.

Die Abschlussdokumentation und die gesamte
Phase 6.4.8 wurden am 12.12.2026 freigegeben.

Die offizielle Phasenfreigabe wurde erteilt.
Die anschliessende GitHub-Sicherung steht noch aus.

---

### 19.1 Offizielles Phasenfreigabeprotokoll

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

Ende des Testabschlussberichts.

---

## 20. Nachtrag - GitHub-Sicherung und Abschluss der Phase 6.4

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
