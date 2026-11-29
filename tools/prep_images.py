"""Bereitet Bilder fuer die Website vor (einmalig bzw. wenn neue App-Aufnahmen kommen).

Quelle: echte Emulator-Aufnahmen der App in D:/Claude/ChordGrid/store/graphics/raw/dunkel/ (deutsche Oberflaeche).
Fuer alle Sprachen werden nur SPRACHNEUTRALE Ausschnitte benutzt (Mundharmonika-Karte, Raster, Griffbilder,
Klaviatur) - darin stehen nur Akkordnamen, Lochnummern und Notennamen. Ganze Bildschirme (mit deutschen Knoepfen)
nur auf den deutschen Seiten.

    python -I tools/prep_images.py
"""
import pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path("D:/Claude/ChordGrid/store/graphics/raw/dunkel")
ICON = pathlib.Path("D:/Claude/ChordGrid/store/graphics/store-icon-512.png")
OUT = ROOT / "img"
OUT.mkdir(exist_ok=True)

CROPS = {
    # name: (datei, (links, oben, rechts, unten)) in Originalpixeln 1080 x 2400
    "harp-card": ("app-mundharmonika.png", (34, 1248, 1046, 1925)),
    "numbers-card": ("app-zahlen.png", (34, 1248, 1046, 1925)),
    "grid": ("app-mundharmonika.png", (14, 336, 1066, 986)),
    "grid-numbers": ("app-zahlen.png", (14, 336, 1066, 986)),
    "guitar-card": ("app-gitarre.png", (34, 1365, 1046, 1890)),
    "piano-card": ("app-klavier.png", (34, 1365, 1046, 1890)),
}
FULL = ["app-mundharmonika.png", "app-gitarre.png", "app-klavier.png", "app-zahlen.png",
        "app-transponieren.png", "app-editor.png"]


def save(img: Image.Image, name: str, width: int):
    if img.width > width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    img.convert("RGB").save(OUT / f"{name}.webp", "WEBP", quality=86, method=6)
    print(name, img.size)


for name, (f, box) in CROPS.items():
    save(Image.open(SRC / f).crop(box), name, 760)
for f in FULL:
    im = Image.open(SRC / f)
    im = im.crop((0, 100, im.width, im.height - 70))  # Statusleiste und Gestenleiste weg
    save(im, "screen-de-" + f[4:-4], 540)

icon = Image.open(ICON).convert("RGBA")
for s in (512, 192, 64, 32):
    icon.resize((s, s), Image.LANCZOS).save(OUT / f"icon-{s}.png")
icon.resize((180, 180), Image.LANCZOS).save(ROOT / "apple-touch-icon.png")
icon.resize((32, 32), Image.LANCZOS).save(ROOT / "favicon.png")
