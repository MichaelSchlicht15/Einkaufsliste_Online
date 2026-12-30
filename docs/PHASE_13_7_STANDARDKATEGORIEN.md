# Phase 13.7 - 50 Standardkategorien

Phase 13.6 wurde durch den Betreiber am 30.12.2026 freigegeben (einschliesslich der dokumentierten Einschränkungen).

Status Phase 13.7: Implementierung, Produktivbereitstellung sowie technische und praktische Prüfungen am 30.12.2026 erfolgreich. Formelle Gesamtabschlussfreigabe am 30.12.2026 erteilt. Keine zusätzlichen kostenpflichtigen Ressourcen eingerichtet.

## Verhalten

- Die 50 freigegebenen Namen sind als versionierte Liste in services/standardkategorien.py enthalten.
- Bei der erstmaligen Haushaltsanlage erfolgt die Anlage innerhalb derselben SQLite-Transaktion wie Haushalt und Mitgliedschaft. Bei erneutem Aufruf wird ein existierender Haushalt nicht automatisch erneut befüllt.
- Für bestehende aktive Haushalte erfolgt ein expliziter einmaliger Import mit standardkategorien_import.py. Inaktive Haushalte bleiben unverändert.
- Bereits vorhandene Namen werden unter Unicode-Normalisierung, Gross-/Kleinschreibung und Leerraumvergleich erkannt. Bestehende Datensätze, IDs, Sortierung, Beschreibung, Symbol und Aktivstatus bleiben unverändert. Neue Kategorien werden nach der vorhandenen maximalen Sortierung in freigegebener Reihenfolge angefügt. Neue Haushalte erhalten Sortierung 1–50.
- Keine Löschung, Umbenennung oder Reaktivierung vorhandener Kategorien. Bereits vorhandene Artikelzuordnungen und Haushaltsrechte bleiben unverändert. Absichtlich umbenannte oder gelöschte Kategorien werden nicht bei jedem Login zurückgesetzt. Der einmalige Import soll nicht als regelmässiger Job laufen.
- Keine Schemaänderung, kein neues Paket und keine Designänderung. Der Import ergänzt nur Kategorien mit einer parametrisierten INSERT-Anweisung.

## Prüfungen und Betrieb

- SQLite-Simulation mit mehreren Haushalten, bestehender Kategorie, Artikelbindung, deaktivierter Kategorie, Wiederholung, Sicherungsabgleich und Rollback.
- Integrationstest mit dem vorhandenen Flask-/SQLAlchemy-Modell und einer temporären Datenbank, ohne produktive Konfiguration.
- Produktiver Import nur nach Wartungsfreigabe, mit korrektem Datenbankpfad und geschütztem lokalem Backup-Verzeichnis. Vorherigen Quellcode separat sichern. Der Import erstellt und prüft ein SQLite-Backup vor der ersten Änderung, vergleicht alle bestehenden Kategorien sowie alle anderen Tabellen und führt eine Integritäts- und Fremdschlüsselprüfung durch. Bei Fehler vor Commit erfolgt Rollback.
- Nach erfolgreichem Commit und vor Betriebsfreigabe: Wiederholungsplan muss null fehlende Kategorien zeigen; Anwendung, Dienste, Zugriffe und Sicherungen prüfen. Nach Wiederaufnahme des Nutzerbetriebs keine alte Datenbank ungeprüft zurückspielen.
- Kein automatischer Produktiv-Rollout durch das lokale Implementierungspaket. Phase 14 bleibt nach Abschluss von 13.7 geplant.

## Abschlussnachweis Phase 13.7

### Prüfergebnisse vom 30.12.2026

| Prüfpunkt | Ergebnis |
| --- | --- |
| Freigegebener Standardkatalog | 50 Kategorien |
| Isolierte SQLite-Tests | 4 bestanden |
| Flask-/SQLAlchemy-Integrationstests | 2 bestanden |
| Implementierungscommit lokal und GitHub | `847d7f31f73599591b247b4ed60c4c7253c5616b` |
| Produktivcode | Drei Dateien geprüft und ausgerollt |
| Aktive Haushalte beim Produktivimport | 2 |
| Fehlende Standardkategorien vor Import | 100 |
| Importierte Kategorien | 100 |
| Fehlende Standardkategorien nach Import | 0 |
| Bestehende Datensätze | Laut Importprüfung unverändert |
| Wartungs-, Code- und SQLite-Sicherung | Erstellt und geprüft |
| Produktivdienst | Aktiv, Zustand running |
| Anwendung intern / HTTP-Weiterleitung / HTTPS-Schutz | 200 / 301 / 401 |
| Dienstkonfiguration | Validiert; daemon-reload erfolgreich |
| NeedDaemonReload | yes -> no |
| MainPID während daemon-reload | 7723 -> 7723 (unverändert) |
| HTTP nach daemon-reload | 200 |
| Darstellung der Standardkategorien | Screenshot des Suchfilters geprüft |
| Artikelzuordnung zu Standardkategorien | Betreiber bestätigt erfolgreichen Praxistest |
| Anlegen individueller Kategorien | Betreiber bestätigt erfolgreichen Praxistest |
| Zusätzliche kostenpflichtige Ressourcen | Keine eingerichtet |

### Sicherungen und Nachweisgrenzen

- Die produktive Wartungssicherung und die separate Codesicherung tragen die
  Kennung `phase137_20261230_184425_694b4aa1`. Das verifizierte SQLite-Backup
  vor dem Import trägt den Namen `vor_phase137_20261230_184427_343410.db`.
- Die Windows-Selbsttests der ersten Paketversion scheiterten bei der
  Bereinigung einer temporären, noch geöffneten SQLite-Datei. Version 2
  schloss die Verbindung explizit; alle sechs Tests waren danach erfolgreich.
- Die Dienstwarnung wurde nach einer lesenden Konfigurationsprüfung durch
  daemon-reload behoben. Der Anwendungsprozess musste dabei nicht neu starten.
  Während des eigentlichen Produktivimports gab es eine freigegebene kurze Wartung.
- Die Belege sind die durch den Betreiber bereitgestellten Terminalausgaben,
  der Screenshot und seine ausdrückliche Bestätigung der beiden Funktionstests.
  Die produktive App wurde durch den Betreiber geprüft.
- Kein aktueller Wiederherstellungstest der Produktivdatenbank und kein
  zusätzlicher Nachweis einer externen Sicherung nach diesem Import.
  Die dokumentierten Einschränkungen aus Phase 13.6 bleiben bestehen.
- Keine neue Schemaänderung, kein zusätzlicher Cloud-Dienst, keine Installation
  und keine kostenpflichtige Ressource. Diese Aussage betrifft die Maßnahmen
  des Pakets und ersetzt keine neue OCI-Abrechnungsprüfung.
- Die 50 Namen sind weiterhin in `services/standardkategorien.py` versioniert.
  Der einmalige Import wird nicht als automatischer Job eingerichtet.
- Der abschließende Dokumentationscommit enthält ausschließlich Markdown.
  Der produktive Implementierungsstand bleibt `847d7f31f73599591b247b4ed60c4c7253c5616b`.
  Der neue Dokumentationscommit ist kein neuer Produktiv-Rollout.

### Weiteres Vorgehen

Nach erfolgreichem GitHub-Abgleich ist die formelle Gesamtabschlussfreigabe
durch den Betreiber einzuholen. Anschließend folgt wie geplant Phase 14:
Notfall- und Wiederanlaufkonzept für den bestehenden kostenfreien Betrieb.


## Formelle Gesamtfreigabe Phase 13.7

Am 30.12.2026 durch den Betreiber einschließlich dokumentierter Einschränkungen erteilt.
