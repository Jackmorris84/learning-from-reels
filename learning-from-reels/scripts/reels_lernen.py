#!/usr/bin/env python3
"""
reels_lernen.py - ein Skript fuer Windows und Mac.

Liest liste.txt (je Zeile: ID [Datum]), laedt Ton und Video der Reels, schreibt mit Whisper ein
Transkript und zieht alle 1,5 Sekunden ein Einzelbild (als Tafeln mit je 8 Bildern).

Aufruf (im Ordner mit liste.txt):
    Windows:  start.bat             (Doppelklick)
    Mac:      bash start.command    (im Terminal)
Optionen:
    --test              nur pruefen, ob Instagram das erste Reel ohne Login herausgibt
    --browser NAME      Cookies dieses Browsers nutzen (firefox, chrome, edge, safari). Nur nach Ja der Person.
    --sprache de        Sprache der Reels (Standard de, "auto" = erkennen lassen)
    --modell small      Whisper-Modell (tiny, base, small, medium)

Alles liegt im Ordner dieser Datei: rohdaten/ (Ton), video/, bilder/ (Tafeln), <Datum>_<ID>.md,
00-alle-transkripte.md, log.txt. Die Programme werden einmal in ~/.reel-transkript-venv eingerichtet.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VENV = Path.home() / ".reel-transkript-venv"
LOG = HERE / "log.txt"
STEP, WIDTH, COLS, ROWS = 1.5, 300, 4, 2  # Sekunden je Bild, Breite, Raster der Tafel


def say(msg=""):
    print(msg, flush=True)
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(str(msg) + "\n")
    except OSError:
        pass


def run(cmd, quiet=False):
    """Startet einen Befehl, gibt die Ausgabe live aus und schreibt sie ins Log. Gibt den Exit-Code zurueck."""
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, encoding="utf-8", errors="replace")
    for line in p.stdout:
        if not quiet:
            say(line.rstrip())
    return p.wait()


def venv_python():
    return VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def bootstrap():
    """Richtet beim ersten Lauf die Programme ein und startet sich dann selbst in der Umgebung neu."""
    if os.environ.get("REELS_IN_VENV") == "1":
        return
    if sys.version_info < (3, 9):
        say("FEHLER: Python 3.9 oder neuer wird gebraucht (python.org). Gefunden: " + sys.version.split()[0])
        sys.exit(1)
    vpy = venv_python()
    if not vpy.exists():
        say("Richte die Programmumgebung ein (einmalig, kann einige Minuten dauern) ...")
        if run([sys.executable, "-m", "venv", str(VENV)]) != 0:
            say("FEHLER: Die Programmumgebung konnte nicht angelegt werden.")
            sys.exit(1)
    say("Pruefe die Programme (yt-dlp, faster-whisper, Pillow) ...")
    if run([str(vpy), "-m", "pip", "install", "--upgrade", "pip", "yt-dlp", "faster-whisper", "pillow"]) != 0:
        say("FEHLER: Die Installation ist fehlgeschlagen (Internetverbindung?). Siehe log.txt.")
        sys.exit(1)
    env = dict(os.environ, REELS_IN_VENV="1", PYTHONIOENCODING="utf-8")
    sys.exit(subprocess.call([str(vpy), str(Path(__file__).resolve())] + sys.argv[1:], env=env))


def read_list():
    path = HERE / "liste.txt"
    if not path.exists():
        say("FEHLER: liste.txt fehlt in diesem Ordner (je Zeile: ID und Datum).")
        sys.exit(1)
    reels = []
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            parts = line.strip().split()
            if parts:
                reels.append((parts[0], parts[1] if len(parts) > 1 else "ohne-datum"))
    if not reels:
        say("FEHLER: liste.txt ist leer.")
        sys.exit(1)
    return reels


def yt(args):
    return [sys.executable, "-m", "yt_dlp", "-q", "--no-warnings"] + args


def find_access(first_id, browser):
    """Sucht den Zugang. Ohne Login zuerst. Cookies nur, wenn die Person sie ausdruecklich erlaubt hat."""
    if browser:
        options = [["--cookies-from-browser", browser]]
    else:
        options = [[]]
        if (HERE / "cookies.txt").exists():
            options.append(["--cookies", str(HERE / "cookies.txt")])
    url = f"https://www.instagram.com/reel/{first_id}/"
    for opt in options:
        say("Teste Zugang: " + (" ".join(opt) if opt else "ohne Login"))
        out = subprocess.run(yt(["--simulate", "--print", "id"] + opt + [url]),
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        if out.returncode == 0 and out.stdout.strip():
            say("OK")
            return opt
    return None


def download(reels, opt):
    raw, vid = HERE / "rohdaten", HERE / "video"
    raw.mkdir(exist_ok=True)
    vid.mkdir(exist_ok=True)
    import time
    for rid, _ in reels:
        url = f"https://www.instagram.com/reel/{rid}/"
        if not [p for p in raw.glob(rid + ".*") if p.suffix.lower() != ".json"]:
            say(f"Lade Ton {rid} ...")
            run(yt(["-f", "bestaudio/best", "--write-info-json", "-o", str(raw / "%(id)s.%(ext)s")] + opt + [url]))
            time.sleep(3)
        if not list(vid.glob(rid + ".*")):
            say(f"Lade Video {rid} ...")
            run(yt(["-f", "bestvideo/best", "-o", str(vid / "%(id)s.%(ext)s")] + opt + [url]))
            time.sleep(3)


def make_sheets(av, video_path, rid, frames_dir):
    """Zieht alle STEP Sekunden ein Bild und legt je COLS*ROWS Bilder auf eine Tafel mit Zeitstempel."""
    from PIL import Image, ImageDraw
    thumbs = []
    with av.open(str(video_path)) as container:
        stream = container.streams.video[0]
        next_t = 0.0
        for frame in container.decode(stream):
            if frame.pts is None:
                continue
            t = float(frame.pts * stream.time_base)
            if t + 1e-6 < next_t:
                continue
            img = frame.to_image()
            img = img.resize((WIDTH, int(img.height * WIDTH / img.width)))
            d = ImageDraw.Draw(img)
            d.rectangle([0, 0, 52, 16], fill=(0, 0, 0))
            d.text((3, 2), f"{t:4.1f}s", fill=(255, 255, 255))
            thumbs.append(img)
            next_t += STEP
    per = COLS * ROWS
    names = []
    for i in range(0, len(thumbs), per):
        chunk = thumbs[i:i + per]
        th = chunk[0].height
        sheet = Image.new("RGB", (COLS * WIDTH, ROWS * th), (30, 30, 30))
        for j, im in enumerate(chunk):
            sheet.paste(im, ((j % COLS) * WIDTH, (j // COLS) * th))
        p = frames_dir / f"{rid}_tafel{i // per + 1:02d}.jpg"
        sheet.save(p, quality=85)
        names.append(p.name)
    return names


def transcribe_and_frames(reels, model_name, language):
    import av
    # Neuere av-Versionen kennen metadata_errors nicht mehr, faster-whisper uebergibt es aber noch.
    _orig = av.open

    def _open(*a, **k):
        k.pop("metadata_errors", None)
        return _orig(*a, **k)

    av.open = _open
    from faster_whisper import WhisperModel

    raw, vid, frames_dir = HERE / "rohdaten", HERE / "video", HERE / "bilder"
    frames_dir.mkdir(exist_ok=True)
    say(f"Lade Whisper-Modell '{model_name}' (beim ersten Mal wird es heruntergeladen) ...")
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    combined = ["# Transkripte", "",
                f"Automatisch erstellt mit Whisper ({model_name}). Kann Fehler bei Namen und Fachbegriffen enthalten.",
                "Datum aus der Instagram-ID abgeleitet.", ""]
    for rid, date in reels:
        md_path = HERE / f"{date}_{rid}.md"
        audio = [p for p in raw.glob(rid + ".*") if p.suffix.lower() != ".json"]
        if not audio:
            say(f"Keine Tondatei fuer {rid} - uebersprungen")
            combined += [f"## {date} - {rid}", "", "(Download fehlgeschlagen)", ""]
            continue
        caption = ""
        info = raw / f"{rid}.info.json"
        if info.exists():
            try:
                caption = (json.loads(info.read_text(encoding="utf-8")).get("description") or "").strip()
            except Exception:
                pass
        if md_path.exists():
            body = md_path.read_text(encoding="utf-8")
        else:
            say(f"Transkribiere {rid} ...")
            try:
                segs, _ = model.transcribe(str(audio[0]), language=language, vad_filter=True)
                text = " ".join(s.text.strip() for s in segs).strip()
            except Exception as exc:
                say(f"FEHLER bei {rid}: {exc!r}")
                combined += [f"## {date} - {rid}", "", f"(Transkription fehlgeschlagen: {exc!r})", ""]
                continue
            body = "\n".join(["---", f"quelle: https://www.instagram.com/reel/{rid}/", f"datum: {date}", "---",
                              f"# Reel {rid} ({date})", "", "## Caption", caption or "(keine)", "",
                              "## Transkript (automatisch)", text or "(kein Text erkannt)", ""])
            md_path.write_text(body, encoding="utf-8")
        videos = list(vid.glob(rid + ".*"))
        if videos and not list(frames_dir.glob(rid + "_tafel*.jpg")):
            say(f"Bilder fuer {rid} ...")
            try:
                say(f"  {len(make_sheets(av, videos[0], rid, frames_dir))} Tafeln")
            except Exception as exc:
                say(f"FEHLER bei Bildern {rid}: {exc!r}")
        combined += [f"## {date} - {rid}", "", body.split("---", 2)[-1].strip(), ""]
    (HERE / "00-alle-transkripte.md").write_text("\n".join(combined), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Reels laden, transkribieren, Bildtafeln erzeugen")
    ap.add_argument("--test", action="store_true", help="nur den Zugang zum ersten Reel pruefen")
    ap.add_argument("--browser", default="", help="firefox, chrome, edge oder safari (nur nach Ja der Person)")
    ap.add_argument("--sprache", default="de", help="Sprache der Reels, auto = erkennen")
    ap.add_argument("--modell", default="small", help="Whisper-Modell")
    args = ap.parse_args()

    bootstrap()
    say(f"--- Lauf gestartet ({sys.platform}) ---")
    reels = read_list()
    opt = find_access(reels[0][0], args.browser)
    if opt is None:
        say("FEHLER: Instagram gibt das Reel ohne Anmeldung nicht heraus.")
        say("Moeglichkeiten: 1) Claude fragen, ob Browser-Cookies erlaubt sind (dann mit --browser firefox/chrome/safari),")
        say("2) eine cookies.txt in diesen Ordner legen, 3) ein anderes oeffentliches Reel waehlen.")
        sys.exit(1)
    if args.test:
        say("Test bestanden. Der Zugang funktioniert.")
        return
    download(reels, opt)
    transcribe_and_frames(reels, args.modell, None if args.sprache == "auto" else args.sprache)
    say("")
    say("FERTIG. Sag Claude Bescheid: die Dateien liegen in diesem Ordner.")


if __name__ == "__main__":
    main()
