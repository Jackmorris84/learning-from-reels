#!/bin/bash
# Start unter macOS (und Linux). Im Terminal:  bash start.command
cd "$(dirname "$0")" || exit 1
if command -v python3 >/dev/null 2>&1; then
  python3 reels_lernen.py "$@"
else
  echo "FEHLER: Python 3.9 oder neuer wurde nicht gefunden."
  echo "Bitte Python von python.org installieren (oder im Terminal: xcode-select --install) und dann nochmal starten."
fi
echo
read -r -p "Zum Schliessen die Eingabetaste druecken ... " _
