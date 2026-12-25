# Notfall- und Wiederherstellungsanleitung - Phase 11

## 1. Notfall eingrenzen und Beweise erhalten

1. Ursache eingrenzen: Anwendung, Webserver, SSH, Speicher, Zertifikat, Netzwerk oder Datenbank.
2. Keine produktive Datenbank ueberschreiben, keine Sicherungen loeschen, keine Cloud-Ressourcen ohne separate Kostenfreigabe erstellen.
3. Verfuegbare Originalarchive und Pruefberichte erhalten. Bei moeglicher Kompromittierung Zugriff begrenzen und Zugangsdaten nach gesicherter Analyse rotieren.
4. Den passenden Sicherungszeitpunkt waehlen; die Sicherung muss vor dem Vorfall erstellt worden sein. Bei Datenkorruption nicht automatisch die neueste Sicherung verwenden.

## 2. Sicherungstyp waehlen

- Taegliche Sicherung: verschluesseltes `backup.tar.gz.gpg` im externen Ordner `Automatisch_V1/<Datum>/`; fuer die Wiederherstellung von Anwendungsdaten.
- Manuelle Vollsicherung: verschluesseltes `backup.tar.gpg` samt SHA-256-Datei, Manifest und inneren Daten-/Konfigurationsarchiven; fuer zusaetzliche Informationen zur Serverkonfiguration.
- Geschuetzten GPG-Wiederherstellungsexport und die richtige Passphrase bereithalten. GPG-Passphrase und SSH-Passphrase sind nicht austauschbar.
- Die vorhandenen Pruefpakete fuer Wiederherstellung (11.7.1/2 V1) und Anwendungswiederherstellung (11.7.3 V1) privat zusammen mit Version und Pruefsummen sichern. Sie sind an die dokumentierten Archivzeitpunkte gebunden; fuer andere Sicherungsstaende ein passend verifiziertes Paket einsetzen, nicht die Soll-Pruefsumme ungeprueft aendern.

## 3. Zuerst isoliert pruefen

1. Externes Originalarchiv mit dem dokumentierten SHA-256 vergleichen. Verschluesselte Sicherung nicht aendern.
2. In einem geschuetzten separaten Verzeichnis entschluesseln. Archivpfade, Typen, Manifest und innere Hashwerte pruefen; unerwartete Eintraege ablehnen.
3. SQLite-Integritaet und Fremdschluessel kontrollieren, Schema und Alembic-Migrationsstand vergleichen. Eine Arbeitskopie erstellen; Originalwiederherstellung unveraendert lassen.
4. Den passenden versionierten Anwendungsstand verwenden. Fuer Tests eigene Konfiguration und eigenes Secret erzeugen, niemals produktive Konfigurationswerte als Testwerte aktivieren.
5. Datenpfade vor dem Anwendungsstart pruefen. Keine Netzwerkverbindung zum Produktionssystem und keine Verbindungen zu realen Fremddiensten aus der Testumgebung.
6. Flask-Testclient: Registrierung, Login, Rechte, CSRF, Haushalte, Listen, Artikel und Positionen, Logout sowie Integritaet und unveraenderte Originalzeilen pruefen.
7. Bei Fehlern abbrechen, Originalarchive behalten, Ursache untersuchen. Nach erfolgreicher Pruefung eigene Testablage bereinigen und Bericht privat ablegen. Normale Loeschung ist keine garantierte physische Klartextloeschung.

## 4. Produktive Wiederherstellung - nur nach gesonderter Freigabe

Ein echter Ubuntu-Ersatzserver-Wiederanlauf wurde bislang nicht durchgefuehrt. Die folgenden Punkte sind eine Checkliste, kein blind ausfuehrbares Restore-Skript.

- Bestehende Instanz und Datentraeger bewerten; vor Reparatur eine gesicherte Ist-Kopie erstellen. Bei Bedarf Ersatzumgebung nur nach Kontingent- und Kostenkontrolle freigeben.
- Kompatibles Linux, Systempakete und Anwendungsabhängigkeiten anhand des gesicherten Bestands vorbereiten; versionierten Quellcode, Systemdienste und Nginx rekonstruieren. Keine unbekannten Konfigurationen ungeprueft aktivieren.
- Eigentümer, Berechtigungen, Dateipfade, Zertifikate, DNS, Firewall und SSH nach der Zielumgebung pruefen. Private Schluessel und produktive Konfiguration vertraulich halten.
- Waehrend kontrollierter Wartung Anwendungszugriffe stoppen. Erst nach dokumentierter Sicherung des Ist-Stands und ausdruecklicher Freigabe die geprüfte Datenbank und zugehörigen Datendateien am richtigen Ziel bereitstellen. Dateien und Datenbank konsistent zusammen wiederherstellen.
- Migration nur nach Versionsabgleich und mit vorheriger Sicherung; keine unkontrollierte Neuinitialisierung der Datenbank.
- Anwendung, Nginx, SSH und Sicherungstimer kontrolliert starten. Internen Status, HTTPS-Zertifikat, HTTP-Weiterleitung, Zugriffsschutz, Anmeldung und praktische Funktionen am PC und Smartphone testen.
- Nach erfolgreicher Abnahme neue konsistente Sicherung und externen Abruf pruefen. Bei Fehlern den zuvor gesicherten Stand als Rollback-Option erhalten.

## 5. Freigabekriterien

- Geprüftes, unveraendertes Originalarchiv und konsistenter Wiederherstellungsstand.
- Datenbankintegritaet und Rechte ohne Befund; Anwendungsfunktionen nachgewiesen.
- Bei echtem Server-Restore zusaetzlich Systemeinstellungen, HTTPS, Dienste, Timer und erneuter Abruf bestanden.
- Kostenrahmen und verbleibende Einschraenkungen dokumentiert; ausdrueckliche Produktionsfreigabe.
