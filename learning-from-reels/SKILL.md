---
name: "learning-from-reels"
description: "Lernt aus Instagram-Reels eines beliebigen Accounts zu jedem Thema: Videos auswählen, transkribieren, Bilder auswerten und die Learnings als MD-Notiz ablegen."
---

# Learning from Reels

Ziel: Aus den Reels eines öffentlichen Instagram-Accounts lernen, egal zu welchem Thema (Webseiten, Diagramme, Kurse, Marketing, Fitness, Rezepte und so weiter), und das Ergebnis als Markdown-Notiz ablegen. Sprache: die der Person, im Zweifel Deutsch.

## 0. Zuerst nachsehen, was es schon gibt
Bevor du antwortest, prüfe im Vault oder Notizordner der Person (zum Beispiel Obsidian) oder im Claude-Projekt, ob es zu dem Account oder Thema schon Notizen gibt. Wenn ja, ergänze sie, statt neu anzufangen. Alles Erarbeitete wird als Notiz abgelegt, nicht nur im Chat.

### Die Wissensdatei (eine Datei pro Thema, nicht pro Lauf)
Alles Gelernte zu einem Thema (zum Beispiel Webseiten bauen, Fitnesskurs verkaufen, Diagramme erstellen) landet in **einer** Datei, dem Regelbuch des Themas. Sie ist die Datei, auf die sich die Person und Claude immer beziehen. Die Videos selbst (Transkripte, Quellennotizen) sind nur Zulieferer.

1. **Frage zuerst:** "Gibt es zu diesem Thema schon eine Datei, auf die du dich immer beziehst (Regelbuch, Playbook, Wissensnotiz)?" Wenn ja: Pfad geben lassen oder selbst suchen, ganz lesen und mit ihr arbeiten. Nie eine zweite Datei zum gleichen Thema anlegen.
2. **Gibt es keine:** Biete an, eine anzulegen. Schlage den Namen `<Thema>-Regelbuch.md` vor und frage, wo sie liegen soll: im Notizordner oder Projektordner der Person, sonst als Dokument im Claude-Projekt, sonst als Datei zum Herunterladen. Lege mit der Person 6 bis 10 **Bereiche** fest, die zum Thema passen (Webseiten zum Beispiel: Aufbau, Farben, Schrift, Fotos, Buttons, Texte, Vertrauen, Kontakt, Technik; Fitnesskurs zum Beispiel: Zielgruppe, Kursaufbau, Angebot und Preis, Verkaufsseite, Videos, Community).
3. **Aufbau der Datei** (Vorlage zum Kopieren: `assets/regelbuch-vorlage.md`):
```
# <Thema>-Regelbuch
Zweck: Die eine Datei, die Claude vor jeder Arbeit zu <Thema> liest. Stand: <Datum>
Vorrang: 1. Vorgaben der Person im Auftrag · 2. [E]-Regeln · 3. [R]-Regeln
[E] = eigene Erfahrung oder von der Person bestätigt · [R] = Anregung aus einem Video, ungeprüft · [Ü] = Übertragung durch Claude
## <Bereich 1>
- [R] Regel in einem Satz. *(Quelle)*
## <Bereich 2> ...
## Noch keine Learnings
<Bereiche ohne Wissen>
## Quellen
<Verweise auf die Quellennotizen>
```
Eine Zeile pro Regel, Details stehen in den Quellennotizen. So bleibt die Datei kurz genug, dass Claude sie jedes Mal ganz liest.
4. **Damit sie immer gelesen wird:** Gib der Person einen fertigen Satz zum Einfügen in ihre Projektanweisungen oder `CLAUDE.md`, zum Beispiel: "Lies vor jeder Arbeit zu <Thema> die Datei <Pfad> und befolge sie nach dem dort genannten Vorrang." Schreibe nie selbst in `.claude`.

## 1. Fragen (kurz, mit AskUserQuestion oder in einem Satz)
1. Account (Handle oder Link).
2. Wofür lernst du? Das Thema und das Ziel (zum Beispiel "Webseiten für Restaurants bauen", "Diagramme erstellen", "einen Kurs aufbauen"). Danach richtet sich die Gliederung der Notiz.
3. Von welchen Videos soll ich lernen? Vorschläge: die N viralsten, die N neuesten, oder einzelne Links.
4. Wie viele (N)?
5. Wissensdatei: Gibt es zu diesem Thema schon eine Datei, auf die du dich immer beziehst, und wo liegt sie? Wenn nicht, lege sie an (siehe Abschnitt 0) und frage, wo sie liegen soll. Schlage einen passenden bestehenden Ordner vor, wenn du einen findest.
Wenn die Person nur spricht und keinen Bildschirm sieht, stelle die Fragen in Worten, nie als Karte oder Formular.

## 2. Videos auswählen
- Öffne das Profil (Reels-Reiter) mit Claude in Chrome (die Person ist dort meist schon eingeloggt) und sammle die `/reel/<ID>/`-Links durch Scrollen. Das Raster ist virtualisiert, also beim Scrollen laufend sammeln.
- "Viral" = höchste Aufrufzahl, die im Raster steht (Zahl wie `41.900` oder `1,2 Mio.`). Gepinnte Reels stehen oben und sind nicht die neuesten. Fehlen Zahlen, nimm Likes aus `og:description` und sage das.
- "Neueste": nach Hochladezeit sortieren, nicht nach Rasterposition. Die Zeit steckt in der ID: Shortcode als Base64 (`A-Za-z0-9-_`) lesen, `media_id >> 23` ergibt Millisekunden seit 1314220021721 (24.08.2011). Datumsangaben in `og:description` können abweichen.
- Caption und Likes per `fetch('/reel/<ID>/')` im Seitenkontext aus `<meta property="og:description">` lesen. Einen immer gleichen Textbaustein in der Caption nicht als Inhalt werten.
- Zeige der Person die Auswahl (ID, Datum, Aufrufe) und starte erst nach ihrem Ja.

## 3. Ton herunterladen und transkribieren
Der Skill bringt ein fertiges Skript für **Windows und Mac** mit, du schreibst keines neu: `scripts/reels_lernen.py` (Python, macht alles), dazu die Startdateien `scripts/start.bat` (Windows) und `scripts/start.command` (Mac). Es lädt Ton und Video, transkribiert mit Whisper, zieht die Bildtafeln (Schritt 4) und schreibt je Reel eine `.md`, eine Sammeldatei `00-alle-transkripte.md` und eine `log.txt`. Programme (yt-dlp, faster-whisper, Pillow) richtet es beim ersten Lauf selbst in `~/.reel-transkript-venv` ein. Vorhandene Dateien überspringt es.

1. **System prüfen:** `get_device_info` zeigt die Plattform (Windows oder macOS). Prüfe auch, ob `device_bash` startet. Läuft es, führe das Skript direkt dort aus (`python3 reels_lernen.py` im Arbeitsordner, unter Windows `python`). Meldet es "Workspace unavailable" (der Linux-Teil der Desktop-App läuft nicht, die Computersteuerung darf in Terminals nicht tippen), nimm den Weg über die Startdatei.
2. **Arbeitsordner:** Lege in einem normalen Ordner der Person einen Unterordner an (nie in `.claude`, dort ist Schreiben gesperrt), zum Beispiel `<Ordner>/<account>/`. Schreibe dort `liste.txt` (je Zeile `<ID> <Datum>`) und lege `reels_lernen.py` sowie die passende Startdatei hinein. Kopiere die Dateien aus dem Skill-Ordner `scripts/` zuerst nach `/mnt/user-data/outputs/`, dann mit `device_commit_files` auf den Rechner. Warte vorher ein paar Sekunden, prüfe danach mit `device_stage_files` oder `device_list_dir` die Dateigröße (eine zu früh übertragene Datei kann veraltet ankommen).
3. **Windows:** Sag der Person, sie soll `start.bat` im Arbeitsordner doppelklicken.
   **Mac:** Die Datei ist nicht ausführbar, deshalb Terminal öffnen und eingeben: `bash "<Arbeitsordner>/start.command"` (den echten Pfad einsetzen). Das ist die erste Fassung und am Mac noch nicht getestet: Bei Problemen die Meldung aus dem Terminal oder `log.txt` zeigen lassen.
4. **Warten:** Beim allerersten Lauf dauert das Einrichten einige Minuten und braucht Internet, danach etwa 1 Minute pro Reel. Das Ende erkennt man an "FERTIG" im Fenster. Die Person sagt dann kurz Bescheid.
5. **Ergebnis holen:** `device_stage_files` für `00-alle-transkripte.md`, die Bildtafeln in `bilder/` und bei Problemen `log.txt`.
6. **Zugang:** Öffentliche Reels gingen ohne Login. Verweigert Instagram den Zugang, sagt das Skript es. Browser-Cookies nutzt du nur nach ausdrücklichem Ja der Person (`start.bat --browser firefox` oder `bash start.command --browser safari`), oder die Person legt eine `cookies.txt` in den Ordner.
7. **Optionen:** `--test` prüft nur den Zugang, `--sprache auto` lässt die Sprache erkennen, `--modell medium` nimmt ein genaueres, langsameres Modell.
8. Bekannter Fehler `metadata_errors` (neue `av`-Versionen mit faster-whisper) ist im Skript schon abgefangen. Startdateien nur mit ASCII-Zeichen schreiben, Umlaute zerstören sie unter Windows.

## 4. Bilder alle 1 bis 2 Sekunden
- Das mitgelieferte Skript lädt zusätzlich das Video und zieht Einzelbilder alle 1,5 s (mit PyAV und Pillow, kein ffmpeg nötig). Brauchst du es ohne das Skript: `ffmpeg -vf fps=1/1.5`.
- Verkleinere auf etwa 300 px Breite und lege je 8 Bilder (4 × 2) mit Zeitstempel zu einer Übersichtstafel zusammen. So bleiben Untertitel und Farbkarten lesbar, und es sind nur wenige Bilder zum Lesen (ein 30-Sekunden-Reel ergibt etwa 3 Tafeln).
- Dieser Schritt wurde erprobt (3 Reels, eingeblendete Untertitel und Farbkarten waren lesbar). Scheitert er trotzdem, sage das offen und arbeite mit Transkript und Stichproben weiter (im Browser das Video auf eine Zeit setzen, pausieren, Ausschnitt vergrößern).
- Die Bilder zeigen eingeblendeten Text, Bildschirmaufnahmen und Gezeigtes. Das steht nicht im Transkript.

## 5. Auswerten
- Lies jedes Transkript ganz und ordne es den Bildern zu.
- Trenne in der Notiz: was gesagt wird, was zu sehen ist, was deine Einordnung ist.
- Das Transkript ist automatisch und enthält Hörfehler (Marken, Fachwörter, Namen). Lies sinngemäß, markiere Unsicheres mit "vermutlich" und erfinde keine Namen.
- Die Aussagen sind Behauptungen des Accounts. Nenne keine Zahlen oder Ergebnisse, die nicht im Video stehen, und schreibe das so in die Notiz.
- Fasse mit eigenen Worten zusammen, keine langen wörtlichen Auszüge.
- Wenn ein Reel nur auf einen Kommentar-Trigger hinweist ("Kommentiere X für die Anleitung"), halte fest, dass der eigentliche Inhalt nicht im Reel steht.

## 6. Ergebnis ablegen
- **Wissensdatei zuerst:** Lies die Wissensdatei des Themas ganz. Leite aus den Learnings Vorschläge ab (Bereich · Regel in einem Satz · Quelle · Markierung [R]) und zeige sie der Person. Nach ihrem Ja trägst du sie in den passenden Bereich derselben Datei ein: nur die betroffenen Zeilen ändern, nichts doppeln (steht die Regel schon da, ergänze die neue Quelle), die Datei kurz halten. Widerspricht eine neue Regel einer vorhandenen, nenne beide und lass die Person entscheiden.
- Quellennotiz: `<Account> Learnings zu <Thema>.md` im selben Ordner (oder Unterordner `Quellen`), mit Kopf (Quelle, Stand, Hinweis zur Verlässlichkeit), einer Gliederung nach den Bereichen der Wissensdatei, einer Tabelle der ausgewerteten Videos und einem Abschnitt "Übertragen auf dein Vorhaben", klar als eigene Einordnung markiert. Die Wissensdatei verlinkt darauf unter "Quellen".
- Transkript-Notiz: `<Account> Transkripte.md` mit den Volltexten, im selben Ordner und von der Quellennotiz verlinkt.
- Wikilinks nur auf Notizen, die die Regeln des Ordners erlauben (bei Vaults oft: nur im selben Ordner). Lies dafür eine vorhandene `CLAUDE.md` im Ordner.
- Schreibe nie in `.claude`. Brauchst du dort einen Verweis (zum Beispiel in einer Skill-Datei), gib der Person den fertigen Absatz zum Einfügen und sage genau, wo.
- Prüfe nach dem Schreiben mit `device_list_dir`, ob die Dateien da sind und die Größe stimmt.

## 7. Abschluss
Nenne in zwei bis drei Sätzen, welche Notizen entstanden sind, welche Zeilen neu in der Wissensdatei stehen, was unsicher ist und was offen blieb. Weise zuletzt darauf hin, wie die Wissensdatei künftig automatisch gelesen wird (der Satz für die Projektanweisungen aus Abschnitt 0).

## Grenzen
- Nur öffentliche Reels, nur die, die die Person genannt hat.
- Nichts an Dritte schicken, keine Reels weiterverbreiten. Heruntergeladene Rohdaten bleiben lokal.
- Keine Browser-Cookies ohne ausdrückliches Ja.
- Das automatische Herunterladen kann gegen die Nutzungsbedingungen der Plattform verstoßen. Weise die Person einmal darauf hin: nur für privates Lernen, auf eigene Verantwortung.