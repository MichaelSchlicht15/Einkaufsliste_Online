# Testabschlussbericht – Phase 6.5.6

**Einkaufsliste Online | Michael Schlicht**\
Stand: 15.12.2026. Technische Funktionsprüfungen bestanden; offizielle Abschlussfreigabe ausstehend.

## 1. Umfang

Kategorien und Artikel können haushaltsbezogen angelegt, bearbeitet, gesucht, gefiltert, deaktiviert und reaktiviert werden. Aktive Artikel können einer offenen Einkaufsliste hinzugefügt werden. Bestehende Listen- und Authentifizierungsfunktionen bleiben erhalten. Keine Änderung des Datenbankschemas und keine zusätzliche Installation erforderlich.

## 2. Regeln und Grenzen

| Funktion | Regel |
|---|---|
| Anlegen und Bearbeiten | Aktive Mitglieder des jeweiligen Haushalts; deaktivierte Stammdaten zunächst reaktivieren |
| Kategorien | Name, Beschreibung, Symbol und Sortierung 0–9999; Duplikatprüfung |
| Artikel | Name, optionale Kategorie, Marke, Barcode, Standardeinheit, Beschreibung |
| Duplikate | Normalisierte Kategoriebezeichnung bzw. Artikelname und Marke; nichtleerer Barcode innerhalb des Haushalts eindeutig, auch gegenüber inaktiven Datensätzen |
| Deaktivieren/Reaktivieren | Nur Administrator; keine endgültige Stammdatenlöschung |
| Kategorie deaktivieren | Keine aktiven zugeordneten Artikel |
| Artikel reaktivieren | Zugeordnete Kategorie muss aktiv sein |
| Suche/Filter | Name, Marke, Barcode, Beschreibung, Kategorie; aktiv/inaktiv/alle; Kategorienfilter |
| Listenzuordnung | Nur offene Liste, aktiver Artikel und aktive oder keine Kategorie; keine doppelte Artikelposition |
| Standardposition | Geplante Menge 1, gekaufte Menge 0, Standardeinheit des Artikels, Status offen; authentifizierter Ersteller |

Berechtigungs-, Status-, Duplikat- und Versionsprüfung erfolgen serverseitig innerhalb der bestehenden SQLite-Transaktionen. Änderungen erfolgen über geschützte POST-Anfragen mit CSRF-Schutz. Veraltete Formulare werden abgewiesen. Historische Positionen und Kaufbezüge bleiben erhalten; die angezeigte Artikelbezeichnung stammt weiterhin aus den aktuellen Stammdaten, nicht aus einem historischen Namens-Snapshot. Die Einheiten der vorhandenen Positionen bleiben bei Stammdatenänderungen erhalten. Mengenbearbeitung folgt in 6.5.7. Keine EAN-Prüfziffernvalidierung oder externe Barcode-Datenbank zugesichert.

## 3. Programmdateien

Sieben bestehende Dateien geändert: `app.py`, `services/einkaufslisten_service.py`, `static/css/style.css`, `templates/base.html`, `templates/benutzerbereich.html`, `templates/einkaufsliste_detail.html`, `templates/haushalte.html`.

Fünf neue Dateien: `routes/stammdaten.py`, `services/stammdaten_service.py`, `templates/artikel_hinzufuegen.html`, `templates/stammdaten.html`, `templates/stammdaten_formular.html`.

Der Stammdaten-Blueprint stellt die Übersicht, Erstellungs- und Bearbeitungsformulare, Statusaktionen und die Artikelauswahl für Einkaufslisten bereit. Navigation und Benutzerbereich führen zur Stammdatenverwaltung; die Listendetailseite zeigt Positionen und ihre Einheiten an. Bestehender Listenabschluss- und Löschschutz gelten auch bei neu hinzugefügten Positionen.

## 4. Entwicklung und isolierte Prüfung

Gemeldeter erfolgreicher lokaler Lauf: **549 technische Kontrollen**, Exit-Code 0. Vor der Übernahme wurden die neuen Dateien in einer isolierten Projekt-/Datenbankkopie getestet. Danach wurden sieben Dateien gesichert und ersetzt, fünf neu angelegt, 31 Nicht-Zieldateien unverändert belassen. 43 Projektdateien nach Übernahme. Originaldatenbank unverändert; kein Server, kein Commit/Push, Zusatzkosten 0,00 EUR.

Der Prüfumfang des Entwicklungsskripts enthält echte Flask-Anmeldungen und CSRF-Formulare, Validierung und Manipulationsschutz, Duplikatprüfung, Versionskonflikte, Sortierung, Suche/Filter, HTML-Escaping, Haushalts- und Rollenprüfungen, Listenzuordnung, Erhaltung vorhandener Positionen, Deaktivierung und Reaktivierung, Regression von Listenanlage/Abschluss/Archivierung sowie SQLite-Integrität und Fremdschlüssel. Der Abschlusslauf validiert den zugehörigen JSON-Bericht und die 12 übernommenen Dateihashes.

## 5. Automatisierte Bedienungssimulation statt manuellem Browsertest

Auf Wunsch des Projektverantwortlichen wurden die drei geplanten Bedienungsaufgaben mittels Flask-Testclient ausgeführt. Tatsächliche HTTP-Routen, Testanmeldungen, CSRF-Token, Formularwerte, gerenderte HTML-Antworten und SQLite-Soll-Ist-Daten wurden geprüft. Kein realer Browser und kein laufender HTTP-Server; kein visueller oder manueller Bedienungstest.

| Aufgabe | Soll-Ist-Nachweis |
|---|---|
| 1 | Mitglied C erstellt Kategorie Getränke (Sortierung 10) und Mineralwasser mit Testmarke, Barcode 001234, Einheit Flasche |
| 2 | Mitglied C sucht und ändert Artikel zu Mineralwasser fein; fügt ihn der gemeinsamen Liste hinzu; eine Position, Menge 1, gekauft 0, Flasche, offen |
| 3 | Administrator B deaktiviert Artikel und Kategorie; Position bleibt vollständig erhalten; Artikel nicht im aktiven Katalog; Abmeldung |

Ergebnis laut erfolgreichem Simulationslauf: **311 technische Kontrollen, 3/3 simulierte Bedienungsaufgaben, Exit-Code 0**. Zwei Kategorien, zwei Artikel und eine Einkaufsposition im isolierten Endbestand (einschließlich Referenzdaten); beide Einkaufslisten erhalten; fremde Stammdaten und Referenzliste unverändert. Gemeinsame Liste nur hinsichtlich Aktualisierungszeit geändert. Übrige Tabellen unverändert (Loginzeit der Testbenutzer ausgenommen). Integrität und Fremdschlüssel geprüft. Alle 43 Originalprojektdateien und die Originaldatenbank unverändert; Testumgebung entfernt. Kein Git-Commit/Push; 0,00 EUR Zusatzkosten.

## 6. Nachweise und Kennzahlen

| Kategorie | Wert |
|---|---:|
| Entwicklung/isolierter Test und Übernahme | 549 |
| Automatisierte HTTP-Bedienungssimulation | 311 |
| Summe vor Dokumentation | 860 |
| Simulierte Bedienungsaufgaben | 3/3 |
| Manuelle oder visuelle Browserprüfungen in 6.5.6 | Nicht durchgeführt |
| Zusatzkosten | 0,00 EUR |

Die Kontrollen sind keine Anzahl unabhängiger Testfälle. Die Dokumentationskontrollen werden separat im Abschlussprotokoll ausgewiesen. Lokale Nachweise unter Downloads:

- `Schritt_656_Entwicklung/Pruefbericht_656_20261215_205011_2b76c0c8.json`
- `Pruefbericht_656_Simulation_20261215_205644_6ebaae9b.json`
- Sicherung der sieben geänderten Dateien: `Schritt_656_Entwicklung/Sicherung_656_sg3l_88q/`

Die Abschlussübernahme prüft die beiden JSON-Nachweise, deren Kontrollzahlen und den aktuellen Stand aller 43 Dateien anhand des Simulationsberichts. Die Berichte bleiben außerhalb des Git-Arbeitsverzeichnisses.

## 7. Freigabe und verbleibende Prüfungen

Phase 6.5.5 wurde am 15.12.2026 ausdrücklich durch den Projektverantwortlichen abschließend freigegeben. Phase 6.5.6: Anforderungen und Design freigegeben; Entwicklung und Bedienungssimulation bestanden; offizielle Abschlussfreigabe noch ausstehend. Die HTTP-Simulation ersetzt die funktionalen manuellen Abläufe, nicht Browser-Rendering, JavaScript-Interaktion im realen Browser, responsive Darstellung, Tastatur-/Screenreader-Bedienbarkeit oder subjektiven Bedienkomfort. Diese visuellen und praktischen Prüfbereiche bleiben offen und sind spätestens bei der übergreifenden UI- und Qualitätsprüfung erneut einzuplanen. Keine Produktivfreigabe oder Sicherheitszertifizierung. HTTPS/TLS, weitere Browser, physische Mobilgeräte, vollständige Barrierefreiheit, erweiterte Sicherheits- und Wiederherstellungstests bleiben offene Prüfbereiche. GitHub-Sicherung in 6.5.13. Nächster Abschnitt: 6.5.7 – Mengen und Einheiten.
