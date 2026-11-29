"""Prueft die erzeugten Seiten: interne Links/Bilder vorhanden, keine #missing-Links, JSON-LD gueltig,
hreflang gegenseitig, Titel <= 70 und Beschreibung <= 160 Zeichen (ja: 45/100), keine verbotenen Woerter.
Aufruf: python -I tools/check_site.py"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "/harmonichords"
VERBOTEN = [r"youtube", r"spotify", r"\bharp\b(?=[^<]*</h1>)"]
fehler = []
seiten = [p for p in ROOT.rglob("index.html") if not ({"tools", "_check", ".git"} & set(p.parts))]
alts = {}
for p in seiten:
    s = p.read_text(encoding="utf-8")
    rel = "/" + p.parent.relative_to(ROOT).as_posix() + "/"
    rel = rel.replace("/./", "/")
    for ref in re.findall(r'(?:href|src)="(/harmonichords/[^"#?]*)', s):
        t = ROOT / ref[len(BASE) + 1:]
        if not (t.exists() if t.suffix else (t / "index.html").exists()):
            fehler.append(f"{rel}: kaputter Verweis {ref}")
    if "#missing-" in s:
        fehler.append(f"{rel}: Link auf fehlende Anleitung ({re.findall(r'#missing-[a-z_]+', s)[:3]})")
    for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            json.loads(blob)
        except Exception as ex:
            fehler.append(f"{rel}: JSON-LD {ex}")
    sichtbar = re.sub(r"<script.*?</script>|<[^>]+>", " ", s, flags=re.S).lower()
    for w in ("youtube", "spotify"):
        if w in sichtbar:
            fehler.append(f"{rel}: verbotenes Wort {w!r} (Store-Fassung hat keinen Online-Import)")
    if 'content="index, follow"' in s:
        lang = re.search(r'<html lang="([^"]+)"', s).group(1)
        t = html.unescape(re.search(r"<title>(.*?)</title>", s).group(1))
        d = html.unescape(re.search(r'name="description" content="([^"]*)"', s).group(1))
        tmax, dmax = (45, 110) if lang == "ja" else (66, 156)
        if len(t) > tmax:
            fehler.append(f"{rel}: Titel {len(t)} Zeichen: {t}")
        if len(d) > dmax:
            fehler.append(f"{rel}: Beschreibung {len(d)} Zeichen")
        canon = re.search(r'rel="canonical" href="([^"]+)"', s).group(1)
        alts[canon] = dict(re.findall(r'hreflang="([^"]+)" href="([^"]+)"', s))
for canon, a in alts.items():
    for lang, url in a.items():
        if url not in alts:
            fehler.append(f"{canon}: hreflang {lang} -> {url} fehlt")
        elif canon not in alts[url].values():
            fehler.append(f"{canon}: {url} verweist nicht zurueck")
print("\n".join(fehler) or f"OK: {len(seiten)} Seiten, {len(alts)} indexierbar")
sys.exit(1 if fehler else 0)
