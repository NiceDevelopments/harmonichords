"""
Baut die HarmoniChords-Website: Startseiten (Mundharmonika, Gitarre, Klavier) je Sprache, Anleitungen,
Uebersichten, Sitemap, robots.txt.

    python -I tools/build.py
    python -I tools/check_site.py

Die erzeugten index.html nie direkt aendern. Texte:
  tools/content_<sprache>.py   Startseiten + Oberflaechentexte je Sprache
  tools/guides/<id>.py         je Anleitung ein Woerterbuch G = {"en": {...}, "de": {...}, ...}
Fakten und der Fahrplan-Schalter (Beta -> Play Store): tools/facts.py
Handgeschrieben, noindex: privacy/, datenschutz/, 404.html

Englisch liegt an der Wurzel, jede weitere Sprache unter /<code>/.
"""
from __future__ import annotations

import html
import importlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import facts as F  # noqa: E402

SITE = "https://nicedevelopments.github.io"
BASE = "/harmonichords"
ORDER = ["en", "de", "es", "pt", "fr", "it", "ja"]
LOCALES = [c for c in ORDER if (ROOT / "tools" / f"content_{c}.py").exists()]
import os  # noqa: E402
if os.environ.get("HC_LOCALES"):   # nur zum Ansehen: z. B. HC_LOCALES=en,de (keine Sitemap-Wahrheit!)
    LOCALES = [c for c in LOCALES if c in os.environ["HC_LOCALES"].split(",")]
PLAY_HL = {"en": "en", "de": "de", "es": "es", "pt": "pt-BR", "fr": "fr", "it": "it", "ja": "ja"}
OG_LOCALE = {"en": "en_US", "de": "de_DE", "es": "es_ES", "pt": "pt_BR", "fr": "fr_FR", "it": "it_IT", "ja": "ja_JP"}
GUIDES_DIR = {"en": "guides", "de": "anleitungen", "es": "guias", "pt": "guias", "fr": "guides", "it": "guide", "ja": "guides"}
PAGES = ["home", "guitar", "piano"]
TODAY = "2026-11-29"
e = html.escape


def _fill(v):
    if isinstance(v, str):
        return F.fill(v)
    if isinstance(v, (list, tuple)):
        return type(v)(_fill(x) for x in v)
    if isinstance(v, dict):
        return {k: _fill(x) for k, x in v.items()}
    return v


C = {c: _fill(importlib.import_module(f"content_{c}").C) for c in LOCALES}
GUIDE_IDS = [p.stem for p in sorted((ROOT / "tools" / "guides").glob("*.py")) if not p.stem.startswith("_")]
G = {gid: _fill(importlib.import_module(f"guides.{gid}").G) for gid in GUIDE_IDS}
GUIDE_ORDER = sorted(GUIDE_IDS, key=lambda g: G[g].get("order", 99))


def guide_img(gid, alt=""):
    """Bild über einer Anleitungskarte (img/guides/<id>.webp), nur wenn vorhanden."""
    f = ROOT / "img" / "guides" / f"{gid}.webp"
    if not f.exists():
        return ""
    return (f'<img class="gimg" src="{href("/img/guides/" + gid + ".webp")}" width="900" height="600" '
            f'alt="{e(alt)}" loading="lazy" decoding="async">')


def guide_langs(gid):
    return [c for c in LOCALES if c in G[gid]]


# ---------------------------------------------------------------- Pfade

def home_path(code):
    return "/" if code == "en" else f"/{code}/"


def page_path(code, page):
    if page == "home":
        return home_path(code)
    return home_path(code) + C[code]["pages"][page]["slug"] + "/"


def guides_path(code):
    return home_path(code) + GUIDES_DIR[code] + "/"


def guide_path(code, gid):
    if code not in G[gid]:
        code = "en"
    return guides_path(code) + G[gid][code]["slug"] + "/"


def abs_url(path):
    return SITE + BASE + path


def href(path):
    return BASE + path


def has_guides(code):
    return any(code in G[g] for g in GUIDE_IDS)


WIN_HL = {"de": "de-DE", "en": "en-US", "es": "es-ES", "pt": "pt-BR", "fr": "fr-FR", "it": "it-IT", "ja": "ja-JP"}


def cta_url(code):
    # Nach der Freigabe: Play-Link mit Sprache und Herkunft (Play Console -> Akquisition zeigt "website-<sprache>").
    # Keine utm-Kennungen in FORENlinks (Marketing-Regel) - das hier ist die eigene Website, dort erlaubt.
    if F.RELEASED:
        return f"{F.PLAY_URL}&hl={PLAY_HL[code]}&referrer=utm_source%3Dwebsite%26utm_campaign%3D{code}"
    return F.GROUP_URL


def cta_nav(code):
    # Kopfzeile/Fusszeile: In der Beta fuehrt der Knopf zum Beta-Kasten derselben Seite (#get, auf allen erzeugten
    # Seiten vorhanden) statt direkt zur Google Group - sonst fehlt der Schritt "Testseite oeffnen" und Beigetretene
    # kommen nie an die App.
    return cta_url(code) if F.RELEASED else "#get"


def cheatsheet(code, path="/"):
    base = F.CHEATSHEET_SITE
    if path == "/":
        return base + F.CHEATSHEET_LANGS.get(code, "/")
    return base + path


# ---------------------------------------------------------------- Inline-Text

def link_target(code, t):
    if t.startswith("guide:"):
        if t[6:] not in G:
            print(f"  WARNUNG: Anleitung {t[6:]} fehlt", file=sys.stderr)
            return "#missing-" + t[6:]
        return href(guide_path(code, t[6:]))
    if t.startswith("page:"):
        return href(page_path(code, t[5:]))
    if t == "guides":
        return href(guides_path(code) if has_guides(code) else guides_path("en"))
    if t == "cta":
        return cta_url(code)
    if t == "test":
        return F.TEST_URL
    if t == "windows":
        return "#windows"
    if t == "group":
        return F.GROUP_URL
    if t.startswith("cheatsheet:"):
        return cheatsheet(code, t[11:] or "/")
    if t == "cheatsheet-play":
        return F.CHEATSHEET_PLAY + f"&hl={PLAY_HL[code]}"
    if t.startswith("http"):
        return t
    raise ValueError(f"Unbekanntes Linkziel {t!r}")


# Kennzeichen für Funktionen der Vollversion (seit 10.12.2026): „{pro}“ am Ende eines Listenpunkts.
PRO = {"de": "Vollversion", "en": "Full version", "es": "Versión completa", "pt": "Versão completa",
       "fr": "Version complète", "it": "Versione completa", "ja": "フル版"}


def inline(code, s):
    s = e(s, quote=False)
    s = s.replace(" {pro}", f' <span class="pro">{e(PRO[code])}</span>')
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![*\w])", r"<em>\1</em>", s)
    s = re.sub(r"\^(\w+)\^", r"<sup>\1</sup>", s)

    def repl(m):
        t = link_target(code, m.group(2))
        ext = t.startswith("http") and "nicedevelopments.github.io" not in t
        rel = ' rel="noopener"' if ext else ""
        return f'<a href="{e(t)}"{rel}>{m.group(1)}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", repl, s)


def ld(data):
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n'


# ---------------------------------------------------------------- Rahmen

def head(code, path, title, desc, alts, extra="", og_type="website", og_image="/img/og.png"):
    canon = abs_url(path)
    links = "".join(f'<link rel="alternate" hreflang="{c}" href="{abs_url(p)}">\n' for c, p in alts.items())
    if "en" in alts:
        links += f'<link rel="alternate" hreflang="x-default" href="{abs_url(alts["en"])}">\n'
    return f"""<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{canon}">
{links}<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="HarmoniChords">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{abs_url(og_image)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{OG_LOCALE[code]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FAD204">
<link rel="icon" href="{href('/favicon.png')}" type="image/png">
<link rel="apple-touch-icon" href="{href('/apple-touch-icon.png')}">
<link rel="preload" href="{href('/fonts/heros-bold.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{href('/css/site.css')}">
{extra}</head>
"""


def topbar(code, current, alts):
    u = C[code]["ui"]
    nav = [("page:home", u["nav_harmonica"], "home"), ("page:guitar", u["nav_guitar"], "guitar"),
           ("page:piano", u["nav_piano"], "piano"), ("guides", u["nav_guides"], "guides")]
    items = "".join(
        f'<a href="{link_target(code, t)}"{" aria-current=\"page\"" if cur == current else ""}>{e(lbl)}</a>'
        for t, lbl, cur in nav)
    langs = "".join(
        f'<li><a href="{href(p)}" hreflang="{c}" lang="{c}">{e(C[c]["lang_name"])}</a></li>'
        for c, p in alts.items())
    if not langs:
        langs = f'<li><a href="{href(home_path(code))}">{e(C[code]["lang_name"])}</a></li>'
    return f"""<body>
<a class="skip" href="#main">{e(u["skip"])}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{href(home_path(code))}"><img src="{href('/img/icon-64.png')}" width="34" height="34" alt="">HarmoniChords</a>
<nav aria-label="{e(u["nav_label"])}">{items}</nav>
<span class="spacer"></span>
<details class="lang"><summary>🌐 <span class="lname">{e(C[code]["lang_name"])}</span><span class="lcode">{code.upper()}</span></summary><ul>{langs}</ul></details>
<a class="btn btn-small" href="{cta_nav(code)}">{e(u["cta_short"])}</a>
</div></header>
<main id="main">
"""


def footer(code):
    u = C[code]["ui"]
    legal_privacy = "/datenschutz/" if code == "de" else "/privacy/"
    guides = ""
    if has_guides(code):
        guides = "".join(f'<li><a href="{href(guide_path(code, g))}">{e(G[g][code]["nav"])}</a></li>'
                         for g in GUIDE_ORDER if code in G[g])
    else:
        guides = "".join(f'<li><a href="{href(guide_path("en", g))}" hreflang="en">{e(G[g]["en"]["nav"])}</a></li>'
                         for g in GUIDE_ORDER)
    return f"""</main>
<footer><div class="wrap">
<div><p><strong>HarmoniChords</strong> – {e(u["footer_tag"])}</p>
<p>{inline(code, u["footer_more"])}</p>
<p>© 2026 Nice Developments · <a href="{href(legal_privacy)}">{e(u["privacy"])}</a></p></div>
<div><h4>{e(u["nav_guides"])}</h4><ul>{guides}</ul></div>
<div><h4>{e(u["footer_app"])}</h4><ul>
<li><a href="{href(page_path(code, 'home'))}">{e(u["nav_harmonica"])}</a></li>
<li><a href="{href(page_path(code, 'guitar'))}">{e(u["nav_guitar"])}</a></li>
<li><a href="{href(page_path(code, 'piano'))}">{e(u["nav_piano"])}</a></li>
<li><a href="{cta_nav(code)}">{e(u["cta_short"])}</a></li></ul></div>
</div></footer>
<script src="{href('/js/demo.js')}" defer></script>
<script src="{href('/js/share.js')}" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- Bausteine Startseite

# grid-numbers bewusst nicht: screen-de-zahlen ist fast dasselbe Bild wie screen-de-mundharmonika (gleicher Song,
# gleiche Stelle) - zwei gleiche Telefone untereinander wirken wie Fuellmaterial.
PHONE_SHOTS = {"harp-card": "screen-de-mundharmonika", "guitar-card": "screen-de-gitarre",
               "piano-card": "screen-de-klavier"}


def img(name, alt, w=760, cls="shot", lazy=True):
    sizes = {"harp-card": 508, "numbers-card": 508, "grid": 470, "grid-numbers": 470, "guitar-card": 394, "piano-card": 394}
    h = sizes.get(name, 1115 * w // 540)
    load = ' loading="lazy"' if lazy else ""
    return f'<img class="{cls}" src="{href("/img/" + name + ".webp")}" width="{w}" height="{h}" alt="{e(alt)}"{load} decoding="async">'


def demo(code):
    u = C[code]["ui"]
    dm = u["demo"]
    return f"""<div class="demo" id="demo" data-blow="{e(dm['blow'])}" data-draw="{e(dm['draw'])}" data-bends="{e(dm['bends'])}" data-play="{e(dm['play'])}" data-pause="{e(dm['pause'])}" role="figure" aria-label="{e(dm['aria'])}">
<div class="demo-head"><b>{e(dm['song'])}</b><span>{e(dm['meta'])}</span>
<span class="modes" role="group" aria-label="{e(dm['view'])}"><button type="button" data-mode="chords" aria-pressed="true">{e(dm['chords'])}</button><button type="button" data-mode="numbers" aria-pressed="false">1 · 4 · 5</button></span>
<span class="pill">{e(dm['harp'])}</span></div>
<div class="grid" aria-hidden="true"></div>
<div class="harp"><div class="title"><b></b><span>{e(dm['harp_note'])}</span></div><table aria-hidden="true"></table>
<div class="legend"><span><i style="background:#3a8fd6"></i>{e(dm['root'])}</span><span><i style="background:#8cc6f0"></i>{e(dm['third'])}</span><span><i style="background:#cfe8fa"></i>{e(dm['fifth'])}</span><span><i style="background:#A84F53"></i>{e(dm['seventh'])}</span></div></div>
<div class="demo-ctrl"><button type="button" aria-label="{e(dm['play'])}">▶</button><span class="bar"><i></i></span><span>{e(dm['silent'])}</span></div>
</div>"""


# Kleine Zeile unter dem Play-Knopf, nur auf Anleitungen mit "windows_line": True (26.12.2026, Tonart-Tabelle de/en)
WIN_LINE = {"de": "Auch für Windows im Microsoft Store", "en": "Also for Windows on the Microsoft Store"}


def win_line(code):
    return f'<p class="cta-note"><a href="{F.WINDOWS_STORE}?hl={WIN_HL[code]}" rel="noopener">{e(WIN_LINE[code])}</a></p>'


def beta(code, win=False):
    u = C[code]["ui"]
    if F.RELEASED:
        b = u["released"]
        return f"""<section class="block" id="get"><div class="wrap"><div class="beta">
<div><h2>{e(b['h2'])}</h2><p>{inline(code, b['text'])}</p></div>
<div><a class="btn" href="{cta_url(code)}">{e(b['button'])}</a><p class="cta-note">{e(b['note'])}</p>{win_line(code) if win else ""}</div>
</div></div></section>"""
    b = u["beta"]
    steps = "".join(f"<li>{inline(code, s)}</li>" for s in b["steps"])
    # Zweiter Knopf fuer Schritt 2 (Testseite): Beschriftung aus dem Linktext von Schritt 2 - keine neuen
    # Uebersetzungen noetig. Beide oeffnen in neuem Tab, damit dieser Kasten mit den Schritten sichtbar bleibt.
    m = re.search(r"\[([^\]]+)\]\(test\)", b["steps"][1]) if len(b["steps"]) > 1 else None
    second = ""
    if m:
        lbl = m.group(1)
        lbl = lbl[:1].upper() + lbl[1:]
        second = (f'<a class="btn ghost step-btn" href="{F.TEST_URL}" target="_blank" rel="noopener">'
                  f'<span class="n">2</span>{e(lbl)}</a>')
    return f"""<section class="block" id="get"><div class="wrap"><div class="beta">
<div>{('<p class="kicker">' + e(b['kicker']) + '</p>') if b.get('kicker') else ''}<h2>{e(b['h2'])}</h2><p>{inline(code, b['text'])}</p><ol>{steps}</ol></div>
<div class="beta-actions"><a class="btn step-btn" href="{F.GROUP_URL}" target="_blank" rel="noopener"><span class="n">1</span>{e(b['button'])}</a>{second}<p class="cta-note" style="color:#3b3410">{inline(code, b['note'])}</p></div>
</div></div></section>"""


def windows(code, page):
    """Abschnitt „Auch für Windows“ direkt unter dem Android-Kasten (Startseite, Gitarre, Klavier)."""
    w = C[code]["ui"]["windows"]
    return f"""<section class="block win" id="windows"><div class="wrap">
<div><h2>{e(w['h2'])}</h2><p>{inline(code, w['text'])}</p><p>{inline(code, w['more'])}</p>
<p class="win-price">{inline(code, w['price'])}</p>
<a class="btn ghost" href="{F.WINDOWS_STORE}?hl={WIN_HL[code]}" rel="noopener">{e(w['button'])}</a></div>
<img src="{href(f'/img/windows/{page}-{code}.webp')}" width="1350" height="760" alt="{e(w['alt'])}" loading="lazy">
</div></section>
"""


def app_link(code, app):
    if app == "cheatsheet":
        return cheatsheet(code)
    if app == "notescan":
        return f"{F.NOTESCAN_PLAY}&hl={PLAY_HL[code]}" if F.NOTESCAN_RELEASED else F.NOTESCAN_TEST
    raise ValueError(app)


def sister(code, first=None):
    """Kasten „Weitere Apps von Nice Developments“: Harmonica Cheatsheet und NoteScan (Reihenfolge je Seite)."""
    m = C[code]["ui"]["more_apps"]
    order = ["cheatsheet", "notescan"]
    if first in order:
        order.remove(first)
        order.insert(0, first)
    icons = {"cheatsheet": "/img/cheatsheet-icon.png", "notescan": "/img/notescan-icon.png"}
    cards = "".join(
        f"""<div class="card sister"><img src="{href(icons[a])}" width="72" height="72" alt="" loading="lazy">
<div><h3>{e(m[a]['name'])}</h3><p>{inline(code, m[a]['text'])}</p></div>
<div><a class="btn ghost" href="{app_link(code, a)}" rel="noopener">{e(m[a]['button'])}</a></div></div>"""
        for a in order)
    return f"""<section class="block"><div class="wrap"><h2>{e(m['h2'])}</h2><div class="apps">{cards}</div></div></section>"""


def section(code, s, idx):
    t = s["type"]
    alt = ' alt' if s.get("alt") else ""
    kick = f'<p class="kicker">{e(s["kicker"])}</p>' if s.get("kicker") else ""
    h2 = f'<h2>{inline(code, s["h2"])}</h2>' if s.get("h2") else ""
    intro = "".join(f"<p>{inline(code, p)}</p>" for p in s.get("paras", []))
    if t == "pain":
        items = "".join(f"<li>{inline(code, x)}</li>" for x in s["items"])
        body = f'<div class="cols two"><div>{kick}{h2}{intro}</div><ul class="pain">{items}</ul></div>'
    elif t == "steps":
        cards = "".join(f'<div class="card"><span class="step-n">{i + 1}</span><h3>{e(a)}</h3><p>{inline(code, b)}</p></div>'
                        for i, (a, b) in enumerate(s["items"]))
        body = f'{kick}{h2}{intro}<div class="cols">{cards}</div>'
    elif t == "split":
        # Deutsche Seiten: ganzes App-Bild (deutsche Oberflaeche) im Telefonrahmen statt des Ausschnitts -
        # zeigt Raster, Karte und Player zusammen und beweist "das ist die echte App".
        phone = PHONE_SHOTS.get(s["img"]) if code == "de" else None
        if phone and (ROOT / "img" / (phone + ".webp")).exists():
            pic = img(phone, s["img_alt"], w=540, cls="shot phone")
        else:
            pic = img(s["img"], s["img_alt"], cls="shot")
        txt = f"<div>{kick}{h2}{intro}"
        if s.get("items"):
            txt += '<ul class="feat">' + "".join(f"<li>{inline(code, x)}</li>" for x in s["items"]) + "</ul>"
        if s.get("link"):
            txt += f'<p style="margin-top:1em"><a class="more" href="{link_target(code, s["link"][0])}">{e(s["link"][1])} →</a></p>'
        txt += "</div>"
        body = f'<div class="cols two">{(pic + txt) if s.get("reverse") else (txt + pic)}</div>'
    elif t == "features":
        items = "".join(f"<li>{inline(code, x)}</li>" for x in s["items"])
        body = f'{kick}{h2}{intro}<ul class="feat">{items}</ul>'
    elif t == "instruments":
        cards = "".join(
            f'<a class="card" href="{link_target(code, "page:" + p)}">{img(im, al)}<h3>{e(a)}</h3><p>{inline(code, b)}</p><span class="more">{e(C[code]["ui"]["more"])} →</span></a>'
            for p, a, b, im, al in s["items"])
        body = f'{kick}{h2}{intro}<div class="inst">{cards}</div>'
    elif t == "faq":
        items = "".join(f"<details><summary>{e(q)}</summary><p>{inline(code, a)}</p></details>" for q, a in s["items"])
        body = f'<div class="narrow">{kick}{h2}<div class="faq">{items}</div></div>'
    elif t == "guides":
        gl = [g for g in s["ids"] if g in G]
        lc = code if has_guides(code) else "en"
        cards = "".join(
            f'<li><a class="card" href="{href(guide_path(lc, g))}">{guide_img(g)}<h3>{e(G[g][lc]["h1"])}</h3><p>{e(G[g][lc]["desc"])}</p></a></li>'
            for g in gl if lc in G[g])
        body = f'{kick}{h2}{intro}<ul class="guide-list">{cards}</ul>'
    elif t == "compare":
        hdr = "".join(f"<th>{e(x)}</th>" for x in s["head"])
        rows = "".join("<tr>" + "".join(f"<td>{inline(code, x)}</td>" for x in r) + "</tr>" for r in s["rows"])
        body = f'{kick}{h2}{intro}<div class="table-wrap"><table class="compare"><thead><tr>{hdr}</tr></thead><tbody>{rows}</tbody></table></div>'
        if s.get("note"):
            body += f'<p class="cta-note">{inline(code, s["note"])}</p>'
    elif t == "beta":
        return beta(code)
    elif t == "sister":
        return sister(code, s.get("first"))
    else:
        raise ValueError(t)
    return f'<section class="block{alt}"><div class="wrap">{body}</div></section>\n'


# ---------------------------------------------------------------- Startseite mit Scroll-Szene (seit 29.11.2026)
# Szene: echte Aufnahme „OctoBlues“ (Kevin MacLeod, incompetech.com, CC BY 4.0), Ausschnitt 7,50–59,5 s = 1. Chorus bis zur nächsten Eins (Schlussakkord A, 4 s weich ausgeblendet, esin),
# audio/octoblues-12bar.mp3. Akkorde je Takt = Ergebnis von HarmoniChords (chordgrid analyze --app, 29.11.2026):
# A-Dur, Takt = 4,0 s. Die App erkennt den Shuffle als 3/4 – die Takte sind aus den Akkordwechseln abgeleitet.
# D-Mundharmonika (2. Position): A = Ziehen 1–4 (E A C# E), D = Blasen 4–6 (D F# A), E = Ziehen 4 + 6 (E, B).
SCENE = {
    "song": ["A", "D", "A", "A", "D", "D", "A", "A", "E", "D", "A", "A"],
    "label": ["A7", "D7", "A", "A", "D", "D7", "A", "A", "E7", "D7", "A", "A"],
    "holes": {"A": [1, 2, 3, 4], "D": [4, 5, 6], "E": [4, 6]},
    "io": {"A": "in", "D": "out", "E": "in"},
    "tones": {"A": "A · C# · E", "D": "D · F# · A", "E": "E · G# · B"},
    "barS": 4.0, "lead": 0.05,
}
SCENE_DEG = {"A": "i", "D": "iv", "E": "v"}
HARP_BLOW = ["D", "F#", "A", "D", "F#", "A", "D", "F#", "A", "D"]       # D-Mundharmonika, Richter
HARP_DRAW = ["E", "A", "C#", "E", "G", "B", "C#", "E", "G", "B"]
# Echtes Foto (Harmonica Cheatsheet, Grafiken/Harmonika.png, 1408 x 243): Loch k beginnt bei 10,51 + (k-1)*8,1675 %
# der Bildbreite, Breite 5,61 %; Lochhöhe 25,1–77,0 %.
APP_STRINGS = pathlib.Path("D:/Claude/ChordGrid/tools/translations")


def app_text(code, key):
    """Echte App-Texte (Startbildschirm) aus den Übersetzungen der App; Rückfall Englisch.
    Deutsch ist die Grundsprache der App und steht nicht als JSON, sondern in Strings.resx."""
    if code == "de":
        resx = APP_STRINGS.parent.parent / "src" / "ChordGrid.Application" / "Localization" / "Strings.resx"
        m = re.search(r'<data name="' + re.escape(key) + r'"[^>]*>\s*<value>(.*?)</value>', resx.read_text(encoding="utf-8"), re.S)
        if m:
            return html.unescape(m.group(1))
    for c in (code, "en"):
        f = APP_STRINGS / f"{c}.json"
        if f.exists():
            d = json.loads(f.read_text(encoding="utf-8"))
            if d.get(key):
                return d[key]
    return ""


def mock_start(code):
    h = C[code]["home2"]
    rec, opn = app_text(code, "Phone.Home.Record"), app_text(code, "Phone.Home.Open")
    return f"""<div class="mock-start" role="img" aria-label="{e(h['mock_aria'])}">
<div class="ms-top"><img src="{href('/img/icon-64.png')}" width="30" height="30" alt=""><b>HarmoniChords</b></div>
<div class="ms-tiles"><div class="ms-tile"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 14a3 3 0 0 0 3-3V5a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3zm5-3a5 5 0 0 1-10 0H5a7 7 0 0 0 6 6.92V21h2v-3.08A7 7 0 0 0 19 11h-2z"/></svg>{e(rec)}</div>
<div class="ms-tile"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-8l-2-2z"/></svg>{e(opn)}</div></div>
<p>{e(app_text(code, 'Phone.Home.Empty.Offline'))}</p></div>"""


def chord_html(name):
    """Akkord wie in der App: Septime hochgestellt (A7 → A⁷)."""
    return f"{e(name[:-1])}<sup>7</sup>" if name.endswith("7") else e(name)


def video_rec(code):
    """Abschnitt „Songs aus Video-Apps“ (14.12.2026): Nachbau des Bild-im-Bild-Fensters der App über einem Video.
    Texte im Fenster (Knopf, „Tonart vermutlich“, Tonartname) kommen aus den App-Übersetzungen."""
    v = C[code]["home2"]["video"]
    start = app_text(code, "Phone.LinkRecord.Start")
    key = app_text(code, "Phone.Record.LiveKey").replace("{0}", app_text(code, "Key.Major").replace("{0}", "A"))
    steps = "".join(f"<li><b>{e(t)}</b>{inline(code, d.replace('{start}', start))}</li>" for t, d in v["steps"])
    return f"""<section class="sec vid"><div class="vid-in">
<div class="vid-phone" role="img" aria-label="{e(v['aria'])}"><div class="vid-scr">
<img src="{href('/img/video-stage.webp')}" width="600" height="1050" alt="" loading="lazy">
<div class="vid-bar" aria-hidden="true"><i></i></div>
<div class="pip" aria-hidden="true"><div class="pip-t"><i></i>0:23</div>
<div class="pip-c"><span class="prev">{chord_html('E7')}</span><b>{chord_html('A7')}</b></div>
<div class="pip-k">{e(key)}</div></div>
</div></div>
<div class="vid-txt"><h2>{e(v['h2'])}</h2><p class="lead">{inline(code, v['lead'])}</p><ol>{steps}</ol></div>
</div></section>
"""


def scene(code):
    h = C[code]["home2"]
    left = lambda k: f"{10.51 + (k - 1) * 8.1675 + 2.805:.3f}%"
    blow = "".join(f'<span class="nt" data-h="{k}" style="left:{left(k)}">{n}</span>' for k, n in enumerate(HARP_BLOW, 1))
    draw = "".join(f'<span class="nt" data-h="{k}" style="left:{left(k)}">{n}</span>' for k, n in enumerate(HARP_DRAW, 1))
    holes = "".join(f'<span class="hole" data-h="{k}" style="left:{10.51 + (k - 1) * 8.1675:.3f}%"><i class="num">{k}</i></span>'
                    for k in range(1, 11))
    bars = "".join(f'<div class="bar {SCENE_DEG[c]}"><span class="n">{i + 1}</span><b>{SCENE["label"][i][0]}'
                   f'{"<sup>7</sup>" if SCENE["label"][i].endswith("7") else ""}</b></div>' for i, c in enumerate(SCENE["song"]))
    data = dict(SCENE, way=h["way"], bar=h["bar"], play=h["play"], stop=h["stop"], audio=href("/audio/octoblues-12bar.mp3"))
    return f"""<section class="stage" id="scene"><div class="pin">
<h2>{e(h['scene_h2'])}</h2>
<div class="track"><div class="rail">{bars}</div><div class="head"></div></div>
<div class="harps"><div class="hp">
<div class="lab out">{e(h['out'])}<small>{e(h['blow'])}</small></div><div class="row blow">{blow}</div>
<div class="lab hl">{e(h['hole'])}</div><div class="harp-photo"><img src="{href('/img/harmonica-photo.webp')}" width="1408" height="243" alt="{e(h['harp_alt'])}">{holes}</div>
<div class="lab in">{e(h['in'])}<small>{e(h['draw'])}</small></div><div class="row draw">{draw}</div>
</div><p class="tones">{e(h['tones'])} <b></b></p></div>
<div class="say"><div class="big" aria-live="polite"></div>
<p>{e(h['scene_hint'])}</p>
<button class="listen" type="button" aria-pressed="false">▶ {e(h['play'])}</button>
<p class="credit">{inline(code, h['credit'])}</p></div>
</div></section>
<script type="application/json" id="scene-data">{json.dumps(data, ensure_ascii=False)}</script>
"""


def home_v2(code):
    p = C[code]["pages"]["home"]
    h = C[code]["home2"]
    u = C[code]["ui"]
    path = page_path(code, "home")
    alts = {c: page_path(c, "home") for c in LOCALES}
    faq = next((s for s in p["sections"] if s["type"] == "faq"), None)
    data = [{"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "HarmoniChords",
             "operatingSystem": "Android", "applicationCategory": "MultimediaApplication", "description": p["desc"],
             "url": abs_url(path), "inLanguage": code, "image": abs_url("/img/icon-512.png"),
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
             "publisher": {"@type": "Organization", "name": "Nice Developments"}}]
    if faq:
        data.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", a).replace("**", "")}}
            for q, a in faq["items"]]})
    extra = "".join(ld(d) for d in data) + f'<link rel="stylesheet" href="{href("/css/home.css")}">\n'
    out = head(code, path, p["title"], p["desc"], alts, extra) + topbar(code, "home", alts)
    side = "".join(f'<span style="top:{t}"{c}>{e(x)}</span>' for t, c, x in zip(
        ("18%", "35%", "46.5%", "57.5%", "79%"), ("", ' class="h"', "", ' class="i"', ' class="i"'), h["side"]))
    h1 = "".join(f"<span>{e(x)}</span>" for x in h["h1_lines"])
    out += f"""<section class="p-hero"><div class="wrap">
<div><h1>{h1}</h1><p class="lead">{inline(code, p['lead'])}</p>
<div class="acts"><a class="btn" href="#get">{e(u['cta'])}</a><a class="btn ghost" href="#scene">{e(h['see_example'])}</a></div></div>
<div class="p-phone"><div class="scr">
<img src="{href('/img/grid.webp')}" width="760" height="470" alt="{e(h['phone_grid_alt'])}">
<div class="cardwrap"><div class="side" aria-hidden="true">{side}</div>
<img src="{href('/img/harp-card.webp')}" width="760" height="508" alt="{e(h['phone_card_alt'])}"></div>
</div></div>
</div></section>
"""
    out += scene(code)
    st = h["steps"]
    out += f"""<section class="sec"><h2>{e(h['steps_h2'])}</h2><div class="three">
<figure>{mock_start(code)}<b>{e(st[0][0])}</b>{inline(code, st[0][1])}</figure>
<figure><img src="{href('/img/grid-numbers.webp')}" width="760" height="470" alt="{e(h['img_grid_alt'])}" loading="lazy"><b>{e(st[1][0])}</b>{inline(code, st[1][1])}</figure>
<figure><img src="{href('/img/harp-card.webp')}" width="760" height="508" alt="{e(h['img_harp_alt'])}" loading="lazy"><b>{e(st[2][0])}</b>{inline(code, st[2][1])}</figure>
</div></section>
{video_rec(code)}<section class="sec"><h2>{e(h['inst_h2'])}</h2><p class="price" style="margin:0 0 1.4em">{inline(code, h['inst_intro'])}</p><div class="three two">
<figure><img src="{href('/img/guitar-card.webp')}" width="760" height="394" alt="{e(h['guitar'][2])}" loading="lazy"><b>{e(h['guitar'][0])}</b>{inline(code, h['guitar'][1])} <a href="{href(page_path(code, 'guitar'))}">{e(u['more'])}</a></figure>
<figure><img src="{href('/img/piano-card.webp')}" width="760" height="394" alt="{e(h['piano'][2])}" loading="lazy"><b>{e(h['piano'][0])}</b>{inline(code, h['piano'][1])} <a href="{href(page_path(code, 'piano'))}">{e(u['more'])}</a></figure>
</div></section>
<section class="sec"><h2>{e(h['facts_h2'])}</h2><ul class="facts">{''.join(f'<li>{inline(code, x)}</li>' for x in h['facts'])}</ul>
<p class="price">{inline(code, h['price'])}</p></section>
"""
    if faq:
        out += section(code, faq, 0)
    lc = code if has_guides(code) else "en"
    belt = "".join(
        f'<li><a href="{href(guide_path(lc, g))}"{"" if lc == code else " hreflang=\"en\""}>{guide_img(g)}<strong>{e(G[g][lc]["nav"])}</strong>'
        f'<span class="t">{e(G[g][lc]["desc"])}</span><span class="go">{e(h["read"])}</span></a></li>'
        for g in GUIDE_ORDER if lc in G[g])
    dup = belt.replace("<li>", '<li aria-hidden="true">').replace("<a ", '<a tabindex="-1" ')
    out += f"""<section class="sec"><h2>{e(h['guides_h2'])}</h2><div class="marquee"><ul class="belt">{belt}{dup}</ul></div></section>
"""
    out += sister(code)
    if F.RELEASED:
        r = u["released"]
        out += f"""<section class="final" id="get"><div class="in">
<img class="icon" src="{href('/img/icon-512.png')}" width="136" height="136" alt="">
<h2>{e(r['h2'])}</h2><p>{inline(code, r['text'])}</p>
<div class="steps"><a class="big" href="{cta_url(code)}">{e(r['button'])}</a></div><p class="small">{e(r['note'])}</p></div></section>
"""
        out += windows(code, "home")
    else:
        out += f"""<section class="final" id="get"><div class="in">
<img class="icon" src="{href('/img/icon-512.png')}" width="136" height="136" alt="">
<h2>{e(h['final_h2'])}</h2><p>{inline(code, h['final_text'])}</p>
<div class="steps"><a class="big" href="{F.GROUP_URL}" target="_blank" rel="noopener">{e(h['final_btn1'])}</a>
<a class="big ghost" href="{F.TEST_URL}" target="_blank" rel="noopener">{e(h['final_btn2'])}</a></div>
<p class="small">{inline(code, h['final_small'])}</p></div></section>
"""
    return out + footer(code).replace("</body>", f'<script src="{href("/js/scene.js")}" defer></script>\n</body>')


def landing(code, page):
    if page == "home" and "home2" in C[code]:
        return home_v2(code)
    p = C[code]["pages"][page]
    path = page_path(code, page)
    alts = {c: page_path(c, page) for c in LOCALES if page in C[c]["pages"]}
    u = C[code]["ui"]
    faq = next((s for s in p["sections"] if s["type"] == "faq"), None)
    data = [{
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "HarmoniChords",
        "operatingSystem": "Android", "applicationCategory": "MultimediaApplication",
        "description": p["desc"], "url": abs_url(path), "inLanguage": code,
        "image": abs_url("/img/icon-512.png"),
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "publisher": {"@type": "Organization", "name": "Nice Developments"},
    }]
    if faq:
        data.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", a).replace("**", "")}}
            for q, a in faq["items"]]})
    extra = "".join(ld(d) for d in data)
    hero_media = demo(code) if p.get("hero") == "demo" else img(p["hero_img"], p["hero_alt"], cls="shot", lazy=False)
    badges = "".join(f"<li>{e(b)}</li>" for b in u["badges"])
    out = head(code, path, p["title"], p["desc"], alts, extra) + topbar(code, page, alts)
    cap = f'<p class="demo-caption">{e(u["demo"]["caption"])}</p>' if p.get("hero") == "demo" else ""
    out += f"""<section class="hero"><div class="wrap">
<div>{('<span class="eyebrow">' + e(p['eyebrow']) + '</span>') if p.get('eyebrow') else ''}<h1>{inline(code, p['h1'])}</h1><p class="lead">{inline(code, p['lead'])}</p>
<div class="actions"><a class="btn" href="#get">{e(u['cta'])}</a><a class="btn ghost" href="#how">{e(u['how'])}</a></div>
<ul class="badges">{badges}</ul></div>
<div>{hero_media}{cap}</div>
</div></section>
"""
    # Reihenfolge am Ende: Einwaende (FAQ) direkt VOR dem Beta-Kasten beantworten; Anleitungen (SEO) und der
    # Querverweis auf die Schwester-App erst danach, damit nichts zwischen Abschluss-Argument und Knopf ablenkt.
    secs = p["sections"]   # Reihenfolge wie in content_<sprache>.py
    for i, s in enumerate(secs):
        if i == 1:
            out += '<span id="how"></span>'
        out += section(code, s, i)
        if s["type"] == "beta" and F.RELEASED:
            out += windows(code, page)
    return out + footer(code)


# ---------------------------------------------------------------- Anleitungen

def block(code, b, win=False):
    k = b[0]
    if k == "h2":
        return f"<h2>{inline(code, b[1])}</h2>"
    if k == "h3":
        return f"<h3>{inline(code, b[1])}</h3>"
    if k == "p":
        return f"<p>{inline(code, b[1])}</p>"
    if k in ("ul", "ol"):
        return f"<{k}>" + "".join(f"<li>{inline(code, x)}</li>" for x in b[1]) + f"</{k}>"
    if k == "table":
        hdr = "".join(f"<th>{inline(code, x)}</th>" for x in b[1])
        rows = "".join("<tr>" + "".join(f"<td>{inline(code, x)}</td>" for x in r) + "</tr>" for r in b[2])
        return f'<div class="table-wrap"><table><thead><tr>{hdr}</tr></thead><tbody>{rows}</tbody></table></div>'
    if k == "tip":
        return f'<div class="tip"><p>{inline(code, b[1])}</p></div>'
    if k == "img":
        cap = f"<figcaption>{inline(code, b[3])}</figcaption>" if len(b) > 3 and b[3] else ""
        return f"<figure>{img(b[1], b[2])}{cap}</figure>"
    if k == "app":
        u = C[code]["ui"]
        return (f'<aside class="app-box"><img src="{href("/img/icon-192.png")}" width="64" height="64" alt="">'
                f'<div><strong>HarmoniChords</strong><p>{inline(code, b[1])}</p>'
                f'<a class="btn btn-small" href="{href(page_path(code, b[2] if len(b) > 2 else "home"))}">{e(u["app_box_button"])}</a></div></aside>')
    if k == "get":  # kurzer Store-Hinweis direkt hinter der Antwort (SEO-Analyse 25.12.2026), Knopf fuehrt zum Play-Eintrag
        return (f'<aside class="app-box"><img src="{href("/img/icon-192.png")}" width="64" height="64" alt="">'
                f'<div><p>{inline(code, b[1])}</p>'
                f'<a class="btn btn-small" href="{e(cta_url(code))}">{e(C[code]["ui"]["released"]["button"])}</a>{win_line(code) if win else ""}</div></aside>')
    if k == "tool" and b[1] == "capo":
        t = C[code]["ui"]["capo_tool"]
        shapes = "".join(f'<option value="{v}">{n}</option>' for n, v in
                         [("C", 0), ("A", 9), ("G", 7), ("E", 4), ("D", 2)])
        frets = "".join(f'<option value="{i}">{i}</option>' for i in range(0, 10))
        return f"""<div class="tool" id="capo-tool" data-result="{e(t['result'])}">
<div class="row"><div><label for="capo-shape">{e(t['shape'])}</label><select id="capo-shape">{shapes}</select></div>
<div><label for="capo-fret">{e(t['fret'])}</label><select id="capo-fret">{frets}</select></div></div>
<output for="capo-shape capo-fret" aria-live="polite"></output><p class="cta-note">{inline(code, t['note'])}</p></div>"""
    if k == "faq":
        return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{inline(code, a)}</p></details>" for q, a in b[1]) + "</div>"
    raise ValueError(k)


# Teilen-Knopf (Vorgabe D:/Claude/App-Marketing/teilen-knopf-vorgabe.md, 29.11.2026): Web Share API, sonst Link
# kopieren; ohne JavaScript unsichtbar (hidden, js/share.js zeigt ihn); keine Logos, keine Fremd-Skripte, kanonische URL.
SHARE = {
    "en": ("Share", "Link copied"), "de": ("Teilen", "Link kopiert"), "es": ("Compartir", "Enlace copiado"),
    "pt": ("Compartilhar", "Link copiado"), "fr": ("Partager", "Lien copié"), "it": ("Condividi", "Link copiato"),
    "ja": ("共有", "リンクをコピーしました"),
}


def share_button(code, url, title):
    label, done = SHARE.get(code, SHARE["en"])
    return (f'<p class="share"><button type="button" class="btn ghost btn-small share-btn" hidden data-url="{e(url)}" '
            f'data-title="{e(title)}" data-done="{e(done)}">↗ {e(label)}</button> <span class="share-msg" aria-live="polite"></span></p>')


def guide_page(code, gid):
    g = G[gid][code]
    path = guide_path(code, gid)
    alts = {c: guide_path(c, gid) for c in guide_langs(gid)}
    u = C[code]["ui"]
    faq_items = [x for b in g["body"] if b[0] == "faq" for x in b[1]]
    data = [{"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["desc"],
             "inLanguage": code, "datePublished": g.get("published", TODAY), "dateModified": g.get("updated", TODAY),
             "author": {"@type": "Organization", "name": "Nice Developments"},
             "publisher": {"@type": "Organization", "name": "Nice Developments", "logo": {"@type": "ImageObject", "url": abs_url("/img/icon-512.png")}},
             "mainEntityOfPage": abs_url(path), "image": abs_url("/img/og.png")},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "HarmoniChords", "item": abs_url(home_path(code))},
                {"@type": "ListItem", "position": 2, "name": u["nav_guides"], "item": abs_url(guides_path(code))},
                {"@type": "ListItem", "position": 3, "name": g["nav"], "item": abs_url(path)}]}]
    if faq_items:
        data.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", a).replace("**", "")}}
            for q, a in faq_items]})
    og = f"/img/og/{gid}.jpg" if (ROOT / "img" / "og" / f"{gid}.jpg").exists() else "/img/og.png"
    out = head(code, path, g["title"], g["desc"], alts, "".join(ld(d) for d in data), og_type="article", og_image=og)
    out += topbar(code, "guides", alts)
    win = G[gid].get("windows_line", False)
    body = "".join(block(code, b, win) for b in g["body"])
    related = [r for r in G[gid].get("related", []) if r in G and code in G[r]]
    rel = ""
    if related:
        rel = f'<h2>{e(u["related"])}</h2><ul class="guide-list">' + "".join(
            f'<li><a class="card" href="{href(guide_path(code, r))}">{guide_img(r)}<h3>{e(G[r][code]["h1"])}</h3><p>{e(G[r][code]["desc"])}</p></a></li>'
            for r in related) + "</ul>"
    out += f"""<article class="article"><div class="wrap narrow">
<p class="crumbs"><a href="{href(home_path(code))}">HarmoniChords</a> › <a href="{href(guides_path(code))}">{e(u['nav_guides'])}</a></p>
<h1>{inline(code, g['h1'])}</h1><p class="lead">{inline(code, g['lead'])}</p>
<p class="updated">{e(u['updated'])} {e(g.get('updated_text', u['updated_date']))}</p>
{body}
{share_button(code, abs_url(path), g["title"])}
{rel}
</div></article>
"""
    out += beta(code, win)
    return out + footer(code)


def guides_index(code):
    gi = C[code]["guides_index"]
    path = guides_path(code)
    alts = {c: guides_path(c) for c in LOCALES if has_guides(c)}
    cards = "".join(
        f'<li><a class="card" href="{href(guide_path(code, g))}">{guide_img(g)}<h3>{e(G[g][code]["h1"])}</h3><p>{e(G[g][code]["desc"])}</p></a></li>'
        for g in GUIDE_ORDER if code in G[g])
    out = head(code, path, gi["title"], gi["desc"], alts) + topbar(code, "guides", alts)
    out += f"""<section class="article"><div class="wrap">
<h1>{e(gi['h1'])}</h1><p class="lead">{inline(code, gi['lead'])}</p>
<ul class="guide-list">{cards}</ul></div></section>
"""
    out += beta(code)
    return out + footer(code)


# ---------------------------------------------------------------- Schreiben

def write(path, text):
    f = ROOT / path.lstrip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8", newline="\n")
    return path


def main():
    urls = []
    lastmod = {guide_path(c, gid): G[gid][c]["updated"] for gid in GUIDE_ORDER for c in LOCALES if c in G[gid] and "updated" in G[gid][c]}
    for code in LOCALES:
        for page in PAGES:
            if page in C[code]["pages"]:
                urls.append(write(page_path(code, page), landing(code, page)))
        if has_guides(code):
            urls.append(write(guides_path(code), guides_index(code)))
            for gid in GUIDE_ORDER:
                if code in G[gid]:
                    urls.append(write(guide_path(code, gid), guide_page(code, gid)))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"  <url><loc>{abs_url(u)}</loc><lastmod>{lastmod.get(u, TODAY)}</lastmod></url>" for u in urls]
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {abs_url('/sitemap.xml')}\n",
                                     encoding="utf-8", newline="\n")
    print(f"{len(urls)} Seiten, Sprachen: {', '.join(LOCALES)}, Anleitungen: {len(GUIDE_IDS)}, "
          f"{'PLAY STORE' if F.RELEASED else 'BETA (Google Group)'}")


if __name__ == "__main__":
    main()
