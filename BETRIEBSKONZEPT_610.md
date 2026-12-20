# Phase 6.10.4 – Betriebskonzept (Stand 20.12.2026)

Ziel: privater Zugriff für Michael und berechtigte Angehörige, möglichst ohne Hostinggebühr, auch bei ausgeschaltetem Arbeits-PC. Keine öffentliche Registrierung. PC und Android sollen über einen HTTPS-Endpunkt zugreifen können.

| Variante | Angebot / Kosten | Grenzen und Bewertung |
|---|---|---|
| Heimserver + Tailscale Personal | 0 USD/Monat für Tailscale (bis zu 6 Benutzer) | Geeignet für einen bereits vorhandenen, durchgehend laufenden Rechner. Strom/Hardware berücksichtigen. Bei ausgeschaltetem Host kein Zugriff. |
| Oracle Cloud Always Free + privater Zugang | Always-Free-Ressourcen ohne laufende Gebühr im Rahmen des Kontingents, bis zu 200 GB kombinierter Blockspeicher | Verfügbarkeit und Eignung der VM, OCR-Abhängigkeiten und Konto prüfen. Inaktive Instanzen können zurückgefordert werden, keine zugesicherte dauerhafte Verfügbarkeit. |
| PythonAnywhere Beginner | 0 USD/Monat, 512 MiB, 1 Worker | Web-App läuft nach einem Monat ab, eingeschränkter CPU-/Speicherrahmen. OCR und vollständige Abhängigkeiten gesondert prüfen. Nur Pilot mit Testdaten. |
| Render Free | 0 USD/Monat | Ephemerer Speicher und Ruhemodus. Für die aktuellen SQLite-Datenbanken und Bondateien ungeeignet. |
| Render Starter + SSD | ab 7 USD/Monat plus 0,25 USD je GB/Monat, z.B. 9,50 USD für 10 GB | Speicher persistent; 512 MB RAM können für OCR knapp sein. Steuern, Backups, Währung und zusätzliche Ressourcen prüfen. |

Empfehlung: produktiven Betrieb auf einem einzelnen dauerhaften Host mit lokalem SQLite-Speicher vorbereiten. Kostenloser Pilot auf einer geeigneten Always-Free-VM nur nach Prüfung von Verfügbarkeit, Paketkompatibilität und Wiederherstellung. Bei ausbleibender Verfügbarkeit ist ein existierender Heimserver die kostenarme Alternative, eine gemietete VM die Alternative für mehr Verfügbarkeit bei ausgeschaltetem PC. Noch keine Bestellung. Keine Garantie für dauerhaft kostenfreien 24/7-Betrieb.

## Speicher und Betrieb

- Code und Daten getrennt, Datenordner auf persistentem lokalem Dateisystem (kein synchronisiertes OneDrive-Verzeichnis, keine Netzwerkfreigabe für SQLite).
- Hauptdatenbank `instance/einkaufsliste.db`, Budgetdatenbank `instance/monatsbudget.sqlite3`, Originalbons `instance/bons/` gemeinsam berücksichtigen. Uploads/Exporte/Logs/Backups zusätzlich inventarisieren. Aufbewahrung der Bons wie bisher zwölf Monate.
- Speicherbedarf aus tatsächlicher Anzahl und Dateigröße bestimmen. Beispiel: 100 Bons je Monat × 2 MiB × 12 Monate = 2400 MiB allein für die Bons, plus Datenbanken, Programme und Sicherungen.
- Ein App-Prozess, begrenzte parallele Threads, Migrationen im Wartungsfenster; keine automatische Migration bei Serverstart. Betriebssystem-Zugriffsrechte, freier Speicher, Update- und Wiederanlaufkonzept vor Nutzung prüfen.
- Geheimnisse auf dem Host außerhalb von Git verwalten. Vollständige Sicherungen getrennt vom Betriebsdatenträger verschlüsselt ablegen; Wiederherstellung testen. Phase 6.10.8.
- Privater Zugriff per Tailscale Serve oder gleichwertigem kontrolliertem HTTPS-Proxy. Firewall: Backend nur 127.0.0.1, kein öffentlicher Backend-Port, keine öffentliche Funnel-Freigabe. Proxy muss HTTPS und Host prüfen, eingehende Proxy-Header verwerfen und X-Forwarded-Proto selbst setzen. Tailscale-Zugriffsregeln auf berechtigte Geräte und Benutzer beschränken. App-Login bleibt zusätzlich erforderlich.
- `serve_private.py` ist ein separates Betriebsprofil. Die vorhandene lokale Flask-App bleibt unverändert. Im privaten Profil muss ein vorhandener Datenbestand, ein expliziter absoluter Datenordner, ein starker SECRET_KEY (mindestens 32 Zeichen), SESSION_COOKIE_SECURE=true und EINKAUFSLISTE_PRIVATE_HOST konfiguriert sein. Keine Selbstregistrierung; Konten vorab kontrolliert anlegen. Der bisherige Registrierungslink kann noch angezeigt werden, der Endpunkt liefert im privaten Profil 403.
- Vor öffentlichem oder privatem Fernzugriff: TLS-Zertifikate/Proxy-Verhalten auf Zielhost, Kontenverwaltung, Rate-Limits, Dienststart, Updateprozess, Rechte, Sicherung und Wiederanlauf verifizieren. Keine produktive Sicherheitsfreigabe durch lokale Tests.

## Quellen (Abruf 20.12.2026)

- https://tailscale.com/pricing
- https://tailscale.com/docs/features/tailscale-serve
- https://docs.oracle.com/de-de/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- https://help.pythonanywhere.com/pages/FreeAccountsFeatures/
- https://render.com/docs/disks
- https://render.com/docs/faq
- https://render.com/pricing
- https://flask.palletsprojects.com/en/stable/deploying/proxy_fix/
