#!/bin/sh
# Bilder über den Anleitungs-Karten (lokal, Skill bild-generieren, Z-Image). Keine Texte, keine Marken,
# keine Nahaufnahme von Mundharmonika-Löchern (das Modell trifft die Lochzahl nicht).
G="$HOME/.claude/skills/bild-generieren/scripts/generate.py"
OUT="D:/Claude/HarmoniChords Website/_imggen"
run() { python "$G" "$2" --format 3:2 --out "$OUT" --name "$1"; }
run capo_chart "close-up of a metal guitar capo clamped across the fretboard of an acoustic guitar near the headstock, warm window light, shallow depth of field, wooden tones, 50mm photo, no text"
run harmonica_and_guitar "musician on a small dim stage playing an acoustic guitar with a harmonica holder around the neck, seen from the side in silhouette, face not visible, warm amber stage light, smoky atmosphere, 35mm photo, no text"
run play_harmonica_along "empty rehearsal room of a blues band, guitar amplifier, drum kit, microphone stand, warm lamp light, cozy and slightly worn, no people, 35mm photo, no text"
run harmonica_guitar_key_chart "acoustic guitar lying on a wooden table next to a closed small metal tin box, top-down view, soft natural light, minimal composition, no text, no labels"
run find_key_of_a_song "close-up of grand piano keys, one key slightly in focus, soft side light, black and white keys, shallow depth of field, calm mood, no text"
run find_chords_of_a_song "smartphone with a completely dark blank screen lying on a wooden table next to an acoustic guitar and headphones, top-down view, warm light, no text, no logos"
run nashville_number_system "small recording studio with an electric bass guitar on a stand, mixing desk in soft focus, warm practical lights, evening mood, no people, no text"
run roman_numeral_chords "upright piano in a cozy living room with an open music stand holding completely blank white paper with no print, soft afternoon light, plants, no people, no text"
