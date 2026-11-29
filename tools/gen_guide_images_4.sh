#!/bin/sh
# Vierte Runde (29.11.2026): Kapo-Bild – Inhaber: Gitarre hat 6 Saiten und 6 Mechaniken. Detailaufnahme ohne Kopfplatte,
# damit keine Mechaniken gezählt werden müssen; Saitenzahl im Prompt erzwingen.
G="$HOME/.claude/skills/bild-generieren/scripts/generate.py"
OUT="D:/Claude/HarmoniChords Website/_imggen"
python "$G" "close-up of the fretboard of a six-string acoustic guitar, exactly six metal strings running parallel, a black spring capo clamped straight across the third fret covering all six strings, view from above at a slight angle, the headstock is outside the frame, warm window light, shallow depth of field, no text, no logos" --format 3:2 --count 4 --out "$OUT" --name capo_chart_c
