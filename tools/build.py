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
    if t == "group":
        return F.GROUP_URL
    if t.startswith("cheatsheet:"):
        return cheatsheet(code, t[11:] or "/")
    if t == "cheatsheet-play":
        return F.CHEATSHEET_PLAY + f"&hl={PLAY_HL[code]}"
    if t.startswith("http"):
        return t
    raise ValueError(f"Unbekanntes Linkziel {t!r}")


def inline(code, s):
    s = e(s, quote=False)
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


def beta(code):
    u = C[code]["ui"]
    if F.RELEASED:
        b = u["released"]
        return f"""<section class="block" id="get"><div class="wrap"><div class="beta">
<div><h2>{e(b['h2'])}</h2><p>{inline(code, b['text'])}</p></div>
<div><a class="btn" href="{cta_url(code)}">{e(b['button'])}</a><p class="cta-note">{e(b['note'])}</p></div>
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


def landing(code, page):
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
    return out + footer(code)


# ---------------------------------------------------------------- Anleitungen

def block(code, b):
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
    out = head(code, path, g["title"], g["desc"], alts, "".join(ld(d) for d in data), og_type="article")
    out += topbar(code, "guides", alts)
    body = "".join(block(code, b) for b in g["body"])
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
{rel}
</div></article>
"""
    out += beta(code)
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
    sm += [f"  <url><loc>{abs_url(u)}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls]
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {abs_url('/sitemap.xml')}\n",
                                     encoding="utf-8", newline="\n")
    print(f"{len(urls)} Seiten, Sprachen: {', '.join(LOCALES)}, Anleitungen: {len(GUIDE_IDS)}, "
          f"{'PLAY STORE' if F.RELEASED else 'BETA (Google Group)'}")


if __name__ == "__main__":
    main()
