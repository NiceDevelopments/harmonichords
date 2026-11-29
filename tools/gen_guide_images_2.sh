#!/bin/sh
# Zweite Runde (29.11.2026): Ersatz für misslungene Motive (Kapo schräg, Klaviertasten ohne 2er/3er-Gruppen,
# Gitarrist ohne Mundharmonika). Je 2 Varianten, die bessere wird genommen.
G="$HOME/.claude/skills/bild-generieren/scripts/generate.py"
OUT="D:/Claude/HarmoniChords Website/_imggen"
run() { python "$G" "$2" --format 3:2 --count 2 --out "$OUT" --name "$1"; }
run capo_chart_b "acoustic guitar neck seen from the side, a black spring-clamp capo sitting straight across the second fret, perpendicular to the strings, clamping all six strings evenly, headstock with tuning pegs on the left, warm window light, shallow depth of field, 50mm photo, no text, no logos"
run find_key_of_a_song_b "vintage record player playing a black vinyl record, tonearm on the record, warm lamp light in a cozy room, close-up from a low angle, shallow depth of field, completely blank black record label with no print, no text"
run harmonica_and_guitar_b "a simple bent-wire metal harmonica neck holder rack, empty, lying on a wooden table next to the body of an acoustic guitar, top-down view, warm natural light, minimal composition, no text, no logos"
