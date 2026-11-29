#!/bin/sh
# Fünfte Runde (29.11.2026): Tonart-Tabelle – im alten Bild hatte der Steg nur 4 Stifte. Motiv ohne Saiten.
G="$HOME/.claude/skills/bild-generieren/scripts/generate.py"
OUT="D:/Claude/HarmoniChords Website/_imggen"
python "$G" "closed black hard-shell guitar case lying on a warm wooden floor, a small closed rectangular metal tin box beside it, soft window light from the side, top-down view, minimal composition, no text, no logos, no labels" --format 3:2 --count 2 --out "$OUT" --name harmonica_guitar_key_chart_c
