# Betrieb, Sicherung und mobiler Zugriff – 6.10.7 bis 6.10.9

Stand 20.12.2026. Vorbereitete Variante Linux-VM oder vorhandener Linux-Heimserver. Ein Zielhost wurde noch nicht ausgewählt oder eingerichtet. Kein Auftrag, keine öffentliche Freigabe und keine Produktionsfreigabe. Der Windows-Entwicklungsbetrieb bleibt bestehen.

## 6.10.7 Dauerbetrieb

Die Dienstvorlagen unter deployment/ sind für einen dedizierten Linux-Host mit systemd bestimmt. Der Dienst verwendet betrieb_610.py serve, das private Waitress-Profil und einen exklusiven Betriebssystem-Lock. Nur 127.0.0.1:8050 wird gebunden. Der Dienstmanager startet nach Fehler erneut und beim Boot, wenn die Unit installiert und aktiviert wurde. Fehlerwiederholungen sind begrenzt. Die lokale Testsimulation startet einen Prozess, beendet ihn abrupt und startet ihn erneut; der echte systemd-Boot- und Neustarttest erfolgt auf dem Zielhost.

Vor späterer Aktivierung: dediziertes nicht privilegiertes Dienstkonto einkaufsliste erstellen, Code und venv nach /opt/einkaufsliste installieren, Paket- und OCR-Kompatibilität prüfen. Daten nach /var/lib/einkaufsliste/data mit geeigneten Eigentümer- und Zugriffsrechten migrieren, getrennt von Git und OneDrive. Die vorhandene SQLite-Datenbank muss initialisiert sein. /etc/einkaufsliste.env mit EINKAUFSLISTE_DATA_DIR, SECRET_KEY (sicher zufällig, mindestens 32 Zeichen), SESSION_COOKIE_SECURE=true und EINKAUFSLISTE_PRIVATE_HOST (exakter HTTPS-Hostname) erstellen und vor fremdem Zugriff schützen. Keine Platzhalter als Geheimnis verwenden. Meldungen und Wiederanlauf überwachen; Betriebssystem regelmäßig patchen.

Auf einem ausgewählten Host sind die Units nach /etc/systemd/system zu kopieren, Pfade, Rechte und Nutzer zu prüfen und systemctl daemon-reload sowie systemctl enable --now einkaufsliste.service auszuführen. Diese Schritte werden im Paket nicht ausgeführt. Nur diese Dienstinstanz darf den Datenbestand verwenden. Entwicklungsserver und andere Schreiber müssen beendet sein.

## 6.10.8 Automatisierte Sicherung und Wiederherstellung

Die Timer-Vorlage sieht einen täglichen Lauf um 03:15 Uhr Serverzeit vor. Der Wartungsablauf beendet den laufenden Dienst, erstellt und prüft das Archiv als Dienstbenutzer und startet den zuvor aktiven Dienst auch bei einem üblichen Sicherungsfehler wieder. Diese Dienststeuerung ist noch nicht auf einem echten Host getestet. Alarmierung bei Fehler und Wiederanlaufkontrolle sind vor Dauerbetrieb einzurichten. Das Backup-Laufwerk /srv/einkauf-backups muss als separater Datenträger eingebunden und für den Dienstbenutzer beschreibbar sein. Erst dann den Timer aktivieren.

Der ausführbare Python-Befehl erstellt SQLite-Snapshots und sichert Originalbons sowie Upload-Dateien. Er prüft beide Datenbanken, referenzierte Bondateien, Größen, SHA-256 und vollständigen Archivbestand. Eine Wiederherstellung schreibt ausschließlich in einen neuen Ordner, prüft den Inhalt erneut und blockiert Pfadmanipulation sowie Überschreiben. Der Lock blockiert Sicherungen bei laufendem kooperierendem Server. Andere Schreiber sind manuell auszuschließen. Kein Backup im laufenden Schreibbetrieb. Ein ZIP-Archiv umfasst personenbezogene Daten und ist nicht selbst verschlüsselt; es muss auf einem verschlüsselten, zugriffsbeschränkten Datenträger abgelegt und vor einer externen Kopie zusätzlich verschlüsselt werden. SHA-256 erkennt Abweichungen, ersetzt keine kryptografische Authentifizierung. Der .env-Schlüssel ist separat und sicher zu sichern. Logs, temporäre Exporte und Quellcode sind nicht Teil dieses Datenbackups. Git sichert nur den Quellcode. Freien Speicher überwachen, externe Sicherung und Aufbewahrungs-/Löschkonzept vor produktiver Inbetriebnahme verbindlich festlegen.

Eine Wiederherstellung zunächst in ein separates Verzeichnis durchführen (betrieb_610.py restore --archive ABSOLUTER_ARCHIVPFAD --target NEUER_ABSOLUTER_ORDNER). Danach Integrität und Login am Testsystem prüfen. Ein Austausch des Originaldatenordners erfolgt nur nach gestopptem Dienst, eigener Sicherung und bewusster Umstellung des Datenpfads. Automatisch wird kein Original überschrieben oder gelöscht.

## 6.10.9 Privater mobiler Zugriff (Samsung S23 Plus)

Der vorbereitete Zielweg ist Tailscale Serve auf dem Host und Tailscale Android auf dem Smartphone. Tailscale Personal für private Nutzung prüfen. Der Server bleibt hinter einem privaten Tailnet; kein Funnel und keine Portweiterleitung für Waitress. Zugriff auf genau die vorgesehenen Benutzer/Geräte begrenzen, MFA im Zugangskonto nutzen. Auf dem Host den authentifizierten Tailscale-Dienst installieren, HTTPS aktivieren, dann z.B. tailscale serve --bg http://127.0.0.1:8050 ausführen. Die vom Dienst ausgegebene HTTPS-Adresse wird nach Prüfung der Host- und Proxy-Header als EINKAUFSLISTE_PRIVATE_HOST konfiguriert. Proxy muss eingehende Forwarded-Header verwerfen und den HTTPS-Header selbst setzen. Vor Zugriff echte TLS-Zertifikatskette, Hostname, ACL, keine öffentliche Registrierung, sichere Cookies und Sperre fremder Geräte testen. Die lokale TLS-Simulation verwendet eine echte Testverbindung, mobilen User-Agent sowie reguläre Anmeldung und Abmeldung. Kein echter VPN-/Mobilfunk-/Kameratest; folgt nach Hostentscheidung in 6.10.10.

Samsung: Tailscale-App installieren, mit autorisiertem Konto anmelden, privates Netzwerk verbinden, HTTPS-Adresse im Browser öffnen und App-Anmeldung nutzen. Ggf. Verknüpfung zum Startbildschirm hinzufügen. Keine persönlichen Daten ins Cloud-Testsystem kopieren, solange Sicherheit und Wiederherstellung nicht freigegeben sind.

Quellen (20.12.2026):
- https://tailscale.com/docs/reference/tailscale-cli/serve
- https://tailscale.com/docs/install/android
- https://www.freedesktop.org/software/systemd/man/257/systemd.service.html
