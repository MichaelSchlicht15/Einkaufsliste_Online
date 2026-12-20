# Benutzerhandbuch – Einkaufsliste Online

Stand 20.12.2026 | Michael Schlicht

Die Anwendung kann im freigegebenen Entwicklungsstand lokal mit synthetischen Testdaten genutzt werden. Produktive Online-Nutzung und physische Smartphone-Tests sind noch offen.

## 1. Lokaler Start auf Windows

Voraussetzung ist das vorhandene Projekt unter C:\Users\schli\OneDrive\Documents\Einkaufsliste_Online, der installierte Python-Interpreter in .venv und die bereits eingerichtete vertrauliche .env außerhalb des Projekts. Den aktuellen Datenordner nicht ohne eine geprüfte Sicherung ändern. Die bisherige lokale Umgebung muss SESSION_COOKIE_SECURE=false verwenden. Nie im privaten HTTPS-Profil auf false wechseln.

Im VS-Code-Terminal:

```powershell
Set-Location "$env:USERPROFILE\OneDrive\Documents\Einkaufsliste_Online"
& ".\.venv\Scripts\python.exe" -m flask --app app run --host 127.0.0.1 --port 5000 --no-debug
```

Danach http://127.0.0.1:5000 im Browser öffnen. Beenden mit Strg+C. Der Entwicklungsserver ist nur lokal gedacht. Nicht auf 0.0.0.0 binden und keinen Router-Port freigeben. Bei bereits laufendem Server keine zweite Instanz mit derselben Datenbank starten.

Für die erstmalige Einrichtung auf einem neuen Rechner siehe BETRIEBSUEBERGABE.md. Keine Migration auf einem vorhandenen Datenbestand ohne geprüfte Sicherung.

## 2. Anmeldung und Haushalt

1. Auf der Startseite registrieren (nur in der lokalen Entwicklungsanwendung erlaubt). Vorname, Nachname, E-Mail und ein starkes Passwort eingeben; Mindestlänge zwölf Zeichen.
2. Anmelden und den geschützten Benutzerbereich öffnen.
3. Mein Haushalt öffnen und einen Haushalt einrichten oder einen bestehenden auswählen.
4. Mitgliederberechtigungen im Haushalt über die Mitgliederverwaltung zuordnen. Nur dafür berechtigte Haushaltsadministratoren dürfen administrative Funktionen nutzen.
5. Mit Abmelden die Sitzung verlassen. Nach 30 Minuten Inaktivität oder spätestens zwölf Stunden wird die Sitzung beim nächsten dynamischen Zugriff beendet.

Im späteren privaten Profil bleibt die App-Anmeldung erforderlich, die öffentliche Selbstregistrierung ist gesperrt. Berechtigte Konten müssen kontrolliert bereitgestellt werden. Das Verfahren ist vor Produktion zu prüfen.

## 3. Einkaufsliste und Stammdaten

1. Einkaufslisten im gewünschten Haushalt öffnen.
2. Eine neue Liste mit Name und optionalem Datum und Notiz anlegen.
3. Artikel und Kategorien verwalten und gewünschte Artikel mit Menge und Einheit zur Liste hinzufügen.
4. Ein geplantes Geschäft angeben. Beim Einkauf den tatsächlichen Einkaufsort und gekaufte Teilmengen erfassen. Teilkäufe in unterschiedlichen Filialen sind möglich.
5. Einkaufsstatus, Mengen und erledigte Positionen prüfen. Listen können bearbeitet und entsprechend den vorhandenen Schutzregeln gelöscht werden.

Für gemeinsam genutzte Haushalte nur berechtigte Mitglieder aufnehmen. Listen und Einkaufsdaten fremder Haushalte sind geschützt.

## 4. Kassenbons und OCR

1. Im gewählten Haushalt Kassenbons öffnen.
2. Eine JPG-, JPEG-, PNG- oder PDF-Datei auswählen. Das Kamerafeld ist für ein Foto vorgesehen. Grenzen: maximal 10 MiB, fünf PDF-Seiten und 20 Megapixel je Bild.
3. Foto/PDF auslesen und speichern. Bilder und Scans benötigen Tesseract mit deutschem Sprachmodell.
4. Erkannten Text, Artikel, Mengen, Einheiten, Preise und Gesamtsumme sorgfältig mit dem Original vergleichen. Die Erkennung ist regelbasiert und kann Fehler enthalten.
5. Bon abgleichen öffnen, Liste und Filiale wählen, Zuordnungen und Zusatzkäufe prüfen. Vorschau erstellen.
6. Bei Änderungen erneut eine Vorschau erzeugen. Übermengen ausdrücklich bestätigen.
7. Erst Bon verbindlich buchen übernimmt die Zuordnungen in den Einkaufsbestand. Die nachträgliche Stornierung verbindlich bestätigter Bons ist bisher nicht vorgesehen. Vor dem Buchen besonders sorgfältig prüfen.

Die Originaldateien und erkannten Inhalte sind im Haushalt zugriffsgeschützt. Mitglieder des Haushalts können sie einsehen.

## 5. Bonarchiv, Preisübersicht und Budget

Im Bonarchiv lassen sich gespeicherte Bons anzeigen und Originale abrufen. Die Aufbewahrung beträgt zwölf Kalendermonate ab Upload. Beim ersten Zugriff und anschließend bei Nutzung etwa stündlich erfolgt die Ablaufprüfung. Ohne laufende App geschieht sie beim nächsten Zugriff. Die bisher gewählte Variante B entfernt nach Ablauf auch zugehörige Positionen, OCR-Daten und Kaufzuordnungen; gebuchte Mengen können dadurch zurückgehen. Ausgelagerte Downloads und Sicherungen müssen separat entsprechend ihrer Frist behandelt werden.

Das Preis-Dashboard wertet bestätigte EUR-Bons aus. Zeitraum, Filiale, Kategorie, Artikel, Rabatte und Zusatzkäufe lassen sich über die vorhandenen Filter auswählen. Haushaltsadministratoren können ein Monatsbudget verwalten. Die Ampel: unter 70 % grün, ab 70 % gelb, ab 90 % orange, ab 100 % rot. Filter ändern die Budgetberechnung nicht. Bons ohne Einkaufsdatum bleiben bei der Budgetberechnung außen vor.

Die Auswertungen können als Excel-Datei (neun Tabellenblätter) oder CSV exportiert werden. Die CSV nutzt UTF-8 mit BOM, Semikolon und Dezimalkomma. Exportdateien sind privat zu speichern und regelmäßig zu löschen.

## 6. Störungen

| Symptom | Maßnahme |
|---|---|
| Startseite nicht erreichbar | Terminalausgabe prüfen, laufenden lokalen Server kontrollieren, Adresse 127.0.0.1:5000 prüfen |
| Anmeldung führt erneut zur Anmeldung | Browser-URL und Sitzungsablauf prüfen; lokal false, privat über HTTPS true für SESSION_COOKIE_SECURE |
| OCR meldet Fehler | Lesbarkeit, PNG/JPEG/PDF, Größenlimits und Tesseract-Sprachmodell Deutsch prüfen |
| Summe stimmt nicht | Originalbon vergleichen und Vorschau korrigieren; noch nicht verbindlich buchen |
| Zugriff verweigert | Richtigen Haushalt und Mitgliedschaft prüfen; Schutz nicht umgehen |
| Datenbankfehler | App beenden, Protokoll und geprüfte Sicherung kontrollieren; keine Produktivdatenbank löschen |
| Mobiler Fernzugriff fehlt | Zielhost und privaten HTTPS-Zugang gemäß BETRIEBSUEBERGABE.md einrichten; derzeit offen |

Die lokale technische Entwicklung ist mit Musterbons geprüft. Ein produktiver Zugriff von unterwegs ist erst nach der gesonderten Host- und Sicherheitsabnahme vorgesehen.
