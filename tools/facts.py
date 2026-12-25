"""Zentrale Fakten und Schalter der HarmoniChords-Website - EINE Stelle fuer alle Sprachen.

=====================================================================================================
FAHRPLAN-SCHALTER  RELEASED
-----------------------------------------------------------------------------------------------------
Solange False: Alle Download-Knoepfe fuehren zur Beta (Google Group nicedevelopments + Test-Link).
Sobald HarmoniChords in Google Play OEFFENTLICH ist:
  1. RELEASED = True setzen   -> alle Knoepfe zeigen auf PLAY_URL (mit &hl=<sprache>), Texte "Beta" verschwinden
  2. python -I tools/build.py && python -I tools/check_site.py
  3. pruefen: grep -r "groups.google" --include=*.html .   (darf nur noch im Beta-Hinweis der FAQ stehen: nichts)
  4. commit + push, danach IndexNow/Search Console (siehe README, Abschnitt Fahrplan)
=====================================================================================================

Quellen fuer alle Produktaussagen: D:/Claude/ChordGrid/store/listing-en.md, store/RELEASE.md, CLAUDE.md des Projekts.
Store-Fassung: KEIN YouTube-/Online-Import, kein Internet - auf der Website nie YouTube als Funktion nennen.
"""

RELEASED = True

PLAY_ID = "com.nicedevelopments.harmonichords"
PLAY_URL = f"https://play.google.com/store/apps/details?id={PLAY_ID}"
GROUP_URL = "https://groups.google.com/g/nicedevelopments"
TEST_URL = f"https://play.google.com/apps/testing/{PLAY_ID}"

# NoteScan (Noten fotografieren und anhoeren, Paket com.nicedevelopments.vomblatt). Stand 29.11.2026 im geschlossenen
# Test, gleiche Testergruppe wie HarmoniChords. Sobald NoteScan oeffentlich ist: NOTESCAN_RELEASED = True.
NOTESCAN_RELEASED = True
NOTESCAN_PLAY = "https://play.google.com/store/apps/details?id=com.nicedevelopments.vomblatt"
NOTESCAN_TEST = "https://play.google.com/apps/testing/com.nicedevelopments.vomblatt"

# Windows-Fassung (Microsoft Store, live seit 24.12.2026): eigener Einmalkauf, alles freigeschaltet
WINDOWS_STORE = "https://apps.microsoft.com/detail/9NR3HNQGFKQW"

CHEATSHEET_SITE = "https://harmonica-cheatsheet.netlify.app"
CHEATSHEET_PLAY = "https://play.google.com/store/apps/details?id=com.nicedevelopments.cheatsheet"
# Sprachpfade der Cheatsheet-Website (dort vorhanden: en an der Wurzel, de/es/fr/id/it/pt/ru)
CHEATSHEET_LANGS = {"en": "/", "de": "/de/", "es": "/es/", "fr": "/fr/", "it": "/it/", "pt": "/pt/"}
CHEATSHEET_WHAT_KEY = "/guides/what-key-harmonica/"   # englische Anleitung "What key harmonica"

FACTS = {
    "formats": "MP3, WAV, FLAC, M4A/AAC, OGG",
    "transpose": "±12",
    "tempo_min": "50",
    "tempo_max": "150",
    "app_languages": "21",
    "harp_tunings": "Richter, Paddy Richter, Natural Minor, Harmonic Minor, Wilde Rock, PowerDraw",
    "guitar_tunings": "Standard, Drop D, Eb Standard, D Standard, Drop C, DADGAD, Open G, Open D, Open E",
}


def fill(text: str) -> str:
    for k, v in FACTS.items():
        text = text.replace("{" + k + "}", v)
    return text
