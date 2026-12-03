# learning-from-reels

Ein Skill für Claude: Lerne aus den Reels eines öffentlichen Instagram-Accounts zu jedem Thema (Webseiten bauen, Fitnesskurs verkaufen, Diagramme erstellen, Marketing ...) und sammle alles in **einer Wissensdatei pro Thema**, auf die sich Claude bei jeder späteren Arbeit bezieht.

## Was er macht
1. Fragt nach Account, Thema, Auswahl (die viralsten oder neuesten Reels) und Anzahl.
2. Wählt die Reels im Browser aus (Claude in Chrome) und zeigt dir die Auswahl. Erst nach deinem Ja geht es los.
3. Lädt Ton und Video, schreibt mit Whisper ein Transkript und macht alle 1,5 Sekunden ein Bild (Tafeln mit 8 Bildern).
4. Wertet Text und Bilder aus und schlägt Regeln für deine Wissensdatei vor. Nach deinem Ja werden sie eingetragen.

## Installation
1. Lade `learning-from-reels.skill` aus diesem Repository herunter.
2. Füge die Datei in Claude als Skill hinzu (Einstellungen, Bereich Skills; ob und wo das geht, hängt von deiner App-Version und Organisation ab).
3. Du brauchst: die Claude-Desktop-App, die Browser-Erweiterung Claude in Chrome (eingeloggt bei Instagram), einen verbundenen Ordner für deine Notizen und Python 3.9 oder neuer. Die weiteren Programme richtet das Skript beim ersten Lauf selbst ein (Internet nötig).

## Benutzung
Schreibe zum Beispiel: *„Nutze den Skill learning-from-reels. Ich will von dem Account NAME lernen, Thema: Webseiten bauen.“* Starte mit **3 Reels**.

- **Windows:** Claude legt `start.bat` und `reels_lernen.py` in einen Ordner. Doppelklick auf `start.bat`.
- **Mac:** Terminal öffnen und `bash "PFAD/start.command"` eingeben (den Pfad nennt Claude).

Die ausführliche Anleitung steht in `learning-from-reels/assets/Anleitung-Aus-Reels-lernen.pdf`.

## Stand
- **Windows:** Der Ablauf wurde mit einer früheren Fassung der Skripte getestet. Das neue gemeinsame Skript `reels_lernen.py` ist in Prüfung.
- **Mac:** Erste Fassung, noch nicht ausprobiert. Fehlermeldungen und `log.txt` bitte weitergeben.

## Wichtig
- Nur öffentliche Reels, nur die, die du nennst. Alles bleibt auf deinem Rechner.
- Das automatische Herunterladen kann gegen die Nutzungsbedingungen von Instagram verstoßen. Nutze es nur für privates Lernen und auf eigene Verantwortung. Kopiere keine fremden Inhalte und verbreite keine fremden Videos.
- Das Transkript ist automatisch und enthält Hörfehler. Die Aussagen in den Reels sind Behauptungen der Accounts, keine geprüften Ergebnisse.
- Browser-Cookies nutzt der Skill nur, wenn du ausdrücklich Ja sagst.

## Dateien
- `learning-from-reels/SKILL.md`: der Ablauf für Claude
- `learning-from-reels/scripts/`: `reels_lernen.py` (macht alles), `start.bat` (Windows), `start.command` (Mac)
- `learning-from-reels/assets/`: Vorlage für die Wissensdatei und die Anleitung als PDF
- `learning-from-reels.skill`: dasselbe als installierbare Datei (nach Änderungen neu packen)

## Lizenz
MIT, siehe `LICENSE`.
