"""Vorschaubilder für Teilen/Social (og:image, 1200 x 630, Vorgabe teilen-knopf-vorgabe.md).

    python tools/make_og.py      (braucht Pillow)

- img/og.png: allgemein – Logo, Name, echtes Mundharmonika-Foto auf Gelb, ohne Text in einer Sprache.
- img/og/<id>.jpg: je Anleitung aus deren Kartenbild (Quelle in voller Auflösung, wo vorhanden).
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 1200, 630
YELLOW, INK = (250, 210, 4), (21, 22, 22)
OUT = ROOT / "img" / "og"
OUT.mkdir(exist_ok=True)
FONT = "D:/Claude/ChordGrid/store/graphics/src/fonts/heros_bold.otf"

# allgemein
c = Image.new("RGB", (W, H), YELLOW)
icon = Image.open(ROOT / "img" / "icon-512.png").convert("RGBA").resize((150, 150), Image.LANCZOS)
c.paste(icon, (90, 90), icon)
d = ImageDraw.Draw(c)
d.text((270, 118), "HarmoniChords", font=ImageFont.truetype(FONT, 96), fill=INK)
harp = Image.open(ROOT / "img" / "harmonica-photo.webp").convert("RGBA")
hw = 1020
harp = harp.resize((hw, round(harp.height * hw / harp.width)), Image.LANCZOS)
c.paste(harp, ((W - hw) // 2, 330), harp)
c.save(ROOT / "img" / "og.png", optimize=True)
print("og.png")

# je Anleitung: Quelle in voller Auflösung, sonst das Kartenbild
SRC = ROOT / "_imggen"
HD = {
    "play_harmonica_along": ("play_harmonica_along_hd.png", (0.12, 0.0, 1.0, 0.88)),
    "find_chords_of_a_song": ("find_chords_of_a_song_hd.png", (0.05, 0.05, 1, 1)),
    "find_key_of_a_song": ("find_key_of_a_song_b-1_hd.png", (0, 0, 1, 1)),
    "harmonica_and_guitar": ("harmonica_and_guitar_b-2_hd.png", (0, 0, 1, 1)),
    "nashville_number_system": ("nashville_number_system_b-1_hd.png", (0, 0, 1, 1)),
    "roman_numeral_chords": ("roman_numeral_chords_b-1_hd.png", (0, 0, 1, 1)),
}


def cover(im):
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


for card in sorted((ROOT / "img" / "guides").glob("*.webp")):
    gid = card.stem
    if gid in HD and (SRC / HD[gid][0]).exists():
        im = Image.open(SRC / HD[gid][0]).convert("RGB")
        l, t, r, b = HD[gid][1]
        im = im.crop((int(l * im.width), int(t * im.height), int(r * im.width), int(b * im.height)))
        im = cover(im)
    else:   # echtes Material (Griffbilder, Mundharmonika-Foto) mittig auf passendem Grund
        src = Image.open(card).convert("RGB")
        im = Image.new("RGB", (W, H), src.getpixel((3, 3)))
        s = H / src.height
        src = src.resize((round(src.width * s), H), Image.LANCZOS)
        im.paste(src, ((W - src.width) // 2, 0))
    im.save(OUT / f"{gid}.jpg", "JPEG", quality=84, optimize=True, progressive=True)
    print(gid)
