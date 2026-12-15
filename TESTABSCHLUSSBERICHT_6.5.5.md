# Testabschlussbericht – Phase 6.5.5

**Einkaufsliste Online | Michael Schlicht**\
Prüfstand: 15.12.2026\
Status: technisch bestanden; offizielle Abschlussfreigabe der Phase 6.5.5 ausstehend.

## 1. Ziel und Geltungsbereich

Bestehende Einkaufslisten können bearbeitet, abgeschlossen, archiviert und unter engen Voraussetzungen endgültig gelöscht werden. Die bisherige Anlage, Anzeige, Filterung, Authentifizierung und Haushaltsbindung bleiben erhalten. Die Phase verwendet die vorhandenen SQLite-Tabellen; keine Migration und keine zusätzliche Abhängigkeit.

## 2. Funktionsregeln und Schutz

| Aktion | Administrator | Mitglied | Voraussetzung |
|---|---|---|---|
| Bearbeiten | Ja | Ja | Offen; Name, Datum, Notiz |
| Abschließen | Ja | Ja | Offen; alle Positionen erledigt oder storniert (auch leere Liste) |
| Archivieren | Ja | Ja | Abgeschlossen |
| Endgültig löschen | Ja | Nein | Offen, keine Positionen, kein Abschlusszeitpunkt, ausdrückliche Bestätigung |

Alle Aktionen verlangen eine aktive Mitgliedschaft im betreffenden Haushalt. Fremde Haushalte sind gesperrt. Abgeschlossene und archivierte Listen sind weder bearbeitbar noch löschbar. Wiedereröffnung ist nicht implementiert. Jede vorhandene Einkaufsposition verhindert das Löschen, unabhängig von ihrem Status; keine Kaskadenlöschung von Einkaufs- oder Kaufdaten.

Name maximal 150 Zeichen, Notiz maximal 2000 Zeichen, optionales ISO-Datum. Bestehende Validierungsfunktionen werden weiterverwendet. Ersteller, Listen-ID, Haushalt und Erstellungszeit bleiben beim Bearbeiten erhalten. Beim Abschluss wird die Abschlusszeit gesetzt; Archivierung erhält diese. Änderungen aktualisieren den Aktualisierungszeitpunkt.

## 3. Technische Umsetzung

| Datei | Änderung |
|---|---|
| `services/einkaufslisten_service.py` | Verwaltungsdaten, Rollen-/Statusprüfung, Versionsvergleich, transaktionale Mutationen |
| `routes/einkaufslisten.py` | Geschützte GET-/POST-Verwaltungsrouten, strikte Formularprüfung, Fehlerbehandlung |
| `templates/einkaufsliste_detail.html` | Zustands- und rollenabhängige Aktionen |
| `templates/einkaufsliste_verwalten.html` | Neue Vorlage für Bearbeitung und Löschbestätigung |
| `static/css/style.css` | Ergänzende Gestaltung der Verwaltung |

GET `/einkaufslisten/<id>/verwalten/<aktion>?haushalt_id=...` zeigt nur Bearbeitung oder Löschbestätigung an. POST auf dem entsprechenden Pfad führt eine erlaubte Aktion aus. Aktionen: `bearbeiten`, `abschliessen`, `archivieren`, `loeschen`. Erfolgreiche POST-Anfragen leiten mit HTTP 303 um. Fehlende/ungültige Formulardaten: 400, fehlende Berechtigung: 403, nicht vorhandene Liste: 404, Konflikt: 409, technischer Datenbankfehler: 503. Nicht erlaubte Medienformate: 415. Globaler CSRF-Schutz bleibt aktiv. GET verändert keine Liste.

Der SHA-256-Versionswert basiert auf dem Listendatenobjekt. Der Server vergleicht ihn bei einer Änderung mit der aktuellen Version. Berechtigungen, Status und vorhandene Positionen werden innerhalb einer SQLite-Schreibtransaktion (`BEGIN IMMEDIATE`) erneut geprüft. Dies schützt gegen veraltete Listenformulare und konkurrierende Schreibvorgänge; keine Aussage über vollständige verteilte Nebenläufigkeit oder spätere PostgreSQL-Nutzung.

## 4. Automatisierte Entwicklung und Übernahme

- V1: Prüfprogramm brach beim Zugriff auf das absichtlich nicht dargestellte Versionsfeld einer gesperrten Aktion ab. Keine Übernahme; Originaldateien und Datenbank unverändert. Kein nachgewiesener Anwendungsfehler. Der fehlgeschlagene Durchlauf wird nicht als bestandener Gesamttest gezählt.
- V2: korrigierte Prüfroutine bezieht einen gültigen Versionswert aus dem Bearbeitungsformular und prüft die gesperrte Aktion direkt. Erfolgreicher isolierter Gesamttest, anschließend gesicherte Übernahme.
- Ergebnis: **392 technische Kontrollen**, Exit-Code 0. Vier bestehende Dateien geändert, eine neue Vorlage; 32 Nicht-Zieldateien unverändert. 37 Projektdateien nach Übernahme. Keine Datenbankmigration, keine Änderung der Originaldatenbank.

Geprüfte Fälle (Auszug aus dem V2-Protokoll): echte Anmeldungen dreier Testkonten; Speichern durch ein Haushaltsmitglied und Sichtbarkeit für den Administrator; Ersteller/Identität erhalten; veraltetes Formular 409; ungültige Formulardaten 400; Fremdzugriff 403 bzw. 404; Löschverbot für Mitglieder; unzulässiger Statuswechsel 409; Abschlusszeitpunkt gesetzt und bei Archivierung erhalten; gesperrter Abschluss bei offener Position und erlaubter Abschluss nach Erledigung; Löschbestätigung erforderlich; Löschen einer leeren offenen Liste und anschließendes 404; fremde Liste unverändert; Anlage und Filterung als Regression; Integrität und Fremdschlüssel am Ende. Der isolierte Endbestand des automatischen Tests: vier Listen und erhaltene Position.

## 5. Praktische Browserprüfung

Nutzerbestätigung: drei von drei Bedienungsaufgaben erfolgreich, keine Beanstandungen. Der Browser lief gegen eine ausschließlich an Loopback gebundene isolierte Testumgebung.

| Aufgabe | Erwartung | Ergebnis |
|---|---|---|
| 1 – Gemeinsame Bearbeitung | Mitglied ändert Name, Datum, Notiz | Bestanden |
| 2 – Statuswechsel | Administrator sieht Änderung, schließt ab und archiviert | Bestanden |
| 3 – Löschung und Löschschutz | Leere Liste löschen; Liste mit Position erhalten | Bestanden |

Technischer Soll-Ist-Nachweis: **205 Kontrollen bestanden**. Drei verbleibende Listen, gemeinsame Liste archiviert, leere Liste entfernt, fremde Referenzliste und geschützte Liste unverändert. Name „Gemeinsam geändert“, Datum 24.12.2026, Notiz „Praktischer Test“ exakt bestätigt; Abschlusszeit vorhanden, Ersteller unverändert, Aktualisierungszeit geändert. Übrige Fachtabellen unverändert; Loginzeit der Testbenutzer durfte sich ändern. Integrität OK, keine FK-Verletzungen. Alle 37 Originalprojektdateien und Originaldatenbank unverändert. Testumgebung entfernt. Kein Git-Commit oder Push. Der praktische Abschlussbericht enthält keinen expliziten Exit-Code; seine Erfolgsmarkierung und Soll-Ist-Prüfung liegen vor.

## 6. Kennzahlen und Nachweise

| Kategorie | Wert |
|---|---:|
| Entwicklung/isolierter Test und Übernahme | 392 |
| Technische Browserkontrollen | 205 |
| Summe technischer Kontrollen dieser Phase vor Dokumentation | 597 |
| Praktische Bedienungsaufgaben | 3/3 |
| Beanstandungen laut Nutzer | 0 |
| Zusatzkosten | 0,00 EUR |

Kontrollen sind keine Anzahl unabhängiger Testfälle. Der nicht erfolgreiche V1-Durchlauf wird nicht hinzuaddiert. Die Dokumentationskontrollen werden separat im Abschlussprotokoll der Übernahme ausgewiesen.

Lokale Nachweise (Downloads):

- `Schritt_655_Entwicklung_V2/Pruefbericht_655_20261215_201837_c415f318.json`
- `Pruefbericht_655_Browser_20261215_203644_676e9ef0.json`
- Sicherung der vier geänderten Dateien: `Schritt_655_Entwicklung_V2/Sicherung_655_qlsxqt70/`
- Terminalprotokoll der Entwicklung und des Browserbetriebs vom 15.12.2026 sowie gesonderte Nutzerbestätigung der drei Aufgaben.

Die lokale Dokumentationsübernahme prüft beide JSON-Berichte gegen den erwarteten Stand und die aktuellen Dateiprüfsummen; die Nachweise bleiben außerhalb des Git-Arbeitsverzeichnisses.

## 7. Freigabe und Grenzen

Phase 6.5.4 wurde vom Projektverantwortlichen am 15.12.2026 ausdrücklich abgeschlossen und freigegeben. Die Entwicklung und praktische Prüfung der Phase 6.5.5 sind technisch bestanden. Die abschließende Nutzerfreigabe der Phase 6.5.5 steht noch aus. Keine Produktivfreigabe, keine Sicherheitszertifizierung. Die bekannten Restaufgaben bleiben: echte HTTPS-/TLS-Bereitstellung, weitere Browser, physische Mobilgeräte, vollständige Barrierefreiheitsprüfung, erweiterte Sicherheits- und Wiederherstellungstests. Neue Artikelverwaltung, Mengen und Kaufzuordnungen sind Gegenstand nachfolgender Phasen. Der Schutz der Listenpositionen muss bei späteren Änderungen erneut geprüft werden. Keine Wiedereröffnung; endgültiges Löschen nur nach den festgelegten Schutzregeln. GitHub-Sicherung planmäßig in Phase 6.5.13, nicht Bestandteil dieses Pakets.
