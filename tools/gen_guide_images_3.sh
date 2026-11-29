#!/bin/sh
# Dritte Runde (29.11.2026): Klaviaturen und Markenschriftzüge vermeiden (Modell setzt schwarze Tasten falsch).
G="$HOME/.claude/skills/bild-generieren/scripts/generate.py"
OUT="D:/Claude/HarmoniChords Website/_imggen"
run() { python "$G" "$2" --format 3:2 --count 2 --out "$OUT" --name "$1"; }
run nashville_number_system_b "small home recording studio desk with two studio monitor speakers, an audio interface with knobs, headphones hanging on a hook, warm evening light, shallow depth of field, no instruments with keys, no people, completely unbranded, no text, no logos"
run roman_numeral_chords_b "close-up of a black metal music stand holding completely blank white paper with no print, a pencil resting on the ledge, cozy room in soft focus behind, warm afternoon light, no text, no notes on the paper"
