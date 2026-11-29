#!/bin/sh
# Sechste Runde (29.11.2026): Kapo-Bild ohne Gitarre – das Modell trifft die Saitenzahl nicht (gezählt 4–5 statt 6).
G="$HOME/.claude/skills/bild-generieren/scripts/generate.py"
OUT="D:/Claude/HarmoniChords Website/_imggen"
python "$G" "a black spring-clamp guitar capo lying on a warm wooden table next to three plain guitar picks, close-up product photo, soft window light, shallow depth of field, no guitar in the picture, no strings, no text, no logos" --format 3:2 --count 2 --out "$OUT" --name capo_chart_d
