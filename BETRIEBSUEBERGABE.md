# Technische Betriebsübergabe – Einkaufsliste Online

Stand 20.12.2026. Nur vorbereiteter Betriebsstand; keine Produktionsfreigabe.

## Architektur und Daten

| Ebene | Komponente |
|---|---|
| Oberfläche | HTML, CSS, Jinja2, responsive Browserdarstellung |
| Anwendung | Python/Flask, Blueprints unter routes/, Fachlogik unter services/ |
| Daten | SQLite, SQLAlchemy, Alembic-Migrationen, Budgetdatenbank separat |
| Zugriff | Flask-Login, Flask-WTF/CSRF, Passwort-Hashing, Haushaltsrollen |
| OCR und Export | Tesseract Deutsch, Pillow, PyMuPDF, openpyxl |
| Privates Profil | serve_private.py, Waitress lokal gebunden, kontrollierter HTTPS-Proxy |
| Betrieb und Sicherung | betrieb_610.py; deployment/ enthält Linux-systemd-Vorlagen |
| Quellcode | GitHub main, Daten außerhalb des Repositorys |

Der lokale Datenordner ist standardmäßig %LOCALAPPDATA%\Einkaufsliste_Online, alternativ explizit über EINKAUFSLISTE_DATA_DIR konfigurierbar. Vor jeder Migration tatsächlichen Pfad prüfen.

| Speicherpfad relativ zum Datenordner | Inhalt |
|---|---|
| .env | Vertrauliche Einstellungen, SECRET_KEY, Datenbank- und Cookie-Konfiguration |
| instance/einkaufsliste.db | Hauptdatenbank (13 fachliche Tabellen, 1 Alembic-Versionstabelle am geprüften Stand) |
| instance/monatsbudget.sqlite3 | Monatsbudget, entsteht bei Nutzung |
| instance/bons/ | Originalbons, private Ablage |
| uploads/ | Zusätzlich konfigurierte Upload-Ablage |
| exports/, backups/, logs/ | Konfigurierte Ablageordner |

Kein OneDrive-Sync oder Netzlaufwerk für aktive SQLite-Dateien. Die Datenbank, Bondateien, Schlüssel, Sicherungen und Logs gehören nicht in GitHub. Mehrere Dienste dürfen nicht denselben Bestand gleichzeitig verändern. PostgreSQL ist zwar konfigurierbar, Dienste setzen aktuell SQLite voraus; kein ungeprüfter Wechsel.

## Lokale Installation auf einem neuen Rechner (erst nach Sicherungsprüfung)

- Repository mit berechtigtem GitHub-Konto auschecken, Python passend zu requirements.txt und isolierte venv einrichten.
- Abhängigkeiten installieren. Unter Windows Tesseract und deutsches Sprachmodell separat einrichten (deu.traineddata; vorhandene lokale Konfiguration übernehmen).
- In einem separaten, geschützten Datenordner eine .env mit zufällig erzeugtem SECRET_KEY, leerem DATABASE_URL für SQLite und SESSION_COOKIE_SECURE=false für den ausschließlich lokalen HTTP-Testbetrieb erstellen. Keine Zugangsdaten in Git speichern.
- Für einen neuen leeren Datenordner die Migration über `python -m flask --app app db upgrade` anwenden; die venv verwenden. Bei vorhandenen Daten erst Sicherung und Migration an einer Kopie prüfen.
- Lokaler Start und Benutzerablauf siehe BENUTZERHANDBUCH.md.

## Sicherung und Wiederherstellung

Der GitHub-Stand ersetzt keine Datensicherung. betrieb_610.py backup erstellt konsistente SQLite-Snapshots samt Bon- und Uploaddateien und prüft Integrität, Referenzen, Größen und SHA-256. Der Betriebssperre unterliegen die kooperierenden Prozesse des privaten Profils; alle anderen Schreiber einschließlich des lokalen Flask-Servers müssen vorher beendet sein. Das ZIP enthält personenbezogene Daten und ist nicht selbst verschlüsselt. Sicherung auf einem separaten verschlüsselten, zugriffsbeschränkten Datenträger ablegen und externe Kopie zusätzlich verschlüsseln. .env beziehungsweise Geheimnisse getrennt geschützt sichern.

Die Wiederherstellung nutzt betrieb_610.py restore ausschließlich in einen neuen, absoluten Zielordner und blockiert Pfadmanipulation sowie Überschreiben. Archiv und Rücksicherung vor Austausch am isolierten Testsystem prüfen. Ein Wechsel des aktiven Datenordners muss bewusst bei gestopptem Dienst erfolgen. Originaldaten nie löschen, bevor die Rücksicherung und die neue Betriebsumgebung freigegeben sind.

Die Dienst- und Timer-Vorlagen unter deployment/ sind noch nicht installiert. Der geplante tägliche Sicherungslauf um 03:15 Uhr Serverzeit setzt getrennten Sicherungsdatenträger, Dienstkonto und Wiederanlaufkontrolle voraus. Die Timer- und Bootprüfung auf dem Zielhost bleibt offen.

## Offene Arbeiten bis zur produktiven Abnahme

| Priorität | Aufgabe | Abnahmenachweis |
|---|---|---|
| 1 | Zielhost und Kosten auswählen | Verfügbarkeit, Paket-/OCR-Kompatibilität, dauerhaftes Speichervolumen, bestätigte Kosten und Zugriffsmodell |
| 2 | Sicheres Deployment | Private HTTPS-Adresse, Backend nur Loopback, keine öffentliche Registrierung, sichere Schlüssel/Konten, Zielhost-Patches, Hostvalidierung und Schutz der Proxy-Header; Firewall und ACL geprüft |
| 3 | Betriebsstabilität | Neustart nach Boot und Prozessabbruch am Zielhost, Logs/Alarmierung, Grenzen für Login-/Uploadlast, Lastmessung unter realistischem Datenbestand |
| 4 | Datenübernahme und Backup | Geprüfte Datenübernahme, verschlüsselte getrennte Sicherung, automatischer Timer, erfolgreiche Test-Rücksicherung und dokumentierte Aufbewahrung |
| 5 | Physischer Mobiltest | Samsung S23 Plus über Mobilfunk/privates Netzwerk; HTTPS-Login, echte Kamera, reale Bons, Rechte, Logout; manuelle Bildschirmprüfung |
| 6 | Produktionsabnahme | Sicherheits- und Funktionsrisiken bewertet, offene Fehler geklärt, ausdrückliche Freigabe des Projektverantwortlichen |

Solange diese Nachweise fehlen, bleibt die produktive Bereitstellung ausstehend. Die beobachteten lokalen Lastwerte sind keine SLA. Es gab keinen vollständigen Penetrationstest oder eine abschließende Barrierefreiheits-/Datenschutzprüfung. Die Anwendung verwendet eine regelbasierte OCR, die menschliche Kontrolle benötigt. Bestehende Downloads und Sicherungen haben eigene Löschfristen.

## Kosten und Wartung

Entwicklungskosten laut bisherigen Phasenprotokollen: 0,00 EUR zusätzliche Ausgaben. Die tatsächlichen Betriebskosten hängen vom Zielhost, Speicher, Strom, Backup und möglichen Hostinggebühren ab. Das Betriebskonzept vom 20.12.2026 enthält den damaligen Vergleich. Keine Buchung, keine Cloud-Anmeldung und keine Kostenfreigabe.

Wartungsablauf: vor Code- oder Datenbankupdates den aktuellen Git-Stand verifizieren, laufende Schreiber anhalten, Daten sichern und Rücksicherung testen, Aktualisierung an einer separaten Kopie testen, Migration kontrolliert anwenden, Login/Funktionen/Integrität erneut prüfen und Änderungen dokumentieren. Sicherheitsupdates für Betriebssystem, Python-Pakete und OCR regelmäßig prüfen.
