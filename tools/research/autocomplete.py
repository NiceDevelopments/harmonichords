"""Google-Autocomplete fuer Saatbegriffe abfragen (Schaetzung der Suchnachfrage, kein Volumen).

Aufruf: python -I tools/research/autocomplete.py  -> schreibt tools/research/autocomplete.json
Erweitert jeden Saatbegriff zusaetzlich mit " a".." z" (Alphabet-Suppe) fuer die wichtigsten Saaten.
"""
import json, time, urllib.parse, urllib.request, pathlib, sys

SEEDS = {
    "en": {
        "deep": ["chord finder", "chord detector", "harmonica chords", "what key harmonica",
                  "harmonica and guitar", "find chords of a song", "nashville number system",
                  "how to find the key of a song", "chord recognition app", "harmonica for song"],
        "flat": ["chords of a song app", "app that tells you the chords of a song", "chord finder from audio",
                 "chord finder mp3", "chord finder app android", "song key finder", "bpm finder",
                 "harmonica holder guitar", "what harmonica to use with guitar", "harmonica neck holder key",
                 "harmonica backing tracks", "play harmonica along with songs", "harmonica tabs for songs",
                 "blues harmonica jam", "roman numeral chords", "chord progression numbers",
                 "transpose chords", "capo chart", "capo transpose", "slash chords", "figure out chords by ear",
                 "piano chords of a song", "chordify alternative", "chord ai alternative", "moises chords",
                 "how to play harmonica with a band", "harmonica position chart", "what key is this song in",
                 "song in e what harmonica", "harmonica chord chart", "guitar chords for song", "chord detection",
                 "chords from youtube", "jam along app", "how to learn songs by ear", "chord grid"],
    },
    "de": {
        "deep": ["akkorde erkennen", "mundharmonika", "tonart erkennen", "akkorde herausfinden"],
        "flat": ["akkorde erkennen app", "akkorde eines liedes herausfinden", "welche mundharmonika für welches lied",
                 "mundharmonika und gitarre", "mundharmonika halter gitarre", "mundharmonika akkorde",
                 "mundharmonika tonart", "tonart eines liedes bestimmen", "akkorde transponieren",
                 "kapodaster tabelle", "stufen akkorde", "nashville number system", "akkordfolge zahlen",
                 "akkorde nach gehör", "bpm herausfinden", "mundharmonika backing track",
                 "mundharmonika mitspielen", "blues mundharmonika", "akkorde klavier lied", "akkorde gitarre lied",
                 "chordify alternative", "akkord app", "lieder nach gehör spielen"],
    },
    "es": {"deep": ["acordes de canciones", "armónica"],
           "flat": ["detector de acordes", "app para sacar acordes", "como sacar los acordes de una cancion",
                    "tonalidad de una cancion", "armonica y guitarra", "que armonica usar", "acordes armonica"]},
    "pt": {"deep": ["cifras", "gaita"],
           "flat": ["detector de acordes", "app para tirar acordes", "como tirar acordes de uma musica",
                    "tom da musica", "gaita e violão", "qual gaita usar", "acordes gaita"]},
    "fr": {"deep": ["accords chanson", "harmonica"],
           "flat": ["détecteur d'accords", "trouver les accords d'une chanson", "tonalité d'une chanson",
                    "harmonica et guitare", "quel harmonica choisir", "accords harmonica"]},
}

def suggest(q, hl):
    url = ("https://suggestqueries.google.com/complete/search?client=firefox&hl=%s&q=%s"
           % (hl, urllib.parse.quote(q)))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        data = json.loads(r.read().decode("utf-8", "replace"))
    return data[1]

def main():
    out = {}
    for hl, groups in SEEDS.items():
        res = {}
        for seed in groups["flat"] + groups["deep"]:
            res[seed] = suggest(seed, hl); time.sleep(0.25)
        for seed in groups["deep"]:
            for ch in "abcdefghijklmnopqrstuvwxyz":
                q = seed + " " + ch
                res[q] = suggest(q, hl); time.sleep(0.25)
        out[hl] = res
        print(hl, len(res), file=sys.stderr)
    p = pathlib.Path(__file__).with_name("autocomplete.json")
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__":
    main()
