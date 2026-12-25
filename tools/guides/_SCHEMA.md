# Format einer Anleitung (tools/guides/<id>.py)

Jede Datei definiert genau ein Wörterbuch `G`. Der Dateiname (`<id>`) ist die interne ID (englisch, mit `_` statt `-`).

```python
G = {
    "order": 3,                         # Reihenfolge in Übersicht/Fußzeile
    "related": ["capo_chart", "harmonica_guitar_key_chart"],   # 2–3 andere IDs (nur vorhandene werden gezeigt)
    "en": {
        "slug": "capo-chart",           # URL-Teil, Kleinbuchstaben, Bindestriche, Hauptsuchbegriff
        "nav": "Capo chart",            # kurzer Name für Fußzeile/Brotkrumen (≤ 30 Zeichen)
        "title": "Capo Chart: Transpose Any Song With a Capo (+ Calculator)",   # <title>, ≤ 65 Zeichen
        "desc": "…",                    # Meta-Beschreibung, 120–155 Zeichen, mit Suchbegriff, macht Lust auf den Klick
        "h1": "Capo chart: …",          # Überschrift
        "lead": "…",                    # 1–2 Sätze, beantwortet die Suchfrage SOFORT (Featured Snippet)
        "body": [ …Blöcke… ],
    },
    "de": { … gleiche Schlüssel, eigener deutscher slug und eigene deutsche Suchbegriffe … },
}
```

## Blöcke in `body`
- `("h2", "Text")`, `("h3", "Text")`, `("p", "Text")`
- `("ul", ["…", "…"])`, `("ol", ["…", "…"])`
- `("table", ["Kopf 1", "Kopf 2"], [["a", "b"], ["c", "d"]])`
- `("tip", "Text")` – gelber Hinweiskasten
- `("img", "<bildname>", "Alt-Text", "Bildunterschrift")` – Bildnamen: `harp-card` (Mundharmonika-Karte der App, Akkord F7,
  F-Mundharmonika), `numbers-card` (dieselbe Karte in Stufen: 4⁷, b3 …), `grid` (Akkordraster F7/C7 in Positionsfarben,
  aktueller Schlag gelb), `grid-numbers` (dasselbe Raster als 4⁷/1⁷), `guitar-card` (Griffbilder F7 und C7 mit
  Fingernummern), `piano-card` (Klaviaturen F7 und C7)
- `("app", "Ein Satz, warum HarmoniChords hier hilft.", "home"|"guitar"|"piano")` – Kasten mit Knopf zur App-Seite.
  **Genau einmal pro Anleitung**, an der Stelle, wo der Leser merkt „von Hand ist das mühsam“ (meist nach der
  manuellen Methode). Kein Werbegeschrei – sachlich, ein Satz.
- `("get", "Ein Satz.")` – kurzer Store-Hinweis direkt hinter der wichtigsten Tabelle, Knopf führt zum Play-Eintrag.
  Höchstens einmal, nur auf Seiten mit vielen Google-Besuchern (seit 25.12.2026).
- `("tool", "capo")` – interaktiver Rechner Griffform + Kapo → klingende Tonart → Mundharmonika (1./2./3. Position).
  Nur in harmonica_guitar_key_chart und capo_chart.
- `("faq", [("Frage?", "Antwort."), …])` – 3–5 echte Fragen aus der Suche („People also ask“), kurze Antworten.

## Text-Auszeichnung
`**fett**`, `*kursiv*`, hochgestellt `G^7^`, Links `[Text](ziel)` mit Zielen:
- `guide:<id>` andere Anleitung (z. B. `guide:capo_chart`), `page:home` / `page:guitar` / `page:piano` App-Seiten
- `cheatsheet:/` Startseite der Schwester-Website Harmonica Cheatsheet, `cheatsheet:/guides/what-key-harmonica/`
  (englische Anleitung dort), `cheatsheet-play` Play-Eintrag von Harmonica Cheatsheet
- `https://…` externe Quelle (sparsam, nur seriös, z. B. Wikipedia)

## Regeln (verbindlich)
1. **Musikalisch korrekt.** Jede Tabelle selbst nachrechnen. Mundharmonika: 10-Loch-Richter, Blasen C E G C E G C E G C,
   Ziehen D G B D F A B D F A (C-Harp). 1. Position = Tonart der Harp, 2. = Quarte höher bzw. Quinte tiefer (C-Harp → G),
   3. = Ganzton über der Harp (C-Harp → D, dorisch/Moll). Enharmonik musikalisch sinnvoll (Bb statt A# in F-Dur).
2. **Nur echte App-Funktionen** nennen (Quelle: `D:\Claude\ChordGrid\store\listing-en.md`). Die Website-Fassung hat
   **keinen YouTube-/Link-Import** – nie YouTube, Spotify o. ä. als Quelle in der App nennen. Audio kommt aus Dateien
   (MP3, WAV, FLAC, M4A/AAC, OGG), aus „Teilen“ anderer Apps oder aus der eigenen Mikrofonaufnahme. Android, offline,
   kein Konto, keine Werbung. Keine erfundenen Zahlen (Genauigkeit in %, Nutzerzahlen, Bewertungen).
3. **Erst helfen, dann werben.** Die Seite muss die Suchfrage auch ohne App vollständig beantworten (Methode von Hand,
   Tabelle, Beispiele). Die App ist die Abkürzung, nicht die einzige Lösung.
4. **Keine fremden Marken- oder Songtexte**, keine Liedzeilen. Bekannte Songs nur als Beispiel für eine Akkordfolge
   nennen, wenn die Akkorde sicher stimmen; im Zweifel weglassen.
5. Schreibstil: konkret, freundlich, du-Form im Deutschen, kurze Absätze, keine Floskeln („In der heutigen Zeit…“),
   kein KI-Geschwafel. Fachbegriffe beim ersten Auftreten kurz erklären. Englisch: amerikanische Schreibweise.
6. Im Deutschen heißt das Instrument „Mundharmonika“ (umgangssprachlich auch „Harp“ ok im Fließtext, aber Titel/
   Überschriften: Mundharmonika). Englisch: „harmonica“ (nicht „harp“ in Titeln).
7. Länge: 900–1600 Wörter je Sprache. Mindestens eine Tabelle, wenn das Thema eine Übersicht hergibt.
8. Die deutsche Fassung ist keine Wort-für-Wort-Übersetzung: deutsche Suchbegriffe (z. B. „Tonart eines Liedes
   bestimmen“, „Kapodaster Tabelle“, „Akkorde herausfinden“), deutsche Notennamen bleiben international (B = H wird
   kurz erwähnt, wo es zählt; im Text international „B“/„Bb“ wie in der App).
9. Die Datei muss ein gültiges Python-Modul sein (UTF-8, keine f-Strings nötig). Prüfen mit
   `python -I -c "import sys; sys.path.insert(0,'tools'); import guides.<id> as m; print(len(m.G['en']['body']))"`.
