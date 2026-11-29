"""Übernimmt geprüfte, lokal erzeugte Bilder (_imggen/*_hd.png) als Kartenbilder img/guides/<id>.webp (900 x 600).
Zuschnitt je Bild: (links, oben, rechts, unten) als Anteil 0–1 – z. B. um Fantasie-Schriftzüge zu entfernen.
Nur Bilder eintragen, die selbst angesehen und für gut befunden wurden.

    python tools/place_guide_images.py
"""
import pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_imggen"
OUT = ROOT / "img" / "guides"
OUT.mkdir(parents=True, exist_ok=True)

# id: (Quelldatei, Zuschnitt)
# capo_chart und harmonica_guitar_key_chart: KEINE erzeugten Bilder (Saiten-/Mechanikzahl falsch, Inhaber 29.11.2026).
# Stattdessen echte Griffbilder der App bzw. das echte Mundharmonika-Foto (img/guides/ direkt erzeugt, nicht überschreiben).
CHOSEN = {
    "play_harmonica_along": ("play_harmonica_along_hd.png", (0.12, 0.0, 1.0, 0.88)),   # Schriftzug am Verstärker links weg
    "find_chords_of_a_song": ("find_chords_of_a_song_hd.png", (0.05, 0.05, 1, 1)),
    "find_key_of_a_song": ("find_key_of_a_song_b-1_hd.png", (0, 0, 1, 1)),         # Plattenspieler statt Klaviatur
    "harmonica_and_guitar": ("harmonica_and_guitar_b-2_hd.png", (0, 0, 1, 1)),     # Mundharmonika von oben, Löcher verdeckt
    "nashville_number_system": ("nashville_number_system_b-1_hd.png", (0, 0, 1, 1)),   # 3. Runde: Studio ohne Tasten
    "roman_numeral_chords": ("roman_numeral_chords_b-1_hd.png", (0, 0, 1, 1)),         # 3. Runde: Notenständer
}

for gid, (name, (l, t, r, b)) in CHOSEN.items():
    im = Image.open(SRC / name).convert("RGB")
    W, H = im.size
    im = im.crop((int(l * W), int(t * H), int(r * W), int(b * H)))
    # auf 3:2 mittig zuschneiden
    w, h = im.size
    if w / h > 1.5:
        nw = int(h * 1.5); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / 1.5); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im.resize((900, 600), Image.LANCZOS).save(OUT / f"{gid}.webp", "WEBP", quality=82, method=6)
    print(gid)
