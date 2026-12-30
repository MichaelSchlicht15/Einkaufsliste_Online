# Abschlussbericht Phase 13.6 - Free-Tier-Langzeitrisiken

Pruefdatum: 30.12.2026.
Status: Technisch geprueft; formelle Gesamtabschlussfreigabe ausstehend.

## 1. Technische Nachweise

- Phase 13.5 bereits freigegeben.
- 31 von 31 synthetischen Selbsttests bestanden (Exit 0).
- Freigegebene Pruefskripte anhand SHA-256 abgeglichen; Schluesseldateien vorhanden.
- GnuPG 2.4.9 aus vorhandener Git-Installation aufrufbar; kein Neuinstallieren.
- Windows-Aufgabe: Ready, letzter Exit 0, keine gemeldeten verpassten Laeufe.
- Letzter Abruf: 30.12.2026 09:17:04; naechster geplanter Lauf: 31.12.2026 08:00.
- Sieben verschluesselte Tagesarchive (24.12. bis 30.12.2026):
  Groesse und SHA-256 stimmen jeweils mit publizierten OCI-Exportmetadaten ueberein.
- Solltag 30.12.2026 vorhanden; kein Archiv erneut heruntergeladen.
- Keine Wiederanlaufhinweise im Pruefskript; Exit 0.
- Vor Dokumentationsaenderung: Arbeitsverzeichnis sauber; lokaler HEAD und
  GitHub main identisch: 1417e3da38aa3f2a3ac981468702013f6d5ad5b0.

## 2. Manuelle OCI-Pruefung am 30.12.2026

Quelle: vom Betreiber gezeigte OCI-Konsolen-Screenshots.

- Instanz einkaufsliste-online, Region Frankfurt, Status Running.
- Monitoring vom 23.12. bis 30.12.2026: CPU sehr niedrig (ueberwiegend unter
  1 Prozent, dargestellte Spitzen unter 3 Prozent); Speicher etwa 28-48 Prozent.
- Netzwerkdurchsatz niedrig; Diagramme zeigen Bytes pro Sekunde, keinen
  direkt nachgewiesenen prozentualen Auslastungswert.
- CPU-Diagramm zeigt aggregierte Mittelwerte, kein exaktes 95. Perzentil.
- Einzelne negative Ratenwerte am 27./28.12. sind nicht als Ausfallnachweis
  zu werten. Ursache nicht abschliessend nachgewiesen.
- Hinweis auf moeglich fehlende Unterstuetzung fuer Custom Logs; kein
  zusaetzliches Cloud-Logging eingerichtet.
- Kostenloser Tier-Kontohinweis sichtbar; kein Upgrade vorgenommen.
- Cost Analysis 01.12.-30.12.2026: angezeigte Kosten 0,00 EUR
  (Compute, Block Storage, Telemetry und Virtual Cloud Network).
- Announcements, Root-Compartment, angezeigte letzte 7 Tage: 0 erforderliche
  Massnahmen, 0 geplante Wartungen, 0 sonstige Meldungen; Status operational.

## 3. Langzeitrisiko

Oracle kann wenig genutzte Always-Free-Instanzen zurueckfordern.
Laut Oracle-Dokumentation gelten ueber sieben Tage CPU-P95 unter 20 Prozent
und Netzwerkauslastung unter 20 Prozent; das Speicherkriterium unter
20 Prozent gilt nur fuer A1-Instanzen, nicht fuer unseren AMD-Micro-Server.

Quelle: https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm

Bewertung: erhoehtes langfristiges Rueckforderungsrisiko wegen geringer
Auslastung. Keine konkrete Abschaltungsankuendigung im geprueften
Konsolenausschnitt. Exakte Anbieterklassifikation nicht nachgewiesen.

## 4. Gegenmassnahmen und Grenzen

- Bestehende taegliche verschluesselte externe Sicherungen und lokale
  Betriebsueberwachung beibehalten; OCI-Mitteilungen regelmaessig kontrollieren.
- GitHub-Codebestand aktuell halten; keine privaten Daten, Archive, Schluessel
  oder Rohprotokolle in den Dokumentationscommit aufnehmen.
- Kein Lastgenerator, keine neuen Cloud-Ressourcen, kein Konto-Upgrade,
  keine Softwareinstallation, kein Neustart durch dieses Paket.
- Keine Garantie dauerhafter Verfuegbarkeit oder zukuenftiger Kostenfreiheit.
  Oracle-Kostenanzeige kann laut Konsole etwa 24 Stunden nachlaufen.
- SHA-256-Abgleich ist kein Nachweis einer aktuellen Entschluesselung oder
  erfolgreichen Wiederherstellung; diese wurde hier nicht ausgefuehrt.
- Der heutige Abruf ist aktuell; minutengenaue Einhaltung der Zeitplanung
  ist nicht nachgewiesen. Keine externen Ausfallnotifications neu eingerichtet.
- Analyse und Dokumentation sind kein Ersatz fuer eine Wiederanlaufprobe.

## 5. Weitere Planung

Nach formeller Gesamtfreigabe: Phase 13.7 mit 50 bereits freigegebenen
Standardkategorien. Danach Phase 14 mit Notfall- und Wiederherstellungsplan
bei Serverabschaltung. Weiterhin keine zusaetzlichen Kosten vorgesehen.

Dieses Dokumentationspaket aendert ausschliesslich README.md,
PROJEKTSTATUS.md und diesen Bericht. Kein produktiver Rollout.
Die erfolgreiche GitHub-Sicherung ist durch die abschliessende Terminalausgabe
nachzuweisen. Formelle Betreiberfreigabe bleibt separat erforderlich.
