# Phase 14 - Notfall- und Wiederanlaufkonzept

## 1. Zweck und Verantwortlichkeit

Betreiber: Michael Schlicht. Bestehende Anwendung Einkaufsliste Online;
Windows 11 mit VS Code, Python und Git, Flask/SQLite, Oracle Cloud Frankfurt
mit Ubuntu, Nginx, HTTPS und systemd. Produktionscode: `847d7f31f73599591b247b4ed60c4c7253c5616b`.
Phase 13.7 am 30.12.2026 durch den Betreiber einschließlich Einschränkungen
formell freigegeben. Keine neue kostenpflichtige Ressource.

## 2. Ziele und Grenzen

- Ziel für Datenverlust (RPO): höchstens ca. 24 Stunden bei erfolgreichem
  täglichem Export und Windows-Abruf. Das ist ein Ziel, kein garantierter Wert.
  Bei verpassten Läufen gilt der tatsächliche letzte brauchbare Sicherungsstand.
- Ziel für lokale Notfallprüfung (RTO): am selben Tag, idealerweise innerhalb
  von 2 Stunden bei verfügbaren Dateien, Passphrasen und Python-Umgebung.
- Online-Wiederanlauf: nach Verfügbarkeit kostenfreier Ersatzkapazität.
  Keine garantierte Zeit; kein Upgrade und keine kostenpflichtige VM.
- Die Phase prüft Wiederherstellung und Anwendung lokal, nicht die
  Betriebsfähigkeit einer neu aufgebauten Linux-VM oder eines echten Browsers.
- Oracle kann inaktive Always-Free-Instanzen zurückfordern; kostenlose
  Ersatzkapazität kann zeitweise fehlen. Kostenloser Betrieb bleibt eine
  Bedingung, kein Verfügbarkeitsversprechen. Keine künstliche Last.
  Anbieterreferenz:
  https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm

## 3. Sicherungsbestand und Notfallmittel

| Bestandteil | Ablage / Zweck |
| --- | --- |
| Automatische Tagesexporte | Benutzerprofil/Einkaufsliste_Oracle_Sicherungen/Automatisch_V1/DATUM; backup.tar.gz.gpg plus export.json |
| Ältere Vollsicherung vom 24.12.2026 | Benutzerprofil/Einkaufsliste_Oracle_Sicherungen/Sicherung_115_20261224_115204/backup.tar.gpg |
| GPG-Schlüsselbestand | LOCALAPPDATA/EinkaufslisteBackup/gpg |
| Automatisierter Windows-Abruf | LOCALAPPDATA/EinkaufslisteBackup; Aufgabe Einkaufsliste-Externe-Datensicherung |
| Versionierter Code | GitHub main, lokales Repository und lokale Git-Bundle-Sicherung |
| Betriebsdaten | SQLite, zusätzliche Datendateien und Belege gemäß innerem Manifest |
| Serverkonfiguration | Verschlüsselte Vollsicherung, Stand 24.12.2026; neuere Änderungen gesondert nachvollziehen |

Die Vollsicherung ist älter als Phase 13.7. Sie darf nicht ungeprüft auf einen
Ersatzserver eingespielt werden. Der neue Code wird aus dem dokumentierten
Git-Stand, aktuelle Nutzdaten aus dem jüngsten verifizierten Tagesarchiv
gewonnen. Die Tagesarchive enthalten keine vollständige Linux-Installation.
Der GPG-Schlüssel und Passphrasen werden weder nach GitHub übertragen noch in
einen Bericht übernommen. SSH-Schlüssel, Zugangsdaten, TLS-Schlüssel,
Passphrasen und private GPG-Schlüssel separat schützen. Bei Verlust des
Windows-Rechners sind ein zweites Offline-Medium und die nötigen
Zugangsdaten entscheidend. Ein bereits vorhandener verschlüsselter USB-
Datenträger ist eine mögliche zweite Kopie, falls verfügbar; nicht automatisch
erstellt oder geprüft. Keine neue Anschaffung erforderlich.

## 4. Entscheidungsmatrix

| Szenario | Erste Maßnahme | Wiederanlauf |
| --- | --- | --- |
| Nur Browser/Handy betroffen | Andere Verbindung und PC prüfen, keine Daten löschen | Bestehende URL und Zugang testen |
| SSH erreichbar, Web nicht | systemctl status und HTTP lokal prüfen, Logs vertraulich kontrollieren | Ursache beheben; Dienstneustart nur nach Diagnose und Freigabe |
| VM gestoppt | OCI-Konsole, Mitteilungen und Konto prüfen | Bestehende VM nur starten, wenn Kostenfreiheit und Bestand feststehen |
| VM gelöscht oder nicht verfügbar | Externe Archive und Git-Code lokal sichern | Lokal prüfen; neue freie VM erst nach Kapazitäts- und Kostenkontrolle |
| Datenbank beschädigt | Schreibzugriffe stoppen, beschädigten Stand separat sichern | Letzte geprüfte Kopie isoliert wiederherstellen, Verlustumfang feststellen |
| Backup/Schlüssel fehlt | Keine Überschreibungen und keine Löschungen | Ältere verifizierte Kopie suchen, Schlüsselzugriff klären |
| Sicherheitsvorfall | Zugang sperren, Belege und Kopien erhalten | Bereinigter Neuaufbau, betroffene Zugangsdaten rotieren, vor Freigabe prüfen |

## 5. Sofortcheck bei Störung

1. Zeitpunkt, Symptom, betroffene Geräte und zuletzt bekannten Erfolg notieren.
2. Keine VM löschen/terminieren, keine Datenbank überschreiben, keine
   Sicherungsaufbewahrung verändern. Keine Passwörter oder Schlüssel in Chats.
3. OCI-Konsole öffnen: Instanzstatus, Mitteilungen, Account, aktuelle Kosten
   und bestehende Datenträger prüfen. Nicht vorschnell neue Instanz erstellen.
4. Wenn erreichbar: Hostidentität über bekannten SSH-Hostkey verifizieren.
   Lesend prüfen: `systemctl is-active einkaufsliste-online.service nginx`,
   `systemctl show einkaufsliste-online.service -p NeedDaemonReload -p MainPID`,
   `curl -fsS -o /dev/null http://127.0.0.1:8000/`,
   Speicherplatz mit `df -h`. Fehlerausgaben vertraulich halten.
5. Tagesexport, export.json, GPG-Zugriff und letzte intakte Sicherung prüfen;
   bei unklarer Datenbank keine alte Sicherung direkt einspielen.
6. Bei längerem Ausfall Einkauf vorübergehend offline auf Papier/Notiz führen.
   Später bewusst abgleichen; kein unkontrolliertes Überschreiben.

## 6. Lokale Wiederherstellung ohne Oracle

- Das Phase-14-Paket mit `--offline` ausführen. Es benötigt die vorhandene
  Windows-Python-Umgebung, Git, GPG, lokale Archive, Passphrasen und den
  Produktionscommit im lokalen Repository. Kein Oracle-/GitHub-Zugriff.
- Falls das Repo fehlt, aus einer erhaltenen Git-Bundle-Datei in einen neuen
  Pfad klonen (nicht über das Original); den Produktionscommit prüfen.
  Im Offline-Modus mit --repo den neuen Pfad und bei Bedarf über
  --archive-root und --backup-home die vorhandenen Sicherungspfade angeben.
- Jüngstes datiertes Archiv samt export.json wählen. Größe, äußere SHA-256,
  GPG-Integrität und inneres Manifest kontrollieren. Bei Fehler nicht blind
  auf ein älteres Archiv wechseln: erst dokumentieren und bewusst auswählen.
- Die vorhandene Vollsicherung ebenfalls entschlüsseln und inventarisieren.
  Linux-Konfiguration/TLS werden nicht nach Windows extrahiert oder aktiviert.
- Temporäre, zugriffsgeschützte Ablage außerhalb des OneDrive-Repos nutzen.
  SQLite-Integrität, Fremdschlüssel, Schema, CRUD und Rollback auf Kopie
  prüfen. Wiederhergestellte Quelle unverändert lassen.
- Einen frischen temporären Anwendungsschlüssel verwenden; die echte .env
  niemals im Flask-Test starten. Die vorhandenen Dateianhänge nur lokal
  in der isolierten Testkopie prüfen. Keine echten Konten verwenden.
- Bei einer älteren Sicherung die 50 Standardkategorien auf der Arbeitskopie
  mit dem geprüften einmaligen Import wieder ergänzen; keine Duplikate.
  Individuelle Änderungen nach dem Backup werden dadurch nicht rekonstruiert.
- Anwendungstest mit Flask-Testclient: Sitzung, CSRF, Login, Rechte,
  Haushalte, Kategorien, Artikel, Listen. Keine Verbindung zu Produktion.
  Der Test ist kein dauerhaft laufender Notfall-Webserver.
- Originalarchive danach unverändert nachweisen und Klartext-Testordner
  normal löschen. Keine Garantie für physische sichere Löschung auf SSD.

## 7. Geplanter Online-Neuaufbau (nicht automatisch ausführen)

1. Vorbedingungen: vorhandene Instanz wirklich nicht wiederanlauffähig,
   geprüfte externe Datenkopie, GPG/SSH/Git-Zugriff, Konto aktiv.
   Kostenfreiheit der gesamten beabsichtigten Konfiguration prüfen.
2. In OCI nur passende tatsächlich kostenlose Kapazität in der Heimatregion
   Frankfurt wählen. Aktuellen Verbrauch, Boot-/Blockspeicher, IP und
   Netzwerk prüfen. Wenn keine kostenlose Kapazität: stoppen und warten.
   Kein Pay-as-you-go-Upgrade, kein zweiter kostenpflichtiger Dienst.
3. Ubuntu kompatibel mit der vorhandenen AMD/x86_64-Installation auswählen.
   Neue SSH-Hostidentität anhand der Konsole bestätigen; alte bekannte
   Hostkeys nicht unkontrolliert ersetzen. Firewall minimal konfigurieren.
4. Auf sauberer VM den dokumentierten Code-Commit und die vorhandenen
   Paket-/Konfigurationsnachweise verwenden. Python-venv, Abhängigkeiten,
   Servicebenutzer, Verzeichnisse und Rechte neu passend einrichten.
   Alte Linux-Konfiguration aus dem Vollarchiv nur als Referenz prüfen,
   keine alten Schlüssel, Pfade, Firewallregeln oder Zertifikate blind kopieren.
   Aktuelles TLS mit passender Adresse und Zugangsschutz neu prüfen.
5. Anwendung zunächst geschlossen halten. Geprüfte Datenkopie mit Manifest,
   richtiger Eigentümerschaft und SQLite-Prüfung installieren; keine alte
   DB über eine bereits beschriebene Datenbank kopieren. Secret-Key und
   produktive .env geschützt einrichten, keine Werte in Git.
6. Bei älterem Datenstand Kategorie-Import zunächst mit --plan, dann nur nach
   bestätigtem Backup mit --apply; erneut --plan. Import nicht als Timer planen.
7. systemd/Nginx prüfen, Dienst kontrolliert starten; interner HTTP 200,
   HTTP->HTTPS, HTTPS-Schutz, gültiges Zertifikat, danach echte Login- und
   Fachtests (Listen, Kategorien, Haushaltsrechte, Belege).
8. Sicherungs-/Export-/Monitor-/Wartungstimer und Windows-Aufgabe passend zur
   neuen Adresse wieder einrichten. Ersten neuen Export und Entschlüsselung
   nachweisen; laufende Sicherungen überwachen. Kosten separat kontrollieren.
9. Erst nach fachlicher Freigabe Adresse bekannt geben. Notizen aus dem
   Ausfallzeitraum gesichtet nachtragen. Rückfallplan: neuen Stand isoliert
   sichern, Dienst schließen; niemals neue Nutzdaten durch alte Kopie ersetzen.

Der Neuaufbau ist bewusst ein Freigabe- und Prüfablauf, kein ungetestetes
automatisches Provisionierungsskript. Neue OCI-Ressourcen, Änderungen am
Netzwerk und produktive Wiederherstellung benötigen eine separate Freigabe.

## 8. Laufende Kontrolle

Tägliche Aufgabe wie eingerichtet weiterbetreiben. Bei Fehlern zeitnah prüfen,
nach Änderungen und mindestens monatlich eine lokale Wiederherstellungsprobe
einplanen; keine neue automatische Aufgabe in diesem Paket. Externe
Sicherung nach der Kategorieintegration bei nächstem regulären Lauf prüfen.
Provider-Mitteilungen, Kontostatus und Kosten weiterhin manuell beurteilen.
Nach Änderungen neue Git-Code-Sicherung erstellen, Notfallplan aktualisieren.
Formelle Gesamtfreigabe nach Sichtung der vollständigen Terminalausgabe.

### Nachweis des Wiederherstellungstests

- Zeitpunkt: 2026-12-30T20:14:30+01:00; Testdauer 74 Sekunden
  einschließlich Eingaben, keine gemessene Cloud-Wiederanlaufzeit.
- Tagesarchiv: 2026-12-30; äußere Größe und SHA-256, innere
  Dateihashes, GPG-Integrität geprüft; 2 Datendateien.
- Oracle-Metadatenabgleich: bestanden, nur lesend.
- SQLite: 14 Tabellen, 8 Datensätze im restaurierten Ausgangsstand;
  Integrität, Fremdschlüssel, Lese-/Schreib-/Rollback-Test bestanden.
- Vollsicherung 24.12.2026: 2 Datendateien, 11695 Konfigurationseinträge;
  interne SHA-256 und SQLite-Kopie geprüft; Linux-Konfiguration nicht aktiviert.
- Produktivcode 847d7f31f73599591b247b4ed60c4c7253c5616b: lokaler Flask-Testclient mit isolierter Kopie,
  Anmeldung, Sicherheitsprüfungen, Haushaltsrechte, Listen, Artikel und
  Standardkategorien bestanden.
- Standardkategorien: auf Testkopie zunächst 100 fehlende Namen;
  nach einmaligem Testimport beziehungsweise Kontrollplan 0. Neue Haushalte
  im Test mit 50 Standardkategorien. Eine vor Phase 13.7 erstellte Sicherung
  enthält nicht automatisch alle späteren individuellen Nutzdaten.
- Originalarchive unverändert und temporäre Klartextdaten normal entfernt.
- Kein produktiver Wiederherstellungsversuch, keine OCI-Neuanlage, kein
  Linux-Bare-Metal- oder Browser-Neuaufbau. Kein zusätzlicher Ressourcenpreis.
