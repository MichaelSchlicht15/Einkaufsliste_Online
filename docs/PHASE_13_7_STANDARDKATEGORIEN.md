# Phase 13.7 - 50 Standardkategorien

Phase 13.6 wurde durch den Betreiber am 30.12.2026 freigegeben (einschliesslich der dokumentierten Einschränkungen).

Status Phase 13.7: lokales Implementierungspaket und isolierte Tests; Produktivbereitstellung und Gesamtfreigabe separat nachzuweisen. Keine zusätzlichen kostenpflichtigen Ressourcen.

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
