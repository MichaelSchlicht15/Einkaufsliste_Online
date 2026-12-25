# Betrieb und Datensicherung - Phase 11

Stand der dokumentierten Freigabe: 25.12.2026. Projekt: Einkaufsliste Online.

## Sicherungskette

| Stufe | Zeit (Europe/Berlin) | Inhalt und Aufbewahrung |
| --- | --- | --- |
| Server-Tagessicherung | 02:15 | Konsistente SQLite-Kopie und Datendateien; maximal 14 eigene Tagesstaende, maximal 512 MiB je Stand. |
| Verschluesselter Export | 02:45 | GPG-Verschluesselung mit oeffentlichem Sicherungsschluessel; maximal 14 Exportstaende. Wiederholungsversuche gemaess eingerichtetem Zeitplan. |
| Externer Windows-Abruf | 08:00 und Anmeldung | Eingeschraenkter SSH-Abruf, Groessen- und SHA-256-Pruefung; maximal 14 eigene externe Tagesstaende. |
| Manuelle Vollsicherung | Bei Bedarf und vor wesentlichen Aenderungen | Verschluesseltes Archiv mit Daten und Serverkonfiguration; separat aufbewahren. |

Die Tageskopien sind kein kontinuierliches Transaktionsprotokoll. Das Ziel ist ein taeglicher Wiederherstellungspunkt, nicht eine garantierte maximale Verlustdauer. Offline-Zeiten, fehlgeschlagene Aufgaben und fehlende Kapazitaet koennen das Wiederherstellungsalter vergroessern.

## Routinekontrolle

- Windows: `Get-ScheduledTaskInfo -TaskName Einkaufsliste-Externe-Datensicherung` ausfuehren. Letztes Ergebnis muss 0 sein; Zeitpunkt und naechsten Lauf kontrollieren.
- Im geschuetzten lokalen Sicherungsordner die Datei `Abruf.log` auf neue Exportdaten, Fehler und verifizierte SHA-256-Pruefsummen kontrollieren.
- Server: mit dem bestehenden administrativen SSH-Zugang `sudo /usr/local/sbin/einkaufsliste-datensicherung --verify` und `sudo /usr/local/sbin/einkaufsliste-backup-export --verify` ausfuehren.
- Server: `systemctl list-timers --all` und Zustand der beiden Sicherungstimer sowie freie Kapazitaet kontrollieren.
- Bei fehlendem Export zuerst den Serverbestand pruefen. Bei vorhandenem Export und fehlender lokaler Kopie den bestehenden Windows-Aufgabenlauf erneut ausloesen. Danach Ergebnis, Dateigroesse und SHA-256 vergleichen. Nicht blind erneut starten, wenn die Aufgabe noch laeuft.
- Windows-Aufgabe erfordert einen angemeldeten Benutzer und Netzwerkverbindung. Der Abruf beim Anmelden bzw. Starten nach Verfuegbarkeit ist keine Garantie fuer einen laeckenlosen Betrieb.

## Schluesselschutz

Der Server besitzt nur den oeffentlichen GPG-Sicherungsschluessel. Der private GPG-Schluessel und der geschuetzte Wiederherstellungsexport gehoeren ausschliesslich in vertrauenswuerdigen, getrennten privaten Speicher. Zusaetzlich die Passphrase und den Wiederherstellungsexport so verwahren, dass ein Verlust des PCs nicht gleichzeitig alle Kopien und Zugangsdaten vernichtet. Die Passphrase der manuellen Vollsicherung separat sichern. Niemals Schluessel, Passphrasen, produktive Daten, Protokolle mit personenbezogenen Angaben oder entschluesselte Archive in Git aufnehmen.

## Kosten und Verfuegbarkeit

Bestehende Oracle-Always-Free-Konfiguration weiterverwenden. Vor jeder neuen Cloud-Ressource, Tarifumstellung, Speichererweiterung oder Wiederbereitstellung Kosten und Kontingent separat pruefen; keine automatische kostenpflichtige Ersatzinstanz anlegen. Diese Dokumentation ist keine Garantie kuenftiger Anbieterpreise oder Verfuegbarkeit. Der Stand der Freigabe beruht auf den dokumentierten Pruefungen.

Eine regelmaessige isolierte Wiederherstellungsuebung und eine zusaetzliche getrennte Offline-Kopie sind sinnvoll; vorhandene Datentraeger verwenden, keine Anschaffung voraussetzen. Bei echten Kassenzetteln auch Dateianhaenge und Konsistenz zwischen Datenbank und Dateien pruefen.
