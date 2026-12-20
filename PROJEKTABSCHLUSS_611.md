# Projektabschluss – Einkaufsliste Online

**Projektverantwortlicher:** Michael Schlicht
**Stand:** 20.12.2026
**Freigegebener Entwicklungsstand:** GitHub main, efb9f0565ca2e74251d931fe4220a14d2957f97c (Phase 6.10)
**Status:** Entwicklungsstand und vorbereitende Online-Bereitstellung freigegeben unter dokumentierten Einschränkungen. Produktive Online-Bereitstellung und Produktionsfreigabe offen.

## Zielerreichung und geprüfter Umfang

| Anforderung | Umsetzung und Nachweis | Restaufgabe |
|---|---|---|
| Anmeldung und Zugriffsschutz | Registrierung lokal, Passwort-Hashing, Sitzungsablauf, CSRF, Login/Logout und Haushaltsrechte in 6.4, 6.9 und 6.10 geprüft | Kontenbereitstellung, Rate-Limits und Sicherheit auf Zielhost |
| Gemeinsame Einkaufslisten | Haushalte, Rollen, Listen anlegen, bearbeiten, löschen, Artikel, Kategorien, Mengen und Status in 6.5 geprüft | Alltagstest mit realen Haushaltsdaten |
| Planung und tatsächliche Einkaufsorte | Geschäfte, geplante und tatsächliche Filialen, Teilmengen in 6.6 geprüft | Reale Standortfreigabe und tatsächlicher Einkauf |
| Kassenbons | JPG/PNG/PDF, OCR, Textprüfung, Abgleich, verbindliche Buchung, Archiv und Ablauf nach 12 Monaten in 6.7 geprüft | Physische Kamera und reale Bons |
| Preis- und Budgetauswertung | Dashboard, Filter, Haushaltsbudget, Excel und CSV in 6.8 geprüft | Reale Auswertung und Laufzeiten auf Zielhost |
| Komfort am Smartphone | Responsive Ansichten, mobile Browser- und Kamerafeldsimulation über HTTPS in 6.9/6.10 geprüft | Samsung S23 Plus über Mobilfunk mit echten Kameraaufnahmen |
| Dauerbetrieb und Fernzugriff | Privates Waitress-Profil, TLS-/Zugriffstests, Linux-systemd-Vorlagen und privates Zugangskonzept in 6.10 vorbereitet | Zielhost wählen, einrichten, verifizieren und produktiv freigeben |
| Datensicherung | Quellcode versioniert; isolierte konsistente SQLite- und Bon-Sicherung mit separater Wiederherstellung in 6.9/6.10 geprüft | Verschlüsselte externe Sicherung, Wiederherstellung am tatsächlichen Host, Timer und Alarmierung |
| Wirtschaftlichkeit | Zusatzkosten der Entwicklung laut bisherigen Berichten 0,00 EUR | Betriebskosten erst nach Hostauswahl bezifferbar |

## Entwicklungs- und Testnachweise

| Phase | Ergebnis |
|---|---|
| 6.1–6.3 | Grundlagen, Architektur und Datenbankstruktur laut Projektstatus abgeschlossen |
| 6.4 | Benutzerverwaltung und Anmeldung abgeschlossen und gesichert |
| 6.5 | Einkaufslisten und Haushalte abgeschlossen (13/13 Abschnitte) |
| 6.6 | Geschäfte und Einkaufsorte abgeschlossen unter Einschränkungen |
| 6.7 | Kassenbons und OCR einschließlich Archiv abgeschlossen unter Einschränkungen |
| 6.8 | Preise, Budget, Dashboard und Exporte abgeschlossen unter Einschränkungen |
| 6.9 | Testphase abgeschlossen (13/13), Commit f6f32e440e42fad5a91f8d26d431f17968a486cf |
| 6.10 | Vorbereitende Online-Bereitstellung abgeschlossen (13/13), Commit efb9f0565ca2e74251d931fe4220a14d2957f97c. Gesamtfreigabe unter Einschränkungen durch Michael Schlicht erteilt. |
| 6.11 | Abschlussprüfung durchgeführt; Gesamtfreigabe nach bestätigter Sicherung ausstehend |

Die letzten 6.10-Berichte dokumentieren 14, 31, 27, 73 und 62 erfolgreiche Kontrollpunkte. Das ergibt 207 dokumentierte Kontrollen einschließlich wiederholter Abschlussprüfungen, keine 207 unabhängigen Testfälle. Der 6.10.11-Lasttest umfasste 120 bestätigte Musterbons, 240 Positionen (453,60 EUR), sechs Sitzungen, 144 GET-Anfragen ohne HTTP-Fehler, sechs Schreibvorgänge, P95 2,108 s und Maximum 2,170 s. Dieser lokale Test ist keine Kapazitätsprognose für den Zielhost. Der 6.10-Abschlussbericht bestätigt 82 Quellcodeprojektdateien im Archiv, Syntax aller 32 Python-Dateien, sauberen Git-Arbeitsbaum und HEAD = origin/main = GitHub main. 0,00 EUR zusätzliche Entwicklungskosten laut Projektprotokoll.

Die Prüfprotokolle und Screenshots liegen im Downloads-Ordner von Michael Schlicht und sind nicht Bestandteil von Git. In der Gesamtabschlussdokumentation werden die Nachweise referenziert; Datenbanken, echte Bons und Geheimnisse verbleiben außerhalb des Repositorys.

## Nutzung und Übergabe

- [BENUTZERHANDBUCH.md](BENUTZERHANDBUCH.md) beschreibt den lokalen Start, die Bedienung und die fachlichen Einschränkungen.
- [BETRIEBSUEBERGABE.md](BETRIEBSUEBERGABE.md) beschreibt Architektur, Datenablage, Betrieb, Sicherung und die offenen Produktionsabnahmen.
- [BETRIEBSKONZEPT_610.md](BETRIEBSKONZEPT_610.md) enthält den Hostingvergleich (Stand 20.12.2026).
- [BETRIEB_610789.md](BETRIEB_610789.md) enthält die technischen Vorlagen und deren Einsatzbedingungen.
- README.md und PROJEKTSTATUS.md enthalten den historischen Entwicklungsverlauf. Der aktuelle Stand steht im README am Anfang und im jeweils letzten Projektstatusabschnitt.

## Abgrenzung der Freigaben

Die Gesamtfreigabe der Entwicklungsphase belegt den lokal getesteten Softwarestand und die versionierte Sicherung. Sie bestätigt keinen produktiven Internetbetrieb oder vollständigen Penetrationstest. Es wurde kein Hostingvertrag abgeschlossen, kein öffentlicher Server eingerichtet, kein tatsächlicher Diensttimer aktiviert und kein physischer Smartphone-Test ausgeführt. Die Freigabe zur produktiven Nutzung muss nach den offenen Arbeiten gesondert erfolgen.

## Phase 6.11 – Abschluss der Entwicklung und Übergabe

Stand 20.12.2026. Michael Schlicht hat die Teilphasen 6.10 und 6.11.1 bis 6.11.3 unter den dokumentierten Einschränkungen freigegeben.

- 6.11.1–3: 36/36 protokollierte Kontrollpunkte bestanden. Zielerreichung, Benutzerhandbuch, technische Betriebsübergabe und Produktionsgrenzen dokumentiert.
- 6.11.4: Abschlussprüfung des freigegebenen Entwicklungsstands, erneute isolierte Bedienprobe einschließlich Datenbankmigration, Anmeldung, Haushalts- und Listenfunktionen, Logout und Integrität.
- 6.11.5: Abschlussdokumentation, geprüftes lokales Quellcodearchiv, Git-Commit der fünf freigegebenen Dokumente und GitHub-Abgleich. Der Erfolg der Sicherung wird ausschließlich im Abschlussprüfbericht bestätigt.
- 243 bisherige protokollierte Kontrollen aus 6.10 und 6.11.1–3 (207 + 36, einschließlich Wiederholungsprüfungen). Keine Aussage über die Anzahl unabhängiger Testfälle im Gesamtprojekt.
- Entwicklungsphase 6: 10 von 11 Teilphasen bereits freigegeben. Nach erfolgreicher 6.11-Abschlussprüfung und ausdrücklicher Gesamtfreigabe durch den Projektverantwortlichen ist die Entwicklungsphase mit 11/11 Teilphasen abgeschlossen.
- Zusatzkosten der bisherigen Entwicklung laut Projektprotokoll: 0,00 EUR. Keine Hostingbuchung, kein produktiver Fernzugriff, keine Produktionsfreigabe.

### Offene Produktionsabnahme

Zielhost und Betriebskosten klären, private HTTPS-Bereitstellung und reale Zugriffsschutzmaßnahmen einschließlich Firewall, ACL und Rate-Limits prüfen, Dienst-/Timer- und Bootprüfung auf dem Zielhost durchführen, externe verschlüsselte Datensicherung mit Rücksicherung und Alarmierung testen, realen Mobilfunk-/Kameratest auf Samsung S23 Plus sowie manuelle Sichtprüfung durchführen. Datenschutz, Sicherheitsrisiken und Betriebsbedingungen abschließend bewerten. Produktionsfreigabe gesondert erteilen. Quellen auf GitHub ersetzen keine fachliche Datensicherung.

### Prüfnachweise

- `Pruefung_61012_61013_20261220_125607_577814.txt` – SHA-256 `5fb2c93a86506cfbed9f438266b40905b650c04e813be36cf58ef87eb8ef008e`
- `Pruefung_6111_6113_20261220_131241_739720.txt` – SHA-256 `2f15ef7c4786369c02404686b4bd500bd82974c18d6f90485576aff75b97a77f`
- Abschlussprüfbericht `Pruefung_6114_6115_20261220_131710_827039.txt` (lokal im Downloads-Ordner).

Gesamtabschlussfreigabe Phase 6.11 und Entwicklungsphase 6 nach erfolgreicher GitHub-Sicherung ausstehend.
