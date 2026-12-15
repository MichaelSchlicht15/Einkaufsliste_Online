# Testabschlussbericht – Phase 6.5.7

**Einkaufsliste Online | Michael Schlicht**\
Stand: 15.12.2026. Technische Funktionsprüfungen bestanden; offizielle Abschlussfreigabe ausstehend.

## 1. Umfang und Regeln

| Funktion | Regel |
|---|---|
| Hinzufügen | Aktiver Artikel in berechtigter offener Liste; keine doppelte Artikelposition |
| Geplante Menge | Decimal, 0,001 bis 999.999.999,999; maximal neun Vor- und drei Nachkommastellen; Komma oder Punkt |
| Einheit | Standardeinheit oder individuell, maximal 30 Zeichen; keine automatische Umrechnung |
| Bearbeiten | Aktive Haushaltsmitglieder, offene Liste und offene ungeschützte Position |
| Entfernen | Nur ungeschützte offene Position, ausdrückliche Bestätigung erforderlich |
| Kaufdatenschutz | Gekaufte Menge ungleich null, Erledigungszeit/-benutzer oder vorhandene Kaufzuordnung sperren Bearbeitung und Entfernen |
| Versionsschutz | Veraltete Formulare werden abgewiesen; Aktualisierungszeit der Liste wird angepasst |
| Stammdaten | Positionsänderungen und Entfernen ändern die Artikelstammdaten nicht |

Die Berechtigungsprüfung, Statusprüfung, Kaufdatenprüfung und Speicherung erfolgen serverseitig innerhalb der SQLite-Schreibtransaktion. Bestehende Authentifizierung und CSRF-Schutz werden weiterverwendet. Keine Datenbankmigration, keine neue Abhängigkeit.

## 2. Programmdateien

Sechs bestehende Dateien geändert:

- `routes/stammdaten.py`
- `services/einkaufslisten_service.py`
- `services/stammdaten_service.py`
- `static/css/style.css`
- `templates/artikel_hinzufuegen.html`
- `templates/einkaufsliste_detail.html`

Zwei neue Dateien:

- `static/js/positionsmenge.js`
- `templates/position_verwalten.html`

38 Nicht-Zieldateien unverändert bei Übernahme. 46 Projektdateien nach Entwicklung. Originaldatenbank mit 13 Tabellen und Revision f7c4eff41ea3 unverändert.

## 3. Prüfungen und Ergebnis

| Prüfbereich | Ergebnis |
|---|---:|
| Entwicklung und isolierte Anwendungstests | 650 Kontrollen, Exit 0 |
| Automatisierte HTTP-Bedienungssimulation | 316 Kontrollen, Exit 0 |
| Bedienungsaufgaben | 3/3 simuliert |
| Technische Kontrollen vor Dokumentation | 966 |
| Manuelle/visuelle Browserprüfung | Nicht durchgeführt |

Die technische Bedienungssimulation verwendet Flask test_client mit echter Anmeldung, Formularen und CSRF-Schutz in einer isolierten Datenbankkopie. Der vollständige Soll-Ist-Abgleich umfasst:

1. Benutzer C legt Kategorie Getränke sowie Artikel Mineralwasser und Apfelsaft an und fügt sie mit 1,250 bzw. 0,375 Liter zur gemeinsamen Liste hinzu.
2. Benutzer B ändert die erste Position auf 2,125 kg. HTML-Ausgabe und Datenbankwert stimmen überein; Artikelstammdaten und Ersteller bleiben unverändert. Ein veraltetes Formular wird mit HTTP 409 abgewiesen.
3. Eine künstliche Kaufzuordnung schützt die erste Position. Bearbeiten/Entfernen wird abgewiesen. Unbestätigtes Entfernen der zweiten Position wird abgewiesen, bestätigtes Entfernen erfolgreich durchgeführt. Beide Artikel, Kategorie, Kaufzuordnung, Kassenzettel-Testdaten und Referenzlisten bleiben erhalten. Endbestand: eine Einkaufsposition mit 2,125 kg; alle vier Einkaufslisten erhalten.

Die Kassenzettel-/Kaufzuordnungsdaten sind künstliche Testfixtures und kein Nachweis einer implementierten Scannerfunktion. Kein Webserver gestartet. Testdaten entfernt; Integrität und Fremdschlüssel ohne Beanstandung. Alle 46 Originalprojektdateien und Originaldatenbank während der Simulation unverändert.

## 4. Nachweise und Abweichung

- Entwicklung: `Schritt_657_Entwicklung/Pruefbericht_657_20261215_210559_76b0cbb5.json`.
- Simulation: `Pruefbericht_657_Simulation_20261215_210806_3cb56963.json`.
- Simulationsskript SHA-256: `e8659cf864217aa0417dc2fcf130f673d007372d2b792aa0cea231ac11e71d43`.

Die abschließende Terminalüberschrift des Simulationsskripts lautet versehentlich „PHASE 6.5.6“. Die Inspektion des tatsächlich bereitgestellten, per SHA-256 geprüften Skripts bestätigt einen falschen Ausgabetext; die Routen, Testdaten, Soll-Ist-Ergebnisse und der Dateiname des Berichts betreffen 6.5.7. Die Originalnachweise werden nicht verändert. Das Dokumentationsprogramm prüft beide JSON-Berichte einschließlich Kontrollzahl, vollständiger Kontrollliste, Datei- und Datenbankhashes, Simulationsmodus und fachlichem Soll-Ist-Ergebnis vor Übernahme.

## 5. Abschluss und Grenzen

Kumulativ 9.525 technische Kontrollen in Phase 6.5; 3.890 Wiederholungs-/Ergänzungskontrollen und 1.839 bisherige Dokumentations-/Freigabe-/Git-Kontrollen separat. Neue Dokumentationskontrollen werden im Abschlussprotokoll ausgewiesen; Zahlen sind keine unabhängigen Testfälle. Zusatzkosten 0,00 EUR. Kein Git-Commit/Push; Sicherung in 6.5.13 vorgesehen.

Visuelle Darstellung, tatsächliche JavaScript-Interaktion im Browser, Bedienkomfort, physische Mobilgeräte und vollständige Barrierefreiheit sind nicht durch HTTP-Simulation nachgewiesen; visuelle Prüfung in 6.5.10 vorgesehen. Bestehende Einschränkungen bezüglich HTTPS, produktiver Sicherheit, Datenschutz, Wiederherstellung und Produktionsbetrieb bleiben bestehen. Keine Produktivfreigabe. Offizielle Abschlussfreigabe durch den Projektverantwortlichen steht noch aus. Phase 6.5.6 wurde bereits ausdrücklich freigegeben.
