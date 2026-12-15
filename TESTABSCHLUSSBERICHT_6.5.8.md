# Testabschlussbericht – Phase 6.5.8

**Einkaufsliste Online | Michael Schlicht**\
Stand 15.12.2026

## 1. Auftrag und Freigabe

Phase 6.5.7 offiziell freigegeben; Anforderungen und Design 6.5.8 freigegeben. Das gemeinsame Paket umfasst Programmierung, isolierte Anwendungstests, automatisierte Bedienungssimulation und Dokumentation. Offizielle Abschlussfreigabe 6.5.8 bleibt ausdrücklich ausstehend.

## 2. Umfang und Entscheidungen

- Positive Dezimalmengen mit bis zu drei Nachkommastellen; 0 für manuell offenen Zustand zulässig. Keine negativen Werte oder automatischen Einheitenumrechnungen. Gekaufte Gesamtmenge ersetzt den bisherigen manuellen Wert; Mehrkauf zulässig. Abhaken setzt geplante Menge; Korrektur ohne Kaufzuordnung in offenen Listen möglich. Storno nur ohne gekaufte Menge. Keine endgültige Löschung stornierter Positionen. Manuelle Eingaben sind noch kein Kassenbon-Nachweis.
- Fortschritt = (erledigte + stornierte Positionen) / alle Positionen, ganzzahlig abgerundet. Bei leerer Liste 0 %. Storno wird nicht als Kauf gezählt. Filter ändern Fortschrittsbasis nicht. Vorhandener Abschlussschutz bleibt erhalten.
- Haushaltsbezogene Auswahl aktiver Geschäfte, optionale Namensanlage ausschließlich durch Administrator, Unicode-normalisierte Duplikatprüfung, Fremdbezug gesperrt. Keine vollständige Geschäftsverwaltung (Phase 6.6). Kein tatsächlicher Einkaufsort erfasst.
- Transaktion BEGIN IMMEDIATE mit Berechtigungs-, Zustands-, Versions- und Kaufzuordnungsprüfung; globale CSRF-Prüfung, strikte Formularfelder, POST für Änderungen. Keine Migration.

## 3. Geänderte Programmdateien

- `routes/einkaufslisten.py` – erweitert
- `routes/stammdaten.py` – erweitert
- `services/einkaufslisten_service.py` – erweitert
- `services/stammdaten_service.py` – erweitert
- `static/css/style.css` – erweitert
- `templates/einkaufsliste_detail.html` – erweitert
- `templates/position_einkauf.html` – neu

## 4. Nachweise der isolierten Prüfung

| Prüfgruppe | Bestandene technische Kontrollen |
|---|---:|
| Regression einschließlich vorhandener Mengen-/Stammdaten-/Listen-/Zugriffsfunktionen | 319 |
| Phase 6.5.8 HTTP-Bedienungssimulation und Negativprüfungen | 150 |
| Summe isolierter HTTP- und Datenbankkontrollen | 469 |

Die vorherigen Prüfungen werden wiederholt, nicht als neue unabhängige Testfälle gezählt. Drei zusammenhängende simulierte Abläufe:

1. Zwei Positionen auf neuer Liste anlegen, Geschäft durch Administrator anlegen, Mitglied erfasst Teilkauf, Restmenge und Statusfilter korrekt; Abschluss bei Restmenge blockiert.
2. Abhaken durch Mitglied, Fortschritt 50 %, Mehrkauf und manuelle Korrektur, erneutes Abhaken; Abschlusszeit und Benutzer korrekt.
3. Zweite Position stornieren, Fortschritt 100 %, Wiederöffnung/Storno, synthetische Kaufzuordnung schützt erste Position, Abschluss und Archivierung; keine nachträgliche Änderung geschlossener Listen.

Zusätzliche Negativprüfungen: falsche Mengen, CSRF, Mehrfachfelder, veraltete Formulare, fremde Listen/Geschäfte, inaktive Geschäfte, fehlende Administratorrolle, Duplikat, unzulässige Statusfilter. Referenzen bleiben unverändert. Datenbank-Sollbestand aller 13 Tabellen, Integrität, Fremdschlüssel und Alembic-Revision geprüft. Echte Flask-Anmeldung/HTTP-Formulare per test_client, kein Server und keine Browserinteraktion. Kassenbon und Zuordnung sind synthetische Testdaten, keine produktive OCR-Prüfung.

## 5. Übernahme und Dokumentation

47 Ausgangsdateien; sechs Programmdateien und zwei Dokumente erweitert, eine Vorlage und dieser Bericht neu. Erwartet: 49 Projektdateien, 39 Nicht-Zieldateien unverändert. Alle Zieldateien und Originaldatenbank werden nach Übernahme gegen Prüfsummen kontrolliert. Ursprüngliche Dokumente bleiben bytegenau als Präfix erhalten. Sicherung außerhalb des Projekts; kontrollierte Rücknahme bei abgefangenen Übernahmefehlern. Exakter Umfang und Kontrollliste: `Pruefbericht_658_Gesamt_20261215_212048_553e615e.json` im Paketordner. Der Bericht wird nur bei erfolgreicher Gesamtübernahme gespeichert. Originaldatenbank unverändert; Testkopie entfernt. Kein Commit/Push. 0,00 EUR Zusatzkosten.

## 6. Einschränkungen und Freigabe

Die isolierte Anwendungsausführung bestätigte 319 Regressionskontrollen und 150 Kontrollen der automatisierten Bedienungssimulation (3/3 Abläufe). Gezählt werden technische Einzelkontrollen, nicht unabhängige Testfälle. Die Wiederholungsprüfungen der Vorphasen bleiben getrennt von neuen Funktionsprüfungen. Die Gesamtzahl einschließlich Vor-, Übernahme- und Dokumentationsprüfungen steht im JSON-Prüfbericht. Die visuelle Browserprüfung und JavaScript-Bedienprüfung bleiben für Phase 6.5.10 offen. Keine Produktivfreigabe. Kein Git-Commit/Push; Sicherung in Phase 6.5.13. Zusatzkosten 0,00 EUR. Offizielle Abschlussfreigabe der Phase 6.5.8 ausstehend.

Visuelle Prüfung, physische Mobilgeräte, vollständige Barrierefreiheit, HTTPS/Produktivbetrieb und umfassende Sicherheitstests bleiben separat offen. Kein Anspruch auf vollständige Sicherheits- oder Datenschutz-Zertifizierung. Die bereits dokumentierten Einschränkungen gelten weiter. Offizielle Freigabe durch den Projektverantwortlichen erforderlich.
