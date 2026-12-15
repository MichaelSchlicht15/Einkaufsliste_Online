# Testabschlussbericht – Phase 6.5.4

**Projekt:** Einkaufsliste Online\
**Projektverantwortlicher:** Michael Schlicht\
**Entwicklungsabschnitt:** Einkaufslisten erstellen und anzeigen\
**Stand:** 15.12.2026\
**Dokumentstatus:** Abschlussfassung zur lokalen Prüfung und Freigabe\
**Freigabe:** Schritte 1–8 freigegeben; Abschlussfreigabe der Phase 6.5.4 ausstehend. Keine Produktivfreigabe.

## 1. Ziel und Geltungsbereich

Der Entwicklungsabschnitt stellt die Einrichtung eines Haushalts, die berechtigungsgesteuerte Anzeige von Haushalten, das Anlegen von Einkaufslisten sowie deren Übersicht, Statusfilterung und Detailansicht bereit. Er baut auf der bestehenden Benutzerverwaltung auf. Die Artikelverwaltung, die nachträgliche Bearbeitung und Löschung von Einkaufslisten sowie die Änderung des Listenstatus über die Oberfläche gehören nicht zum freigegebenen Funktionsumfang dieses Abschnitts.

Dieser Bericht trennt automatisierte Testfälle, technische Einzelkontrollen, Wiederholungsprüfungen, praktische Benutzerprüfungen und Dokumentationskontrollen. Die Zahlen sind keine Anzahl voneinander unabhängiger Sicherheitsnachweise. Die praktische Bedienung wurde vom Projektverantwortlichen protokolliert; die vorliegenden Serverprotokolle ermöglichen nur einen teilweisen technischen Abgleich.

## 2. Entwicklungsstand

| Schritt | Inhalt | Stand |
|---|---|---|
| 1 | Bestandsaufnahme und Analyse | Freigegeben |
| 2 | Haushaltszuordnung und Zugriffslogik | Freigegeben |
| 3 | Einkaufslisten-Service | Freigegeben |
| 4 | Flask-Routen | Freigegeben |
| 5 | HTML-Formulare und Übersichten | Freigegeben |
| 6 | Navigation und CSS | Freigegeben |
| 7 | Automatisierte Funktions- und Sicherheitsprüfungen | 15.12.2026 freigegeben |
| 8 | Praktische Browserprüfungen | 15.12.2026 freigegeben; Ergänzungsnachweis siehe Abschnitt 9 |
| 9 | Abschlussdokumentation | In Arbeit |

## 3. Technischer Aufbau

Die Anwendung verwendet Flask mit serverseitig gerenderten Jinja-Templates und SQLAlchemy/SQLite. Benutzeranmeldung, CSRF-Schutz und Sitzungsverwaltung bauen auf der Phase 6.4 auf. Die Haushalts- und Einkaufslistenservices bilden die fachliche Logik; die Routen setzen HTTP-Zugriff, Formularverarbeitung und Fehlerbehandlung um. Die Darstellung verwendet das bestehende dunkle Design mit orangefarbenen Akzenten.

| Komponente | Aufgabe |
|---|---|
| `app.py` | Registrierung der neuen Routen; Anwendungsintegration |
| `services/haushalt_service.py` | Haushaltsanlage, Mitgliedschaft, Rollen- und Zugriffsprüfung |
| `services/einkaufslisten_service.py` | Listenanlage, Validierung, Abfrage und Detailzugriff |
| `routes/haushalte.py` | Haushaltsübersicht und Einrichtung |
| `routes/einkaufslisten.py` | Übersicht, Filter, Formular, Anlage und Detailansicht |
| `templates/base.html` | Gemeinsames Layout, Navigation, Meldungen, Abmeldung |
| `templates/benutzerbereich.html` | Verknüpfung der neuen Funktionen |
| `templates/haushalte.html` | Haushaltsübersicht und Einrichtung |
| `templates/einkaufslisten.html` | Listenkarten, Filter und Leerzustände |
| `templates/einkaufsliste_formular.html` | Eingabe von Name, Datum und Notiz |
| `templates/einkaufsliste_detail.html` | Daten, Status, Notiz und Rücknavigation |
| `static/css/style.css` | Responsive Darstellung und Fokusgestaltung |

### 3.1 Fachliche Regeln

- Haushaltszugriff setzt eine aktive Mitgliedschaft und einen aktiven Benutzer sowie Haushalt voraus. Rollen: `administrator`, `mitglied`.
- Die erstmalige Einrichtung erzeugt Haushalt und Administratorzuordnung gemeinsam. Eine wiederholte Einrichtung mit bereits vorhandener aktiver Mitgliedschaft darf keine unbeabsichtigte Duplikation oder Rollenerhöhung verursachen.
- Einkaufslisten gehören einem Haushalt und sind für dessen berechtigte Mitglieder zugänglich. Der Listenname ist erforderlich (maximal 150 Zeichen); Datum und Notiz sind optional. Notizen sind auf 2.000 Zeichen begrenzt. Neue Listen beginnen im Status `offen`.
- Die Übersicht unterstützt `offen`, `abgeschlossen`, `archiviert` und die Anzeige aller Listen. Die Statusänderung selbst ist noch keine Bedienfunktion. Abgeschlossene und archivierte Testlisten wurden als Testdaten vorbereitet.
- Fehlerhafte Eingaben dürfen keine ungültigen fachlichen Datensätze erzeugen. Fremder Haushaltszugriff wird verweigert; eine nicht zum berechtigten Haushalt gehörende Liste darf nicht offengelegt werden.

### 3.2 HTTP-Schnittstellen

| Methode | Pfad | Zweck |
|---|---|---|
| GET | `/haushalte/` | Haushaltsübersicht |
| POST | `/haushalte/einrichten` | Haushalt einrichten |
| GET | `/einkaufslisten/?haushalt_id=…` | Listenübersicht; optionaler Statusfilter |
| GET | `/einkaufslisten/neu?haushalt_id=…` | Erstellungsformular |
| POST | `/einkaufslisten/neu?haushalt_id=…` | Liste speichern |
| GET | `/einkaufslisten/<einkaufsliste_id>?haushalt_id=…` | Listendetail |

Geschützte Routen benötigen eine Anmeldung und fachlich die passende Haushaltsberechtigung. Erfolgreiche Anlage verwendet eine Weiterleitung (Post/Redirect/Get). Ungültige Eingaben und Berechtigungsfehler werden kontrolliert behandelt. Bei gezielt ausgelösten Datenbankfehlern wurden HTTP 503 und Rollback geprüft.

## 4. Automatisierte Prüfungen

| Teilaufgabe | Testfälle bestanden | Einzelkontrollen |
|---|---:|---:|
| 7A – Funktionale HTTP-Tests | 13/13 | 568 |
| 7B – Grenzwerte und Eingaben | 10/10 | 598 |
| 7C – Berechtigungen und Haushaltsisolierung | 12/12 | 639 |
| 7D – Sicherheitsprüfungen | 14/14 | 426 |
| 7E – Datenbank- und Transaktionssicherheit | 12/12 | 383 |
| Summe 7A–7E | 61/61 | 2.614 |
| 7F – Übergeordnete Kontrollen | separat | 460 |
| **Technische Kontrollen Schritt 7 ohne Wiederholungen** | | **3.074** |

### 4.1 Inhaltliche Prüfschwerpunkte

- HTTP-Funktionsabläufe, echte Anmeldung über den Flask-Testclient, Haushalts- und Listenanlage, Übersicht, Filter, Detailansicht, leere Zustände und Rücknavigation.
- Eingabegrenzen, ungültige IDs, Datumswerte, Notizen, Formularstruktur und Fehlerbehandlung.
- Gegenseitige Haushaltsisolierung, Administrator-/Mitgliedsrollen, entzogenes Zugriffsrecht und inaktive Benutzer beziehungsweise Haushalte.
- Fehlende, ungültige, fremde und abgelaufene CSRF-Token; HTML-Escaping und SQL-ähnliche Eingaben; Sitzungssignatur, Sitzungsdauer, Logout und Cache-Schutz.
- Fremdschlüssel auf mehreren Verbindungen, UNIQUE-, CHECK- und NOT-NULL-Bedingungen, atomare Transaktionen und Rollback bei gezielt ausgelösten Fehlern; Wiederaufnahme erfolgreicher Schreibvorgänge nach Fehlern.
- Änderungsschutz: isolierte Testdatenbank, temporäre Projektkopie, Vergleich der Datei- und Datenbankprüfsummen sowie Entfernung der Testdaten.

Die bewusst ausgelösten Datenbankfehler der Transaktionstests sind erwartete Testbedingungen und nicht als fehlgeschlagene Anwendungstests zu zählen. Das Testverfahren ist kein vollständiger Penetrationstest.

### 4.2 Gesamttest 7F

| Paket | Wiederholte Testfälle | Wiederholte Kontrollen | Exit-Code |
|---|---:|---:|---:|
| 6F | 16/16 | 410 | 0 |
| 7A | 13/13 | 568 | 0 |
| 7B | 10/10 | 598 | 0 |
| 7C | 12/12 | 639 | 0 |
| 7D | 14/14 | 426 | 0 |
| 7E | 12/12 | 383 | 0 |
| Gesamt | 77/77 | 3.024 | 0 je Paket |

Weitere 460 übergeordnete Kontrollen bestanden; Gesamtlaufdauer 85,78 Sekunden. Alle 35 Projektdateien und die Originaldatenbank waren unverändert. Die acht archivierten Berichtdateien wurden in 9A erfolgreich abgeglichen. Der Gesamtlauf belegt die Reproduzierbarkeit der vorgesehenen Tests, nicht 77 neue unabhängige Testfälle. Eine weitere separate Wiederholung 7A umfasst 568 Kontrollen.

## 5. Design und Bedienbarkeit

Die Oberfläche verwendet Karten statt der ursprünglich vorgesehenen Desktop-Tabelle. Diese bekannte Designabweichung wurde bei der Freigabe von Schritt 6 berücksichtigt. Die vorgesehenen Layoutgrenzen sind 1 Spalte bis 759 CSS-Pixel, 2 Spalten von 760 bis 1.099 CSS-Pixel und 3 Spalten ab 1.100 CSS-Pixel. Die kompakte Filterdarstellung wechselt zusätzlich an der Grenze 360/361 Pixel.

Die praktischen Prüfungen umfassten Desktop- und Geräteemulation für Tablet und Smartphone, sichtbare Tastaturfokusse, Sprunglink zum Hauptinhalt, Statusbeschriftungen, mehrzeilige Notizen und Browserzoom bis 200 %. Eine vollständige WCAG-Konformität ist damit nicht nachgewiesen.

## 6. Praktische Browserprüfungen (Benutzerprotokolle)

| Prüfgruppe | Kennungen | Gemeldet bestanden | Beanstandungen gemeldet |
|---|---|---:|---:|
| Benutzer A | PB01–PB15 | 15/15 | 0 |
| Benutzer B und C | PB16–PB35 | 20/20 | 0 |
| Responsive Darstellung | PC01–PC24 | 24/24 | 0 |
| Tastaturbedienung und Barrierefreiheit | PD01–PD24 | 24/24 | 0 |
| Browsernavigation, Cache und Sicherheit | PE01–PE20 | 20/20 | 0 |
| **Summe** | | **103/103** | **0** |

Die Ergebnisse wurden vom Projektverantwortlichen im Gespräch einzeln als OK gemeldet. Insbesondere wurden gemeinsamer Listenzugriff, Statusfilter, Fremdzugriffsschutz, Tastaturbedienung, Neuladen und Zurück-/Vorwärtsnavigation nach Abmeldung sowie ausgewählte HTTP-Header und Cookie-Eigenschaften geprüft. Diese Selbstauskunft wird von der nachfolgenden technischen Bestandsprüfung unterschieden. Sie ist nicht als vollständiger unabhängiger Mitschnitt aller Browseraktionen zu verstehen.

## 7. Technische Browserumgebung und Bereinigung

Die isolierte Browserumgebung wurde lokal auf der Loopback-Adresse gestartet. Die Projektkopie und Testdatenbank wurden getrennt von den Originaldaten gehalten. Der übermittelte Starterbericht bestätigt 161 Vorbereitungskontrollen und insgesamt 207 technische Kontrollen, somit 46 Kontrollen nach der Vorbereitung. Die protokollierte Bereinigung entfernte den temporären Ordner und ließ sämtliche 35 Originaldateien sowie die Originaldatenbank unverändert. Datenbankintegrität und Fremdschlüsselprüfung waren erfolgreich.

Der Start erfolgte mit drei fiktiven Benutzern, einem Haushalt, zwei Mitgliedschaften und vier vorbereiteten Listen. Die isolierte HTTP-Umgebung verwendet bewusst kein produktives Secure-Cookie. Testzugangsdaten werden nicht in die Dokumentation übernommen.

## 8. Bestandsaufnahme 9A

Am 15.12.2026 wurden 151 technische Kontrollen erfolgreich durchgeführt (Exit-Code 0). Das Programm prüfte ausschließlich lesend:

- 35 Projektdateien, 13 bekannte Quellcode-/CSS-/JS-Prüfsummen und drei bestehende Dokumentationsprüfsummen;
- alle acht archivierten Prüfberichte 7F, Paket-Sollwerte, Status und Exit-Codes sowie Kontrollzahlen;
- die Originaldatenbank: 13 Tabellen, ein Alembic-Versionsdatensatz, keine fachlichen Datensätze, keine Fremdschlüsselverletzungen, Integrität OK, unveränderte SHA-256-Prüfsumme, keine SQLite-Nebendateien;
- keine Browser-Testordner mit dem bekannten Präfix im aktuellen Temp-Verzeichnis;
- Branch `main`, unveränderte lokale HEAD- und origin/main-Referenzen, leeres Staging, 12 erwartete Git-Einträge und bestandene Formatierungsprüfung.

Die Meldung in 9A, das ursprüngliche 8F-Protokoll liege noch nicht vor, spiegelt den Kenntnisstand des Programms wider. Dasselbe übermittelte Terminalprotokoll enthält jedoch den ursprünglichen Starterabschluss (siehe Abschnitt 7 und 9). Die Angaben werden deshalb anhand der Originalausgabe aktualisiert und nicht als neuer separater Testlauf gezählt.

### 8.1 Originaldatenbank

Revision: `f7c4eff41ea3`. SHA-256: `9f39cd56e286c2271d0ab1fac17c2ee2dc85eb87d2ad6061a368c5cde65b86e2` (vorher dokumentierter Sollwert; 9A meldet Übereinstimmung). Kein neuer Datenbankbestand wurde durch die Dokumentationsprüfung erzeugt.

### 8.2 Git-Stand

27 versionierte Dateien und 8 neue, noch unversionierte Entwicklungsdateien ergeben 35 Projektdateien. Vier bestehende Dateien sind im Rahmen der Phase absichtlich geändert. Der letzte zuvor dokumentierte Commit der Phase 6.4 ist `73f5422f68d6489cd17526dcabffe896abb84913`; 9A bestätigt den erwarteten HEAD und die lokale Remote-Tracking-Referenz. Das ist keine neue Online-Abfrage des GitHub-Servers. Keine neue GitHub-Sicherung in diesem Abschnitt. Die geplante Sicherung bleibt Phase 6.5.13 vorbehalten.

## 9. Nachweisabweichung und erfolgreiche Ergänzungsprüfung

| Merkmal | Soll | Erster Browserlauf | Wiederholung 8W | HTTP-Ergänzung 8W2 |
|---|---:|---:|---:|---:|
| Benutzer | 3 | 3 | 3 | 3 |
| Haushalte | 2 | 2 | 2 | 2 |
| Mitgliedschaften | 3 | 3 | 3 | 3 |
| Einkaufslisten | 6 | 5 | 6 | 6 |

Der erste Browserlauf endet nach der Anlage durch A um 07:38:12 und der Übersichtsabfrage um 07:39:25 am 15.12.2026. Die gemeldete gemeinsame Listenanlage durch C ist darin nicht belegt. Der ursprüngliche Testdatenbestand wurde entfernt und kann nicht rückwirkend rekonstruiert werden.

### 9.1 Gezielter Browser-Wiederholungstest 8W

Am 15.12.2026 wurden beide Listen über die Oberfläche erfolgreich angelegt (HTTP 303 um 19:48:30 und 19:51:19). Die Abschlussprüfung wies in allen 13 Tabellen den exakten Sollbestand nach, einschließlich sechs Einkaufslisten, drei Benutzern, zwei Haushalten und drei Mitgliedschaften. Integrität und Fremdschlüsselprüfung waren erfolgreich. Das Prüfprogramm brach danach bei der exakten Haushaltskontrolle für A ab (`RuntimeError: Haushalt A korrekt angelegt`). Der abweichende Wert wurde nicht ausgegeben. Ein Anwendungsfehler ist damit nicht nachgewiesen; der Lauf wird nicht als vollständig bestanden gewertet. Die 35 Originaldateien und die Originaldatenbank blieben unverändert; die Testumgebung wurde entfernt. Quelle: Terminalprotokoll `Eingefügter Text(20261215-185404).txt`, Zeilen 304–463. Eine eigenständige Bestätigung aller 16 ursprünglich geplanten manuellen Wiederholungstests liegt nicht vor; sie werden nicht zusätzlich gezählt.

### 9.2 Automatischer HTTP-Ergänzungstest 8W2

Am 15.12.2026 wurde in einer frischen isolierten Projekt- und Datenbankkopie die gesamte gemeinsame Listenanlage automatisiert über die HTTP-Testclients der Anwendung wiederholt. Laut abschließender Terminalausgabe: 298 technische Kontrollen bestanden, Exit-Code 0, sechs Listen, davon eine in Haushalt A und fünf in B; die neuen Listen von A und C korrekt, vier Referenzlisten unverändert. Das Prüfprogramm prüft zusätzlich Rollen, Ersteller, Haushaltszuordnungen, Datum, Notiz, Status, Integrität und Fremdschlüssel. Alle 35 Originaldateien und die Originaldatenbank blieben unverändert; Testdaten wurden entfernt. Kein laufender Webserver, kein GitHub-Push, keine Zusatzkosten.

Der zugehörige maschinenlesbare Bericht lautet `Downloads/Pruefbericht_8W2_20261215_195749_e343c605.json`. Die hier berichteten Ergebnisse beruhen auf der übermittelten Abschlussausgabe. Die lokale Dokumentationsprüfung gleicht zusätzlich die verfügbaren JSON-Felder ab; die JSON-Datei enthält keine einzelnen Notiztexte oder vollständigen HTTP-Protokolle.

**Bewertung:** Der erforderliche Sollbestand und die fachlichen Detailkontrollen sind durch 8W und 8W2 ergänzend nachgewiesen. Die ursprüngliche Nachweisabweichung ist für den Entwicklungsabschnitt geschlossen; der frühere Browserlauf und der Abbruch von 8W bleiben als historische Abweichungen dokumentiert. 8W2 ist kein erneuter physischer Browserlauf und bestätigt nicht rückwirkend alle 103 gemeldeten Browserprüfungen. Keine zusätzliche manuelle Wiederholung erforderlich. Keine Produktivfreigabe.

## 10. Qualitätskennzahlen

| Kennzahl | Stand |
|---|---:|
| Kumulative erfolgreiche Projektprüfungen nach bisheriger Zählweise (inkl. gemeldeter Browserprüfungen) | 568 |
| Technische Kontrollen Phase 6.5 vor Browserstarter | 6.895 |
| Technische Browserstarter-Kontrollen | 207 |
| Technische Kontrollen Phase 6.5 einschließlich Browserstarter | 7.102 |
| Service-, Integrations- und Regressionstests | 183/183 |
| Praktische Browserprüfungen laut Benutzerprotokollen | 103/103 |
| Separat ausgewiesene Wiederholungskontrollen 7A/7F | 3.592 |
| Erfolgreiche Ergänzungskontrollen 8W2 | 298 |
| Separate Wiederholungs- und Ergänzungskontrollen gesamt | 3.890 |
| Dokumentations-, Freigabe- und Git-Kontrollen vor 9A | 1.089 |
| Neue Bestandsaufnahme 9A | 151 |
| Dokumentations-, Freigabe- und Git-Kontrollen einschließlich 9A | 1.240 |
| Zusätzliche Bereinigungskontrollen (bisheriger separater Zählblock) | 119 |
| Zusatzkosten laut Protokollen | 0,00 EUR |

Die 207 Starterkontrollen werden vollständig einmalig der Technik zugerechnet, einschließlich der darin enthaltenen Abschlusskontrollen. Die 151 Kontrollen 9A werden dem Dokumentations-/Bestandsaufnahmeblock zugerechnet. Die Wiederholungen werden nicht erneut als neue fachliche Testfälle addiert. Die 298 Kontrollen aus 8W2 werden separat zu den Wiederholungs- und Ergänzungskontrollen gerechnet. Der abgebrochene Lauf 8W wird nicht als erfolgreicher Gesamtprüfblock gezählt. Die neuen Dokumentationskontrollen 9D werden erst nach tatsächlicher Ausführung in die Kennzahlen übernommen.

## 11. Prüfgrenzen und Restrisiken

| Thema | Abgrenzung / nächste Aufgabe |
|---|---|
| Browsernachweis | Historische Differenz durch 8W/8W2 geklärt; keine rückwirkende Vollaufzeichnung aller Browseraktionen |
| Physische Geräte | Responsive Geräteemulation, kein Nachweis echter Smartphone-/Tablet-Hardware |
| Browserabdeckung | Kein vollständiger browserübergreifender Nachweis |
| Barrierefreiheit | Manuelle Teilprüfung, keine vollständige WCAG-Prüfung oder Zertifizierung; Screenreader und Systemfarben separat |
| HTTPS | Lokales HTTP, produktive TLS- und Secure-Cookie-Prüfung ausstehend |
| Sicherheit | Gezielte Tests, kein vollständiger Penetrationstest, keine Produktionsfreigabe |
| Transaktionen | Kontrollierte lokale Fehler; keine umfassenden Last- und Parallelzugriffstests oder realen Systemausfälle |
| Design | Desktop-Kartenansicht statt ursprünglich vorgesehener Tabelle dokumentiert |
| Bereitstellung | GitHub-Sicherung des gesamten Abschnitts 6.5 planmäßig später; produktive Bereitstellung und Datenschutzprüfung offen |

## 12. Nachweise und Aufbewahrung

Archivierter Berichtsordner laut 9A: `Downloads/Pruefbericht_7F_20261214_112340_vbq4h9h7`.

| Datei | Byte | SHA-256 laut 9A |
|---|---:|---|
| 6F_Vollprotokoll.txt | 21781 | `fac8dde72d4a0a62ce3dab35d2bc6ee4f02b8f7359bd83273fa8f2108802cb6e` |
| 7A_Vollprotokoll.txt | 28734 | `f587c514f96efa1c494f368e8a949b8d15872fc97c363c671ee7c52bb48277d8` |
| 7B_Vollprotokoll.txt | 33910 | `08e27655c99d7710e8551815ca8b30f922de90a2e41b0777cf47f372f2ed4e4d` |
| 7C_Vollprotokoll.txt | 36260 | `88b8bac23eb95d55bec8c32f5a24ca3e83257e544fd69b6037e9d6605976d6d9` |
| 7D_Vollprotokoll.txt | 23674 | `5db768737871f2b7371ee58e0b1dc014eaa88d920e802501c4380d6e2afaf781` |
| 7E_Vollprotokoll.txt | 22125 | `1933c1c2e34b7bdc83b36cbb9838b9014ae8d561871f3a54882c012f019a33fb` |
| Gesamtbericht.json | 1733 | `5783d5fa6115609589c608783480f9151d87b49afd3164be49a43be09cae3abf` |
| Gesamtbericht.txt | 687 | `bef7a941b578379d67afd09205aa6a0e5fff3563bba4d812be4dfedde6f81f46` |

Grundlage der vorliegenden Bewertung: bisherige Entwicklungs- und Freigabeprotokolle im Projektgespräch, Benutzerberichte PB01–PB35, PC01–PC24, PD01–PD24 und PE01–PE20; übermittelte Datei `Eingefügter Text(20261215-122525).txt`, insbesondere Zeilen 68–92 (7F), 125–302 (Starter), 303–404 (Browserbetrieb/Abschluss), 427–625 (9A). Die vollständigen acht Archivdateien selbst wurden nicht separat hochgeladen; ihr Bestand und Abgleich werden durch die Terminalausgabe 9A belegt. Zugangsdaten aus dem Terminalprotokoll wurden bewusst nicht übernommen.

## 13. Abschlussentscheidung

Schritt 7 wurde offiziell freigegeben. Schritt 8 wurde durch den Projektverantwortlichen freigegeben. Schritt 9A ist erfolgreich abgeschlossen. Die Nachweisabweichung gemäß Abschnitt 9 ist durch die Ergänzungsprüfung 8W2 geklärt. Diese Abschlussfassung ist für die lokale Übernahme und Dokumentationsprüfung 9D vorgesehen. Die endgültige Freigabe der gesamten Phase 6.5.4 erfolgt ausdrücklich durch den Projektverantwortlichen nach der lokalen Prüfung; keine automatische Freigabe. Nächster Entwicklungsabschnitt nach Abschluss: 6.5.5 – Einkaufslisten bearbeiten und löschen.

### Lokaler maschinenlesbarer Nachweis 8W2

Datei: `Pruefbericht_8W2_20261215_195749_e343c605.json`

SHA-256: `9d4ffca8379bffbac8235700c07d24546f8f77d2de302f975c20fd6abb63b5e2`

Die dokumentierten JSON-Felder wurden bei der lokalen Uebernahme abgeglichen. Der Bericht wurde ausserhalb des Repository belassen.
