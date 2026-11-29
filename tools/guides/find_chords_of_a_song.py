# Anleitung: Akkorde eines Songs herausfinden (nach Gehör und mit Akkorderkennung)
G = {
    "order": 5,
    "related": ["find_key_of_a_song", "nashville_number_system", "roman_numeral_chords"],
    "en": {
        "slug": "find-chords-of-a-song",
        "nav": "Find the chords of a song",
        "title": "How to Find the Chords of a Song by Ear or With an App",
        "desc": "Find the chords of a song by ear in 6 steps: key, bass line, chords of the key, major or minor. How chord detection apps work and where they make mistakes.",
        "h1": "How to find the chords of a song",
        "lead": "Find the key, follow the bass line to get the roots, try the chords of that key and check whether "
                "each one is major or minor. A chord detection app does this automatically from an audio file; "
                "check its result by ear.",
        "body": [
            ("h2", "Finding chords by ear in 6 steps"),
            ("p", "You need an instrument and a recording you can stop and repeat. Perfect pitch is not needed. "
                  "Work in short sections of four or eight bars."),
            ("h3", "1. Find the key"),
            ("p", "The **key** is set by the note that sounds like \"home\", where the song comes to rest. Hum "
                  "the last note of the chorus or the final chord and find that note on your instrument. The key "
                  "tells you which chords are likely. Details: "
                  "[finding the key of a song](guide:find_key_of_a_song)."),
            ("h3", "2. Follow the bass"),
            ("p", "The bass usually plays the **root** of each chord (the note the chord is named after), "
                  "especially on the first beat of the bar. Find the lowest notes one by one on your instrument. "
                  "This gives you the outline of the progression, for example A … D … E … A. On small speakers "
                  "the bass is hard to hear; use headphones."),
            ("h3", "3. Try the chords of the key"),
            ("p", "Most songs use mainly the chords of one key. In a major key, six chords cover nearly everything. "
                  "Start with I, IV, V and vi; they appear in most pop, rock, folk and country songs:"),
            ("table", ["Key", "I", "ii", "iii", "IV", "V", "vi"],
             [["C", "C", "Dm", "Em", "F", "G", "Am"],
              ["G", "G", "Am", "Bm", "C", "D", "Em"],
              ["D", "D", "Em", "F#m", "G", "A", "Bm"],
              ["A", "A", "Bm", "C#m", "D", "E", "F#m"],
              ["E", "E", "F#m", "G#m", "A", "B", "C#m"],
              ["F", "F", "Gm", "Am", "Bb", "C", "Dm"]]),
            ("p", "Common chords from outside the key: the flat seven (bVII, e.g. G in A major), the minor "
                  "four (iv, e.g. Dm in A major) and, in minor keys, the major five (E in A minor)."),
            ("h3", "4. Major or minor"),
            ("p", "With the root found, play the major and the minor chord along with the recording. The wrong "
                  "one clashes, because its **third** (the middle note of the chord) does not match. Major "
                  "usually sounds brighter, minor darker. Sevenths (G7, Am7) add one note; if the plain chord "
                  "fits, keep it."),
            ("h3", "5. Count the beats"),
            ("p", "Count 1-2-3-4. Chords usually change on the **one**, sometimes on beat three. Write the chart "
                  "bar by bar, e.g. | A | D | A | E |. A change that seems to come before the one is often a "
                  "*push* (anticipation): the band plays the next chord an eighth note early."),
            ("h3", "6. Compare with common progressions"),
            ("table", ["Progression", "Example in G", "Where you hear it"],
             [["I – V – vi – IV", "G – D – Em – C", "Many pop and rock songs"],
              ["I – vi – IV – V", "G – Em – C – D", "1950s ballads, doo-wop"],
              ["I – IV – V – IV", "G – C – D – C", "Rock, country, folk"],
              ["ii – V – I", "Am – D – G", "Jazz standards, soul"],
              ["I – bVII – IV – I", "G – F – C – G", "Classic rock, Mixolydian riffs"],
              ["12-bar blues", "G – C – G – G | C – C – G – G | D – C – G – D", "Blues, rock 'n' roll"]]),
            ("p", "If the first two or three chords match one of these patterns, guess the next chord and check "
                  "it by ear. Thinking in numbers like this is the basis of the "
                  "[Nashville number system](guide:nashville_number_system)."),
            ("tip", "Play a passage at 70 % speed (same pitch) and loop a single bar. Fast changes are easier to "
                    "hear that way."),
            ("h2", "Chord websites"),
            ("p", "Chord websites are a quick start, but most charts are written by volunteers. Common errors: "
                  "wrong key, a capo that is not mentioned, simplified chords or chords from a different live "
                  "version, changes in the wrong bar. Compare two or three versions and play each along with the "
                  "recording. Where they disagree, go by what you hear."),
            ("h2", "How automatic chord detection works"),
            ("p", "A **chord detector** (chord finder app) analyzes the audio for you. Most tools, with classic "
                  "signal processing or machine learning, use these steps:"),
            ("ol", ["**Pitch classes (chroma):** the audio is split into short frames. For each frame the "
                    "software measures how strongly each of the 12 notes C, C#, D … B sounds, in any "
                    "octave. A C major chord shows up as strong C, E and G.",
                    "**Bass:** the lowest range is analyzed separately to find the bass note. This is how slash "
                    "chords like D/F# are detected.",
                    "**Beat tracking:** the software finds the beats, the downbeats (the ones) and the tempo, so "
                    "the chords can be placed in bars.",
                    "**Chord candidates:** each beat gets scores for many possible chords (C, Cm, C7, Csus4 …).",
                    "**Smoothing:** a sequence decoder (often a hidden Markov model with the Viterbi algorithm) "
                    "picks the most plausible chain of chords and removes jumps that last only a fraction of a "
                    "second.",
                    "**Key detection:** the distribution of notes and typical cadences give the key, so the "
                    "chords are spelled correctly (F# rather than Gb in D major)."]),
            ("h3", "What chord detection handles well"),
            ("ul", ["Clear band recordings, backing tracks and acoustic demos with audible bass",
                    "Songs with major, minor and seventh chords",
                    "Steady tempo with changes on the beat",
                    "A first draft of the chart in about a minute"]),
            ("h3", "Where chord detection makes mistakes"),
            ("ul", ["**Dense mixes:** distorted guitars produce strong overtones, and power chords have no third, "
                    "so major or minor cannot be decided from the sound.",
                    "**Live and phone recordings:** room echo, crowd noise and an unbalanced mix blur the notes.",
                    "**Loud vocals or solos:** melody notes are taken for chord tones.",
                    "**Complex jazz harmony:** 9, 11, 13, altered chords and fast changes are hard to tell apart; "
                    "a careful tool then shows the simpler chord.",
                    "**Sparse passages:** intros, breaks or a single riff may contain too few notes for a "
                    "full chord."]),
            ("p", "The result is a draft that you confirm by ear."),
            ("img", "grid", "HarmoniChords chord grid with F7 and C7 in position colors, the current beat "
                    "highlighted in yellow", "The detected chords as a bar-by-bar grid that follows the playback."),
            ("app", "HarmoniChords detects chords, key and tempo from an audio file or a recording on your "
                    "Android phone, offline; you correct a wrong chord by long-pressing it.", "guitar"),
            ("h2", "Check and correct the result"),
            ("ol", ["Play the song and follow the grid. Note where a chord sounds wrong.",
                    "Loop those bars and slow them down.",
                    "Check the root against the bass, then check major or minor.",
                    "Compare with the key: a chord far outside the key is suspicious unless you clearly hear it.",
                    "Correct the chord. In repeated sections, the same correction usually applies to every "
                    "chorus."]),
            ("img", "guitar-card", "Guitar chord charts for F7 and C7 with finger numbers",
             "Chord charts with fingering for checking a chord on the guitar."),
            ("p", "When the chart is correct, you can read it as numbers or Roman numerals and play it in any key. "
                  "See [Roman numeral chords](guide:roman_numeral_chords)."),
            ("faq", [("Is there an app that tells you the chords of a song?",
                      "Yes. Chord detector apps analyze an audio file or a recording and list the chords with "
                      "their timing. The result is a good draft; dense or live recordings need checking by ear."),
                     ("How do I figure out chords by ear as a beginner?",
                      "Find the home note (key), follow the bass to get the roots, then try major and minor on "
                      "each root. Start with the I, IV, V and vi chords of the key."),
                     ("Can a chord finder work from an MP3?",
                      "Yes. MP3 works as well as WAV, FLAC, M4A or OGG; only very low bitrates cause problems. "
                      "The quality of the mix matters more than the format."),
                     ("Why do chord websites often show different chords?",
                      "They are usually written by fans from different versions, sometimes with a capo or in a "
                      "different key. Compare several and check against the recording."),
                     ("How do I learn songs by ear faster?",
                      "Learn the common progressions, think in numbers instead of chord names, and practice "
                      "short sections slowed down in a loop.")]),
        ],
    },
    "de": {
        "slug": "akkorde-herausfinden",
        "nav": "Akkorde herausfinden",
        "title": "Akkorde herausfinden: nach Gehör oder per App",
        "desc": "Akkorde eines Liedes herausfinden in 6 Schritten: Tonart, Bass, Akkorde der Tonart, Dur oder Moll. "
                "Wie Apps zur Akkorderkennung arbeiten und wo sie irren.",
        "h1": "Akkorde eines Liedes herausfinden",
        "lead": "Bestimme die Tonart, hör am Bass die Grundtöne heraus, probier die Akkorde dieser Tonart aus und "
                "prüf jeweils Dur oder Moll. Eine App zur Akkorderkennung macht das automatisch aus einer "
                "Audiodatei; das Ergebnis prüfst du mit dem Ohr.",
        "body": [
            ("h2", "Akkorde nach Gehör herausfinden in 6 Schritten"),
            ("p", "Du brauchst dein Instrument und eine Aufnahme, die du anhalten und wiederholen kannst. Ein "
                  "absolutes Gehör ist nicht nötig. Arbeite in kurzen Stücken von vier oder acht Takten."),
            ("h3", "1. Tonart bestimmen"),
            ("p", "Die **Tonart** erkennst du am Ton, der nach „Zuhause“ klingt; dort kommt das Lied zur Ruhe. "
                  "Summ den letzten Ton des Refrains oder den Schlussakkord mit und such diesen Ton auf deinem "
                  "Instrument. Die Tonart sagt dir, welche Akkorde wahrscheinlich sind. Genauer: "
                  "[Tonart eines Liedes bestimmen](guide:find_key_of_a_song)."),
            ("h3", "2. Dem Bass folgen"),
            ("p", "Der Bass spielt meist den **Grundton** des Akkords (den Ton, nach dem der Akkord heißt), vor "
                  "allem auf der Eins des Takts. Such die tiefsten Töne nacheinander auf deinem Instrument. So "
                  "bekommst du das Gerüst der Akkordfolge, zum Beispiel A … D … E … A. Auf kleinen Lautsprechern "
                  "ist der Bass schwer zu hören; nimm Kopfhörer."),
            ("h3", "3. Akkorde der Tonart ausprobieren"),
            ("p", "Die meisten Lieder bleiben weitgehend in einer Tonart. In Dur decken sechs Akkorde fast alles ab. "
                  "Fang mit der I., IV., V. und VI. Stufe an; sie kommen in den meisten Pop-, Rock-, Folk- und "
                  "Schlagerliedern vor:"),
            ("table", ["Tonart", "I", "ii", "iii", "IV", "V", "vi"],
             [["C-Dur", "C", "Dm", "Em", "F", "G", "Am"],
              ["G-Dur", "G", "Am", "Bm", "C", "D", "Em"],
              ["D-Dur", "D", "Em", "F#m", "G", "A", "Bm"],
              ["A-Dur", "A", "Bm", "C#m", "D", "E", "F#m"],
              ["E-Dur", "E", "F#m", "G#m", "A", "B", "C#m"],
              ["F-Dur", "F", "Gm", "Am", "Bb", "C", "Dm"]]),
            ("p", "Die Tabelle nutzt internationale Namen wie die App: **B** ist das deutsche H, **Bb** das "
                  "deutsche B. Häufige Akkorde von außerhalb der Tonart: die erniedrigte Sieben (bVII, etwa G "
                  "in A-Dur), die Moll-Vier (iv, etwa Dm in A-Dur) und in Moll die Dur-Fünf (E in A-Moll)."),
            ("h3", "4. Dur oder Moll"),
            ("p", "Zum gefundenen Grundton spielst du Dur- und Mollakkord zur Aufnahme. Der falsche reibt, "
                  "weil seine **Terz** (der mittlere Ton des Akkords) nicht passt. Dur klingt meist heller, Moll "
                  "dunkler. Septakkorde (G7, Am7) haben einen Ton mehr; passt der einfache Akkord, bleib dabei."),
            ("h3", "5. Mitzählen"),
            ("p", "Zähl 1-2-3-4. Akkorde wechseln meist auf der **Eins**, manchmal auf der Drei. Schreib das "
                  "Ergebnis Takt für Takt auf, etwa | A | D | A | E |. Kommt ein Wechsel scheinbar vor der Eins, "
                  "ist es oft eine *Vorziehung* (englisch „push“): Die Band spielt den nächsten Akkord eine "
                  "Achtel zu früh."),
            ("h3", "6. Mit häufigen Akkordfolgen vergleichen"),
            ("table", ["Folge", "Beispiel in G-Dur", "Wo sie vorkommt"],
             [["I – V – vi – IV", "G – D – Em – C", "Viele Pop- und Rocksongs"],
              ["I – vi – IV – V", "G – Em – C – D", "Balladen der 1950er, Doo-Wop"],
              ["I – IV – V – IV", "G – C – D – C", "Rock, Country, Folk"],
              ["ii – V – I", "Am – D – G", "Jazz, Soul"],
              ["I – bVII – IV – I", "G – F – C – G", "Classic Rock, mixolydische Riffs"],
              ["12-Takt-Blues", "G – C – G – G | C – C – G – G | D – C – G – D", "Blues, Rock ’n’ Roll"]]),
            ("p", "Passen die ersten zwei, drei Akkorde zu einem dieser Muster, kannst du den nächsten raten und "
                  "dann prüfen. Dieses Denken in Stufen ist die Grundlage des "
                  "[Nashville Number System](guide:nashville_number_system)."),
            ("tip", "Spiel eine Stelle mit 70 % Tempo (bei gleicher Tonhöhe) und wiederhole einen einzelnen Takt "
                    "in der Schleife. So hörst du schnelle Wechsel leichter."),
            ("h2", "Akkorde von Websites"),
            ("p", "Akkordseiten sind ein schneller Einstieg, die meisten Grifftabellen schreiben aber Fans. "
                  "Häufige Fehler: falsche Tonart, ein nicht erwähnter Kapodaster, vereinfachte oder aus einer "
                  "anderen Live-Fassung übernommene Akkorde, Wechsel im falschen Takt. Vergleich zwei oder drei "
                  "Versionen und spiel jede zur Aufnahme. Wo sie sich widersprechen, entscheidet dein Gehör."),
            ("h2", "Wie automatische Akkorderkennung funktioniert"),
            ("p", "Eine **App zur Akkorderkennung** wertet das Audio für dich aus. Die meisten Verfahren, ob "
                  "klassische Signalverarbeitung oder maschinelles Lernen, arbeiten in diesen Schritten:"),
            ("ol", ["**Tonhöhenklassen (Chroma):** Das Audio wird in kurze Abschnitte zerlegt. Für jeden misst "
                    "die Software, wie stark jeder der 12 Töne C, C#, D … B klingt, in jeder Oktave. Ein "
                    "C-Dur-Akkord zeigt sich als starkes C, E und G.",
                    "**Bass:** Der tiefe Bereich wird gesondert ausgewertet. So erkennt die Software "
                    "Slash-Akkorde wie D/F#.",
                    "**Beat-Tracking:** Die Software findet die Schläge, die Einsen und das Tempo, damit die "
                    "Akkorde in Takte passen.",
                    "**Akkordkandidaten:** Jeder Schlag bekommt Bewertungen für viele mögliche Akkorde (C, Cm, "
                    "C7, Csus4 …).",
                    "**Glättung:** Ein Folge-Decoder (oft ein Hidden-Markov-Modell mit Viterbi-Algorithmus) "
                    "wählt die plausibelste Akkordkette und entfernt Sprünge, die nur Sekundenbruchteile "
                    "dauern.",
                    "**Tonart:** Aus der Verteilung der Töne und typischen Schlusswendungen ergibt sich die "
                    "Tonart. Damit schreibt die Software die Akkorde richtig (F# statt Gb in D-Dur)."]),
            ("h3", "Was die Akkorderkennung gut kann"),
            ("ul", ["Klare Bandaufnahmen, Backing Tracks und Akustik-Demos mit hörbarem Bass",
                    "Lieder aus Dur-, Moll- und Septakkorden",
                    "Gleichmäßiges Tempo mit Wechseln auf dem Schlag",
                    "Einen ersten Entwurf nach etwa einer Minute"]),
            ("h3", "Wo die Akkorderkennung Fehler macht"),
            ("ul", ["**Dichte Mischungen:** Verzerrte Gitarren erzeugen starke Obertöne, und Powerchords haben "
                    "keine Terz; Dur oder Moll lässt sich aus dem Klang nicht entscheiden.",
                    "**Live- und Handyaufnahmen:** Hall, Publikum und eine unausgewogene Mischung verwischen die "
                    "Töne.",
                    "**Lauter Gesang oder Soli:** Melodietöne werden für Akkordtöne gehalten.",
                    "**Komplexe Jazz-Harmonik:** 9, 11, 13, alterierte Akkorde und schnelle Wechsel sind schwer "
                    "zu trennen; ein vorsichtiges Verfahren zeigt dann den einfacheren Akkord.",
                    "**Dünne Stellen:** Intros, Breaks oder ein einzelnes Riff enthalten oft zu wenige Töne für "
                    "einen vollen Akkord."]),
            ("p", "Das Ergebnis ist ein Entwurf, den du mit dem Ohr bestätigst."),
            ("img", "grid", "Akkordraster von HarmoniChords mit F7 und C7 in Positionsfarben, aktueller Schlag "
                    "gelb markiert", "Die erkannten Akkorde als Raster Takt für Takt, das beim Abspielen mitläuft."),
            ("app", "HarmoniChords erkennt Akkorde, Tonart und Tempo aus einer Audiodatei oder Aufnahme auf dem "
                    "Android-Telefon, offline; einen falschen Akkord korrigierst du per Gedrückthalten.", "guitar"),
            ("h2", "Ergebnis prüfen und korrigieren"),
            ("ol", ["Spiel das Lied ab und lies im Raster mit. Merk dir Stellen, an denen ein Akkord falsch "
                    "klingt.",
                    "Leg diese Takte in eine Schleife und verlangsame sie.",
                    "Prüf den Grundton am Bass, dann Dur oder Moll.",
                    "Vergleich mit der Tonart: Ein Akkord weit außerhalb ist verdächtig, wenn du ihn nicht "
                    "deutlich hörst.",
                    "Korrigier den Akkord. In wiederkehrenden Teilen gilt dieselbe Korrektur meist in jedem "
                    "Refrain."]),
            ("img", "guitar-card", "Gitarren-Griffbilder für F7 und C7 mit Fingernummern",
             "Griffbilder mit Fingersatz zum Prüfen eines Akkords auf der Gitarre."),
            ("p", "Stimmt das Raster, kannst du es als Zahlen oder römische Stufen lesen und in jeder Tonart "
                  "spielen. Siehe [Stufenakkorde mit römischen Ziffern](guide:roman_numeral_chords)."),
            ("faq", [("Gibt es eine App, die Akkorde eines Liedes erkennt?",
                      "Ja. Apps zur Akkorderkennung werten eine Audiodatei oder Aufnahme aus und zeigen die "
                      "Akkorde mit Zeitpunkt. Das Ergebnis ist ein guter Entwurf; dichte oder Live-Aufnahmen "
                      "solltest du mit dem Ohr prüfen."),
                     ("Wie finde ich als Anfänger Akkorde nach Gehör heraus?",
                      "Grundton der Tonart suchen, dem Bass folgen, dann auf jedem Grundton Dur und Moll "
                      "ausprobieren. Beginne mit der I., IV., V. und VI. Stufe."),
                     ("Funktioniert Akkorderkennung auch mit MP3?",
                      "Ja, MP3 geht genauso wie WAV, FLAC, M4A oder OGG. Wichtiger als das Format ist, wie "
                      "klar die Aufnahme gemischt ist."),
                     ("Warum stehen auf Akkordseiten oft unterschiedliche Akkorde?",
                      "Sie stammen meist von Fans, aus verschiedenen Fassungen, teils mit Kapodaster oder in "
                      "anderer Tonart. Vergleich mehrere und prüf sie an der Aufnahme."),
                     ("Ist H dasselbe wie B?",
                      "Ja. Im Deutschen heißt der Ton H, international B. Das deutsche B heißt international "
                      "Bb. Apps und die meisten Akkordseiten nutzen die internationale Schreibweise.")]),
        ],
    },
}
