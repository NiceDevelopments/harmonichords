"""Probebau: Startseite mit Scroll-Szene (Vorlage NoteScan, D:/Claude/App-Marketing/notescan-website/docs/
scroll-startseite-vorlage.md). Nur Englisch, noindex, nicht in der Sitemap.

    python -I tools/proto_home.py   ->  _proto/index.html   (Vorschau: http://localhost:8765/harmonichords/_proto/)

Szene: 12-Takt-Blues in G auf der C-Mundharmonika (2. Position). Das Scrollen schiebt die Takte unter einem
Spielkopf durch; darunter leuchten auf einer gezeichneten 10-Loch-Mundharmonika die Löcher zum Akkord.
Akkord -> Löcher (C-Harp, nachgerechnet): G = Ziehen 1–4 (D G B D), C = Blasen 4–6 (C E G), D = Ziehen 4 + 6 (D, A).
Knopf „Play with sound“: schlichter Blues per WebAudio (kein Audio-Download), die Szene folgt dann der Zeit.
"""
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, "D:/Claude/ChordGrid/store/graphics/src")
import build as B  # noqa: E402

e = html.escape
code = "en"
U = B.C[code]["ui"]
href = B.href

# Echte Aufnahme: „OctoBlues“ von Kevin MacLeod (incompetech.com), CC BY 4.0, Ausschnitt 7,50–56,1 s (1. Chorus),
# audio/octoblues-12bar.mp3. Akkorde je Takt = Ergebnis von HarmoniChords (chordgrid analyze --app, 29.11.2026):
# Tonart A-Dur, Takt = 4,0 s ab 7,55 s. Die App erkennt den Shuffle als 3/4 – die Takte hier sind aus den
# Akkordwechseln (4/8/12 s) abgeleitet.
SONG = ["A", "D", "A", "A", "D", "D", "A", "A", "E", "D", "A", "A"]          # Grundton/Dur je Takt (für die Löcher)
LABEL = ["A7", "D7", "A", "A", "D", "D7", "A", "A", "E7", "D7", "A", "A"]   # wie erkannt
BAR_S = 4.0
CLIP_LEAD = 0.05   # Ausschnitt beginnt 0,05 s vor Takt 1
HOLES = {"A": (1, 2, 3, 4), "D": (4, 5, 6), "E": (4, 6)}
# Ohne Fachwort: „draw/blow“ versteht ein Nicht-Spieler nicht -> einatmen/ausatmen.
WAY = {"A": "breathe in on holes 1, 2, 3 and 4", "D": "breathe out on holes 4, 5 and 6", "E": "breathe in on holes 4 and 6"}
DEG = {"A": "i", "D": "iv", "E": "v"}


# Echtes Foto (Harmonica Cheatsheet, Grafiken/Harmonika.png, 1408 x 243, 10 Löcher). Lochkanten in % der Bildbreite,
# gemessen per tools: Loch k beginnt bei 10,51 + (k-1) * 8,1675 %, Breite 5,61 %; Lochhöhe 25,1–77,0 % der Bildhöhe.
IN_OUT = {"A": "in", "D": "out", "E": "in"}


BLOW = ["D", "F#", "A", "D", "F#", "A", "D", "F#", "A", "D"]   # D-Mundharmonika
DRAW = ["E", "A", "C#", "E", "G", "B", "C#", "E", "G", "B"]
TONES = {"A": "A · C# · E", "D": "D · F# · A", "E": "E · G# · B"}


def harp_photo():
    left = lambda k: f"{10.51 + (k - 1) * 8.1675 + 2.805:.3f}%"   # Lochmitte
    blow = "".join(f'<span class="nt" data-h="{k}" style="left:{left(k)}">{n}</span>' for k, n in enumerate(BLOW, 1))
    draw = "".join(f'<span class="nt" data-h="{k}" style="left:{left(k)}">{n}</span>' for k, n in enumerate(DRAW, 1))
    holes = "".join(
        f'<span class="hole" data-h="{k}" style="left:{10.51 + (k - 1) * 8.1675:.3f}%"><i class="num">{k}</i></span>'
        for k in range(1, 11))
    return (f'<div class="hp">'
            f'<div class="lab out">OUT ↑<small>blow</small></div><div class="row blow">{blow}</div>'
            f'<div class="lab hl">hole</div><div class="harp-photo"><img src="{href("/img/harmonica-photo.webp")}" width="1408" height="243" '
            f'alt="10-hole harmonica, front view">{holes}</div>'
            f'<div class="lab in">IN ↓<small>draw</small></div><div class="row draw">{draw}</div>'
            f'</div><p class="tones">Chord tones: <b></b></p>')


bars = "".join(f'<div class="bar {DEG[c]}" data-i="{i}"><span class="n">{i + 1}</span><b>{LABEL[i][0]}{"<sup>7</sup>" if LABEL[i].endswith("7") else ""}</b></div>' for i, c in enumerate(SONG))
guides = "".join(
    f'<li><a href="{href(B.guide_path(code, g))}">{B.guide_img(g)}<strong>{e(B.G[g][code]["nav"])}</strong>'
    f'<span class="t">{e(B.G[g][code]["desc"])}</span><span class="go">Read</span></a></li>'
    for g in B.GUIDE_ORDER)

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>HarmoniChords – prototype home page</title>
<link rel="icon" href="{href('/favicon.png')}" type="image/png">
<link rel="stylesheet" href="{href('/css/site.css')}">
<style>
html, body {{ overflow-x: clip; }}
/* ---------- Held */
.p-hero {{ background: var(--yellow); color: #151616; overflow: hidden; }}
.p-hero .wrap {{ display: grid; grid-template-columns: 1.1fr .9fr; gap: 40px; align-items: center; min-height: 82vh; padding-top: 40px; padding-bottom: 40px; }}
.p-hero h1 {{ font-size: clamp(2.4rem, 1.4rem + 4vw, 4.6rem); line-height: 1.02; letter-spacing: -.02em; margin: 0 0 .4em; }}
.p-hero h1 span {{ display: block; opacity: 0; transform: translateY(1.2rem); animation: rise .8s cubic-bezier(.2,.7,.2,1) forwards; }}
.p-hero h1 span:nth-child(2) {{ animation-delay: .15s; }}
.p-hero .lead {{ color: #2b2a22; font-size: 1.2rem; max-width: 30em; opacity: 0; animation: rise .8s .35s forwards; }}
.p-hero .acts {{ display: flex; gap: 12px; flex-wrap: wrap; margin-top: 1.4em; opacity: 0; animation: rise .8s .5s forwards; }}
.p-hero .btn {{ background: #151616; color: var(--yellow); box-shadow: none; border-color: #151616; }}
.p-hero .btn.ghost {{ background: transparent; color: #151616; }}
.p-phone {{ justify-self: center; width: min(370px, 86vw); background: #0d0f14; border-radius: 34px; padding: 10px; box-shadow: 0 40px 80px -30px rgba(0,0,0,.55);
  opacity: 0; transform: translateY(3rem) rotate(2deg); animation: rise 1s .6s cubic-bezier(.2,.7,.2,1) forwards; }}
.p-phone .scr {{ background: #151a26; border-radius: 26px; overflow: hidden; }}
.p-phone img {{ display: block; width: 100%; }}
.cardwrap {{ display: grid; grid-template-columns: 50px 1fr; background: #fff; }}
.cardwrap .side {{ position: relative; border-right: 1px solid #e3e3e3; }}
.cardwrap .side span {{ position: absolute; right: 6px; transform: translateY(-50%); text-align: right; font-weight: 700; font-size: 11px; line-height: 1; white-space: nowrap; color: #a8653f; }}
.cardwrap .side span.i {{ color: #1f6fae; }} .cardwrap .side span.h {{ color: #888; font-weight: 400; }}
.cardwrap .side small {{ display: block; font-weight: 400; font-size: 10px; color: #666; }}
@keyframes rise {{ to {{ opacity: 1; transform: none; }} }}
@media (max-width: 860px) {{ .p-hero .wrap {{ grid-template-columns: 1fr; min-height: 0; }} }}

/* ---------- Scroll-Szene */
.stage {{ position: relative; height: 240vh; background: #10131b; color: #eef1f6; }}
.pin {{ position: sticky; top: 0; height: 100vh; height: 100svh; overflow: hidden; display: grid; grid-template-rows: auto auto 1fr auto; gap: 2.5vh; padding: 8vh 0 6vh; }}
.pin h2 {{ text-align: center; margin: 0; padding: 0 20px; font-size: clamp(1.7rem, 1rem + 2.6vw, 3rem); color: #fff; }}
.track {{ position: relative; height: 92px; }}
.rail {{ position: absolute; left: 0; top: 0; display: flex; gap: 8px; will-change: transform; transition: transform .25s ease-out; }}
.bar {{ width: 118px; height: 92px; border-radius: 14px; padding: 8px 12px; display: grid; align-content: space-between; opacity: .38; transition: opacity .2s, transform .2s; }}
.bar.i {{ background: #1f6fae; }} .bar.iv {{ background: #f6d5bd; color: #151616; }} .bar.v {{ background: #8cc6f0; color: #151616; }}
.bar .n {{ font-size: .8rem; opacity: .75; }} .bar b {{ font-size: 2rem; line-height: 1; }}
.bar.on {{ opacity: 1; transform: scale(1.06); box-shadow: 0 0 0 4px var(--yellow); }}
.head {{ position: absolute; left: 50%; top: -14px; bottom: -14px; width: 4px; margin-left: -2px; background: var(--yellow); border-radius: 2px; }}
.harps {{ align-self: center; justify-self: center; width: min(900px, 96vw); }}
.hp {{ display: grid; grid-template-columns: auto 1fr; align-items: center; column-gap: 14px; }}
.lab {{ font-weight: 700; font-size: clamp(.95rem, .7rem + .9vw, 1.4rem); text-align: right; line-height: 1.1; }}
.lab small {{ display: block; font-weight: 400; font-size: .7em; color: #aab3c6; }}
.lab.out {{ color: #f6d5bd; }} .lab.in {{ color: #8cc6f0; }} .lab.hl {{ color: #8d95a8; font-weight: 400; font-size: clamp(.8rem, .6rem + .5vw, 1rem); }}
.row {{ position: relative; height: 2.1em; font-size: clamp(1rem, .7rem + 1.1vw, 1.6rem); }}
.nt {{ position: absolute; top: 50%; transform: translate(-50%, -50%); font-weight: 700; color: #6e7689; padding: .05em .3em; border-radius: 8px; transition: all .15s; }}
.blow .nt.lit {{ background: #f6d5bd; color: #151616; }}
.draw .nt.lit {{ background: #8cc6f0; color: #151616; }}
.harp-photo {{ position: relative; }}
.harp-photo img {{ width: 100%; height: auto; max-width: none; display: block; }}
.hole {{ position: absolute; top: 25.1%; height: 51.9%; width: 5.61%; border: 4px solid transparent; border-radius: 6px; box-sizing: border-box; transition: border-color .15s; }}
.hole .num {{ position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); font-style: normal; font-weight: 700; color: rgba(255,255,255,.55); font-size: clamp(.75rem, .5rem + .8vw, 1.2rem); }}
.hole.lit {{ border-color: var(--yellow); }}
.hole.lit .num {{ color: var(--yellow); }}
.tones {{ text-align: center; margin: .8em 0 0; color: #aab3c6; font-size: clamp(1rem, .8rem + .6vw, 1.3rem); }}
.credit {{ margin-top: 1em; font-size: .8rem; color: #7f889c; }}
.credit a {{ color: #aab3c6; }}
.tones b {{ color: #fff; letter-spacing: .03em; }}
@media (max-width: 560px) {{ .hp {{ column-gap: 6px; }} .lab small {{ display: none; }} }}
.say {{ text-align: center; padding: 0 20px; }}
.say .big {{ font-size: clamp(1.4rem, 1rem + 1.6vw, 2.2rem); font-weight: 700; color: #fff; min-height: 1.3em; }}
.say .big em {{ font-style: normal; color: var(--yellow); }}
.say p {{ margin: .4em 0 0; color: #aab3c6; font-size: .95rem; }}
.listen {{ display: inline-flex; gap: .5rem; align-items: center; margin-top: .9rem; min-height: 2.8rem; padding: 0 1.3rem; border-radius: 999px; border: 1.5px solid rgba(255,255,255,.5); background: transparent; color: #fff; font: 700 1rem var(--sans); cursor: pointer; }}
.listen[aria-pressed="true"] {{ background: var(--yellow); color: #151616; border-color: var(--yellow); }}

/* ---------- Abschnitte */
.sec {{ max-width: 1120px; margin: 0 auto; padding: 72px 22px 8px; }}
.sec > h2 {{ margin-bottom: 1em; text-align: center; }}
/* Keine Kartenkästen: Bild + Text direkt auf dem Grund, links ausgerichtet (gegen Template-Optik) */
.three {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 28px; }}
.three.two {{ grid-template-columns: repeat(2, 1fr); }}
.three figure {{ margin: 0; }}
.three img {{ border-radius: 12px; border: 1px solid var(--rule); margin-bottom: 14px; }}
.three b {{ display: block; font-size: 1.15rem; margin-bottom: .2em; }}
.three a {{ font-weight: 700; }}
@media (max-width: 860px) {{ .three, .three.two {{ grid-template-columns: 1fr; }} }}
.mock-start {{ background: #f1efe9; color: #151616; border-radius: 12px; margin-bottom: 14px; overflow: hidden; font-size: 12px; padding-bottom: 8px; }}
.ms-top {{ display: flex; align-items: center; gap: 10px; background: #fff; padding: 10px 14px; border-bottom: 1px solid #ddd8cc; font-size: 15px; }}
.ms-top img {{ border-radius: 7px; }}
.ms-tiles {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; padding: 14px 14px 6px; }}
.ms-tile {{ background: #fff; border: 1px solid #ddd8cc; border-radius: 12px; padding: 14px 6px 12px; text-align: center; font-weight: 700; font-size: 15px; }}
.ms-tile svg {{ display: block; width: 34px; height: 34px; margin: 0 auto 6px; fill: #8b6600; }}
.mock-start p {{ margin: 6px 14px; color: #5a564c; line-height: 1.4; }}
.facts {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: 32px; list-style: none; padding: 0; margin: 0; max-width: 46rem; }}
.facts li {{ border-top: 1px solid var(--rule); padding: .7em 0; }}
@media (max-width: 560px) {{ .facts {{ grid-template-columns: 1fr; }} }}
.price {{ color: var(--soft); max-width: 40em; margin: 1.2em 0 0; }}
.marquee {{ overflow: hidden; width: 100vw; margin: 0 0 0 calc(50% - 50vw); padding: 8px 0 24px; }}
.belt {{ display: flex; gap: 16px; width: max-content; list-style: none; margin: 0; padding: 0 22px; animation: belt 80s linear infinite; }}
.marquee:hover .belt, .marquee:focus-within .belt {{ animation-play-state: paused; }}
@keyframes belt {{ to {{ transform: translateX(-50%); }} }}
.belt a {{ display: grid; grid-template-rows: auto 1fr auto; gap: 8px; width: 270px; height: 100%; padding: 20px; background: var(--raised); border: 1px solid var(--rule); border-radius: 20px; color: var(--ink); text-decoration: none; transition: transform .2s, border-color .2s; }}
.belt a:hover, .belt a:focus-visible {{ transform: translateY(-5px); border-color: #c9a800; }}
.belt img.gimg {{ width: calc(100% + 40px); max-width: none; margin: -20px -20px 6px; border-radius: 20px 20px 0 0; aspect-ratio: 3 / 2; object-fit: cover; }}
.belt .t {{ color: var(--soft); font-size: .92rem; line-height: 1.45; }}
.belt .go {{ justify-self: start; font-weight: 700; font-size: .92rem; text-decoration: underline; text-underline-offset: .2em; color: var(--link); }}

/* ---------- Abschluss */
.final {{ margin-top: 64px; background: var(--yellow); color: #151616; text-align: center; }}
.final .in {{ max-width: 44rem; margin: 0 auto; padding: 80px 22px 88px; }}
.final img.icon {{ width: 136px; height: 136px; border-radius: 32px; margin: 0 auto; box-shadow: 0 6px 0 rgba(21,22,22,.85); }}
.final h2 {{ font-size: clamp(2.4rem, 1.4rem + 4vw, 4.2rem); line-height: 1; margin: .7em 0 .4em; color: #151616; }}
.final p {{ font-size: 1.15rem; margin: 0 auto 1.4em; max-width: 32em; }}
.final .big {{ display: inline-flex; align-items: center; min-height: 4rem; padding: 0 2.6rem; border-radius: 999px; background: #151616; color: var(--yellow); font-size: 1.3rem; font-weight: 700; text-decoration: none; }}
.final .steps {{ display: flex; flex-direction: column; align-items: center; gap: 14px; }}
.final .big.ghost {{ background: transparent; color: #151616; border: 2.5px solid #151616; min-height: 3.4rem; font-size: 1.1rem; }}
.final .small {{ font-size: .95rem; margin-top: 1.4em; }}
@media (max-width: 560px) {{ .final .steps {{ align-items: stretch; }} .final .big {{ justify-content: center; padding: 0 1.2rem; }} }}
.proto-note {{ background: #151616; color: #fff; text-align: center; font-size: .85rem; padding: 6px; }}

@media (prefers-reduced-motion: reduce) {{
  .p-hero h1 span, .p-hero .lead, .p-hero .acts, .p-phone {{ animation: none; opacity: 1; transform: none; }}
  .stage {{ height: auto; }} .pin {{ position: static; height: auto; }}
  .rail {{ transition: none; }} .belt {{ animation: none; }} .marquee {{ overflow-x: auto; }}
}}
</style>
</head>
<body>
<div class="proto-note">Prototype – not published</div>
<section class="p-hero"><div class="wrap">
  <div>
    <h1><span>Find the chords of a song.</span><span>Play them on the harmonica.</span></h1>
    <p class="lead">HarmoniChords is an Android app. It detects key, tempo and chords and shows which harmonica holes fit each chord while the song plays.</p>
    <div class="acts"><a class="btn" href="#get">Test the app</a><a class="btn ghost" href="#scene">See an example</a></div>
  </div>
  <div class="p-phone"><div class="scr">
    <img src="{href('/img/grid.webp')}" width="760" height="470" alt="Chord grid of the app: one box per beat, current beat in yellow">
    <div class="cardwrap"><div class="side" aria-hidden="true"><span style="top:18%">Bend ↑</span><span style="top:35%" class="h">Hole</span><span style="top:46.5%">Blow ↑</span><span style="top:57.5%" class="i">Draw ↓</span><span style="top:79%" class="i">Bend ↓</span></div>
    <img src="{href('/img/harp-card.webp')}" width="760" height="508" alt="Harmonica chart of the app for F7: bends when breathing out on top, hole numbers, blow notes, draw notes, bends when breathing in at the bottom"></div>
  </div></div>
</div></section>

<section class="stage" id="scene"><div class="pin">
  <h2>Example: a blues in A, played on a D harmonica</h2>
  <div class="track"><div class="rail">{bars}</div><div class="head"></div></div>
  <div class="harps">{harp_photo()}</div>
  <div class="say"><div class="big" aria-live="polite"></div>
    <p>Scroll to move through the 12 bars. The holes marked in yellow sound the current chord – this is how the app shows them.</p>
    <button class="listen" type="button" aria-pressed="false">▶ Play with sound</button>
    <p class="credit">Music: “OctoBlues” by Kevin MacLeod (<a href="https://incompetech.com" rel="noopener">incompetech.com</a>), licensed under <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener">CC BY 4.0</a>, excerpt. Key and chords detected by HarmoniChords.</p></div>
</div></section>

<section class="sec">
  <h2>From audio file to chord grid in three steps</h2>
  <div class="three">
    <figure><div class="mock-start" role="img" aria-label="Start screen of the app with the buttons Record and Open file">
      <div class="ms-top"><img src="{href('/img/icon-64.png')}" width="30" height="30" alt=""><b>HarmoniChords</b></div>
      <div class="ms-tiles"><div class="ms-tile"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 14a3 3 0 0 0 3-3V5a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3zm5-3a5 5 0 0 1-10 0H5a7 7 0 0 0 6 6.92V21h2v-3.08A7 7 0 0 0 19 11h-2z"/></svg>Record</div>
      <div class="ms-tile"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-8l-2-2z"/></svg>Open file</div></div>
      <p>No songs yet. Record something or open an audio file – HarmoniChords detects key, time and chords and shows them as a grid.</p>
    </div><b>1. Open a song</b>Choose an audio file (MP3, WAV, FLAC, M4A, OGG) or record with the microphone.</figure>
    <figure><img src="{href('/img/grid-numbers.webp')}" width="760" height="470" alt="Chord grid with numbers" loading="lazy"><b>2. Wait about a minute</b>The app detects key, tempo, time signature and chords. Everything runs on your phone.</figure>
    <figure><img src="{href('/img/harp-card.webp')}" width="760" height="508" alt="Harmonica chart" loading="lazy"><b>3. Play along</b>The grid follows the song. Below it you see the holes for the current chord.</figure>
  </div>
</section>

<section class="sec">
  <h2>Also for guitar and piano</h2>
  <p class="price" style="margin:0 0 1.4em">In the app you choose your instrument: harmonica, guitar or piano. The chord grid stays the same; the chart below it changes.</p>
  <div class="three two">
    <figure><img src="{href('/img/guitar-card.webp')}" width="760" height="394" alt="Guitar chord diagrams" loading="lazy"><b>Guitar</b>Chord diagrams with fingering, capo and alternate tunings. <a href="{href('/guitar/')}">More</a></figure>
    <figure><img src="{href('/img/piano-card.webp')}" width="760" height="394" alt="Keyboard diagrams" loading="lazy"><b>Piano</b>A keyboard diagram for every chord. <a href="{href('/piano/')}">More</a></figure>
  </div>
</section>

<section class="sec">
  <h2>Details and price</h2>
  <ul class="facts"><li>For Android phones</li><li>Analysis runs on the phone, no internet needed</li><li>No account, no ads</li><li>Move a song up or down by up to 12 semitones</li><li>Play slower or faster: 50 to 150 %</li><li>Loop single bars for practice</li><li>App in 21 languages</li><li>Long-press a chord to correct it</li></ul>
  <p class="price">The test version is free. Later there will be a free version and an optional one-time purchase. No subscription.</p>
</section>

<section class="sec">
  <h2>Guides</h2>
  <div class="marquee"><ul class="belt">{guides}{guides.replace('<li>', '<li aria-hidden="true">').replace('<a ', '<a tabindex="-1" ')}</ul></div>
</section>

<section class="final" id="get"><div class="in">
  <img class="icon" src="{href('/img/icon-512.png')}" width="136" height="136" alt="">
  <h2>Test HarmoniChords</h2>
  <p>The app is in a closed test on Google Play. Testing is free. You need an Android phone and a Google account. Two steps, in this order:</p>
  <div class="steps">
    <a class="big" href="{B.F.GROUP_URL}" target="_blank" rel="noopener">1. Join the tester group</a>
    <a class="big ghost" href="{B.F.TEST_URL}" target="_blank" rel="noopener">2. Open the test page on Google Play</a>
  </div>
  <p class="small">Joining the group unlocks the test. On the test page, tap <b>Become a tester</b>, then install the app from Google Play.</p>
</div></section>
<footer><div class="wrap"><div><p>HarmoniChords by Nice Developments · <a href="{href('/privacy/')}">Privacy policy</a></p></div></div></footer>

<script>
(function () {{
  var SONG = {json.dumps(SONG)}, LABEL = {json.dumps(LABEL)}, WAY = {json.dumps(WAY)}, HOLES = {json.dumps(HOLES)}, IO = {json.dumps(IN_OUT)}, TONES = {json.dumps(TONES)};
  var stage = document.querySelector(".stage"), rail = document.querySelector(".rail"), track = document.querySelector(".track");
  var bars = rail.querySelectorAll(".bar"), holes = document.querySelectorAll(".hole"), nts = document.querySelectorAll(".nt"), tones = document.querySelector(".tones b"), say = document.querySelector(".say .big");
  var btn = document.querySelector(".listen"), reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var last = -1, playing = false;

  function show(pos) {{
    var n = SONG.length; pos = Math.max(0, Math.min(n - 0.001, pos));
    var i = Math.floor(pos), f = pos - i, b = bars[i];
    var x = b.offsetLeft + f * b.offsetWidth;
    rail.style.transform = "translateX(" + (track.clientWidth / 2 - x) + "px)";
    if (i === last) return; last = i;
    for (var k = 0; k < bars.length; k++) bars[k].classList.toggle("on", k === i);
    var ch = SONG[i];
    for (var h = 0; h < holes.length; h++) holes[h].classList.toggle("lit", HOLES[ch].indexOf(+holes[h].dataset.h) >= 0);
    var row = IO[ch] === "out" ? "blow" : "draw";
    for (var q = 0; q < nts.length; q++) nts[q].classList.toggle("lit", nts[q].parentNode.classList.contains(row) && HOLES[ch].indexOf(+nts[q].dataset.h) >= 0);
    tones.textContent = TONES[ch];
    say.innerHTML = "Bar " + (i + 1) + ": <em>" + LABEL[i] + "</em> – " + WAY[ch];
  }}
  function onScroll() {{
    if (playing || reduce) return;
    var r = stage.getBoundingClientRect(), h = stage.offsetHeight - innerHeight;
    show(Math.min(1, Math.max(0, -r.top / h)) * SONG.length);
  }}

  // Echte Aufnahme; die Szene folgt der Abspielzeit (Takt = BAR_S Sekunden ab CLIP_LEAD).
  var audio = null;
  function tick() {{
    if (!playing) return;
    var p = (audio.currentTime - {CLIP_LEAD}) / {BAR_S};
    show(Math.max(0, p)); requestAnimationFrame(tick);
  }}
  function stop() {{ playing = false; btn.setAttribute("aria-pressed", "false"); btn.textContent = "▶ Play with sound"; if (audio) audio.pause(); last = -1; onScroll(); }}
  btn.addEventListener("click", function () {{
    if (playing) {{ stop(); return; }}
    if (!audio) {{ audio = new Audio("{href('/audio/octoblues-12bar.mp3')}"); audio.addEventListener("ended", stop); }}
    audio.currentTime = 0; playing = true; last = -1;
    btn.setAttribute("aria-pressed", "true"); btn.textContent = "❚❚ Stop";
    audio.play().then(function () {{ requestAnimationFrame(tick); }}).catch(stop);
  }});
  addEventListener("scroll", onScroll, {{ passive: true }});
  addEventListener("resize", function () {{ last = -1; onScroll(); }});
  if (reduce) show(0); else onScroll();
}})();
</script>
</body>
</html>
"""
out = ROOT / "_proto" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(page, encoding="utf-8", newline="\n")
print("ok", out)
