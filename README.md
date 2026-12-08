# HarmoniChords – Website

Produktseite und kleiner Wissens-Hub der Android-App **HarmoniChords** (Akkorderkennung mit Griffbildern für
Mundharmonika, Gitarre und Klavier). Repository `NiceDevelopments/harmonichords`, GitHub Pages aus `main`/Wurzel.

**Adresse:** <https://nicedevelopments.github.io/harmonichords/> – Englisch an der Wurzel, weitere Sprachen unter
`/<code>/` (de, es, pt, fr, it, ja). Datenschutz: `/privacy/` und `/datenschutz/` (handgeschrieben, `noindex`).

## Bauen und prüfen

```
python -I tools/build.py        # erzeugt alle index.html, sitemap.xml, robots.txt
python -I tools/check_site.py   # Links, Bilder, JSON-LD, hreflang, Titel/Beschreibung, verbotene Wörter
python -I tools/serve.py        # Vorschau: http://localhost:8765/harmonichords/
python tools/prep_images.py     # nur bei neuen App-Aufnahmen (braucht Pillow)
```

Die erzeugten `index.html` nie direkt ändern. Texte:

| Datei | Inhalt |
|---|---|
| `tools/facts.py` | **Fahrplan-Schalter `RELEASED`**, Links (Google Group, Test-Link, Play, Harmonica Cheatsheet), Fakten |
| `tools/content_<sprache>.py` | Startseiten Mundharmonika / Gitarre / Klavier, Oberflächentexte, Beta-Kasten |
| `tools/guides/<id>.py` | eine Anleitung, alle Sprachen darin; Format und Regeln: `tools/guides/_SCHEMA.md` |
| `js/scene.js`, `css/home.css` | Startseite mit Scroll-Szene (seit 29.11.2026): echte Aufnahme „OctoBlues“ (Kevin MacLeod, CC BY 4.0, `audio/`), Akkorde aus der HarmoniChords-Analyse, Löcher auf dem echten Mundharmonika-Foto. Texte: Block `C["home2"]` je Sprache; Aufbau `home_v2()` in `tools/build.py`. Startbildschirm-Texte kommen aus den App-Übersetzungen (`D:\Claude\ChordGrid\tools\translations`) |
| `js/demo.js` | Kapo-Rechner (und die alte Live-Demo, nicht mehr eingebunden) |
| `img/guides/` | Kartenbilder der Anleitungen, lokal erzeugt (`tools/gen_guide_images*.sh`), geprüft, übernommen mit `tools/place_guide_images.py` |
| `css/site.css` | einziges Stylesheet; Schrift TeX Gyre Heros (GUST Font License) wie in der App |

Bilder in `img/` sind echte Emulator-Aufnahmen der App (deutsche Oberfläche). Für fremdsprachige Seiten werden nur
sprachneutrale Ausschnitte genutzt (Mundharmonika-Karte, Raster, Griffbilder, Klaviatur).

**Verboten in allen Texten:** YouTube/Spotify o. ä. als Quelle der App (die Store-Fassung hat keinen Online-Import),
erfundene Zahlen (Genauigkeit, Nutzer, Bewertungen), Liedtexte. `check_site.py` prüft YouTube/Spotify automatisch.

## Fahrplan

| | Wann | Aufgabe |
|---|---|---|
| [x] 29.11. | **vor dem ersten Push** | Datenschutz-URL in der Play Console von `…/harmonichords/` auf `…/harmonichords/privacy/` ändern (Inhaber, Play Console). Bis dahin zeigt die eingetragene URL nach dem Push auf die Startseite statt auf die Erklärung. |
| [ ] | vor dem ersten Push | Prüfen, ob die Kapo-Funktion der Gitarre (seit 29.11.2026) im nächsten Store-Build ist – sonst Kapo-Aussagen (Startseiten Gitarre, Anleitung capo_chart) vor dem Push kürzen |
| [x] 29.11. | vor dem ersten Push | Google Group `nicedevelopments@googlegroups.com` als Testergruppe im geschlossenen Test „Alpha“ eintragen (sonst kommen Beigetretene nicht an die App). Test-Link prüfen: `https://play.google.com/apps/testing/com.nicedevelopments.harmonichords` |
| [x] 29.11. | nach dem Push | Search Console (Sitemap eingereicht; Indexierungsanträge über `D:\Claude\App-Marketing\indexierung-warteschlange.md`) (Property `https://nicedevelopments.github.io/` besteht): Sitemap `…/harmonichords/sitemap.xml` einreichen, Startseite + 3 wichtigste Anleitungen zur Indexierung beantragen; Bing + IndexNow (Schlüssel im Root-Repo) |
| [ ] | nach dem Push | Rückverweise von der Harmonica-Cheatsheet-Website auf HarmoniChords (Marketing-Hauptsitzung / Cheatsheet-Sitzung) – umgekehrt verlinkt diese Seite schon auf Cheatsheet (Kasten „More apps by Nice Developments“ + Fußzeile) |
| [~] | **sobald HarmoniChords öffentlich im Play Store ist** – lokal vorbereitet am 08.12.2026 (RELEASED = True, Knöpfe „Get the app“, Preis-FAQ ohne „Testversion“ in 7 Sprachen), **Push erst, wenn die Play-Seite öffentlich ist und Gideon zustimmt** | In `tools/facts.py` `RELEASED = True` → alle Knöpfe zeigen auf den Play-Eintrag (mit Sprache und `referrer=utm_source=website…` für die Akquisitionsberichte), der Beta-Kasten wird zum Download-Kasten. Dann bauen, prüfen (`grep -r groups.google --include=*.html .` muss leer sein), pushen, IndexNow. FAQ-Antwort „Is it free?“ an den dann gültigen Gratisumfang anpassen. |
| [ ] | sobald NoteScan öffentlich im Play Store ist | In `tools/facts.py` `NOTESCAN_RELEASED = True` → der NoteScan-Kasten (Klavierseite oben, sonst unten) zeigt auf den Play-Eintrag statt auf die Testseite; Text „Currently in a closed test …“ in allen 7 Sprachen (`more_apps.notescan.text`) entfernen |
| [ ] | 4 Wochen nach dem Push | Search Console: Impressionen je Seite/Sprache. Anleitungen in die Sprachen übersetzen, deren Startseite ≥ 50 Impressionen/28 Tage hat (wie Stay Awake). |
| [ ] | Phase 2 (erst nach dem Store-Start + Nachfrage-Prüfung) | Song-Seiten „What key harmonica for <Song>“ baut **diese Website** (Absprache Marketing-Hauptsitzung 29.11.2026); jede verlinkt auf die allgemeine Cheatsheet-Seite what-key-harmonica. Keine Liedtexte, keine Noten aus fremden Quellen, nur belegte Tonarten. Details: `D:\Claude\ChordGrid\store\website-seo-strategie.md` |
| [ ] | sobald englische App-Aufnahmen existieren | Ganze Bildschirmfotos der App auch auf den englischen Seiten zeigen (heute nur Ausschnitte, weil die Aufnahmen deutsch sind) |

## Veröffentlichen

```
git add -A && git commit -m "…" && git push origin main
gh api repos/NiceDevelopments/harmonichords/pages --jq '.status, .html_url'
```

Alle internen Verweise beginnen mit `/harmonichords/` – das Repository nicht umbenennen.
