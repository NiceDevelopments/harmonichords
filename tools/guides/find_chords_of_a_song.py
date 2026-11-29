# Anleitung: Akkorde eines Songs herausfinden (nach Gehör und mit Akkorderkennung)
G = {
    "order": 5,
    "related": ["find_key_of_a_song", "nashville_number_system", "roman_numeral_chords"],
    "en": {
        "slug": "find-chords-of-a-song",
        "nav": "Find the chords of a song",
        "title": "How to Find the Chords of a Song (by Ear or With an App)",
        "desc": "Find the chords of a song by ear in 6 steps: key, bass line, likely chords, major or minor. Plus how chord detector apps work and where they go wrong.",
        "h1": "How to find the chords of a song",
        "lead": "To find the chords of a song by ear, work out the key, follow the bass line to get the roots, "
                "try the chords that belong to that key and listen whether each one is major or minor. A chord "
                "detector app does the same job automatically from an audio file, but you should still check the "
                "result by ear.",
        "body": [
            ("h2", "Figure out chords by ear: the method in 6 steps"),
            ("p", "You don't need perfect pitch. What you need is an instrument, a recording you can stop and "
                  "repeat, and a bit of patience. Work in short sections – four or eight bars at a time."),
            ("h3", "1. Find the key first"),
            ("p", "The **key** is the note that sounds like \"home\" – the place where the song comes to rest. Hum "
                  "the last note of the chorus or the final chord and search for that note on your instrument. "
                  "Once you know the home note, you know which chords are likely. Our guide on "
                  "[finding the key of a song](guide:find_key_of_a_song) explains this step in detail."),
            ("h3", "2. Follow the bass"),
            ("p", "The bass usually plays the **root** of each chord (the note the chord is named after), most of "
                  "all on the first beat of the bar. Listen to the lowest notes and find them one by one on your "
                  "instrument. This gives you the skeleton of the progression: A … D … E … A, for example. If you "
                  "can't hear the bass on small speakers, use headphones."),
            ("h3", "3. Try the chords of the key"),
            ("p", "Most songs stay largely inside one key. In a major key, six chords do almost all the work. "
                  "Start with I, IV, V and vi – they cover a huge share of pop, rock, folk and country:"),
            ("table", ["Key", "I", "ii", "iii", "IV", "V", "vi"],
             [["C", "C", "Dm", "Em", "F", "G", "Am"],
              ["G", "G", "Am", "Bm", "C", "D", "Em"],
              ["D", "D", "Em", "F#m", "G", "A", "Bm"],
              ["A", "A", "Bm", "C#m", "D", "E", "F#m"],
              ["E", "E", "F#m", "G#m", "A", "B", "C#m"],
              ["F", "F", "Gm", "Am", "Bb", "C", "Dm"]]),
            ("p", "Common guests from outside the key are the flat seven (bVII, e.g. G in A major), the minor "
                  "four (iv, e.g. Dm in A major) and, in minor keys, the major five (E in A minor)."),
            ("h3", "4. Major or minor?"),
            ("p", "Once you have the root, play the major and the minor chord against the recording. The wrong "
                  "one clashes clearly, because the **third** – the middle note of the chord – rubs against what "
                  "you hear. As a rough guide: major sounds open and bright, minor sounds darker. Sevenths (G7, "
                  "Am7) add one more note; if a plain chord sounds right, keep it plain."),
            ("h3", "5. Count the beats"),
            ("p", "Count along: 1-2-3-4. Chords change on the **one** most of the time, sometimes halfway through "
                  "the bar on beat three. Write the chart bar by bar, e.g. | A | D | A | E |. If a change seems "
                  "to land before the one, it is often a *push* (an anticipation): the band hits the next chord "
                  "an eighth note early."),
            ("h3", "6. Use typical progressions as a shortcut"),
            ("table", ["Progression", "Example in G", "Where you hear it"],
             [["I – V – vi – IV", "G – D – Em – C", "Countless pop and rock songs"],
              ["I – vi – IV – V", "G – Em – C – D", "1950s ballads, doo-wop"],
              ["I – IV – V – IV", "G – C – D – C", "Rock, country, folk"],
              ["ii – V – I", "Am – D – G", "Jazz standards, soul"],
              ["I – bVII – IV – I", "G – F – C – G", "Classic rock, Mixolydian riffs"],
              ["12-bar blues", "G – C – G – G | C – C – G – G | D – C – G – D", "Blues, rock 'n' roll"]]),
            ("p", "If you recognize one of these patterns after two or three chords, you can usually guess the "
                  "next one – then check it by ear. Thinking in numbers like this is the core of the "
                  "[Nashville number system](guide:nashville_number_system)."),
            ("tip", "Slow it down. Playing a passage at 70 % speed (without changing the pitch) and looping a "
                    "single bar makes fast changes much easier to hear."),
            ("h2", "Chord sheets from websites: useful, but check them"),
            ("p", "Chord websites are a quick starting point, but most charts are made by volunteers. Typical "
                  "problems: the wrong key, a capo that isn't mentioned, chords simplified or copied from a "
                  "different live version, and changes placed in the wrong bar. Compare two or three versions "
                  "and play each against the recording. Where they disagree, your ears decide."),
            ("h2", "Automatic chord detection: how a chord finder works"),
            ("p", "A **chord detector** (or chord finder app) does the listening for you. Most tools, whether "
                  "classic signal processing or machine learning, follow the same basic steps:"),
            ("ol", ["**Pitch classes (chroma):** the audio is split into short frames, and for each frame the "
                    "software measures how strongly each of the 12 notes C, C#, D … B sounds, no matter in which "
                    "octave. A C major chord shows up as strong C, E and G.",
                    "**Bass:** the lowest range is analyzed separately to find the bass note – that's how slash "
                    "chords like D/F# are recognized.",
                    "**Beat tracking:** the software finds the beats, the downbeats (the ones) and the tempo, so "
                    "the chords can be placed into bars.",
                    "**Chord candidates:** each beat gets scores for many possible chords (C, Cm, C7, Csus4 …).",
                    "**Smoothing:** a sequence decoder (often a hidden Markov model with the Viterbi algorithm) "
                    "picks the most plausible chain of chords and suppresses flickering jumps that last only a "
                    "fraction of a second.",
                    "**Key detection:** the overall note distribution and typical cadences tell the software "
                    "which key the song is in, so it can spell the chords correctly (F# rather than Gb in D "
                    "major)."]),
            ("h3", "What it does well"),
            ("ul", ["Clear band recordings, backing tracks and acoustic demos with audible bass",
                    "Songs built from major, minor and seventh chords",
                    "Steady tempo with changes on the beat",
                    "Saving you most of the work: the rough chart is there in about a minute"]),
            ("h3", "Where it goes wrong"),
            ("ul", ["**Dense mixes:** distorted guitars produce strong overtones, and power chords have no third "
                    "at all – major or minor can't be decided from the sound alone.",
                    "**Live and phone recordings:** room echo, crowd noise and an unbalanced mix blur the notes.",
                    "**Loud vocals or solos:** melody notes get mistaken for chord tones.",
                    "**Complex jazz harmony:** extensions like 9, 11, 13 and altered chords, plus fast changes, are "
                    "hard to tell apart; a careful tool falls back to the simpler chord.",
                    "**Sparse passages:** intros, breaks or a lone riff may simply contain too few notes for a "
                    "full chord."]),
            ("p", "None of this makes automatic detection useless – it means the result is a draft that you "
                  "confirm by ear."),
            ("img", "grid", "HarmoniChords chord grid with F7 and C7 in position colors, the current beat "
                    "highlighted in yellow", "The detected chords as a bar-by-bar grid that follows the playback."),
            ("app", "HarmoniChords detects chords, key and tempo from an audio file or your own recording right "
                    "on your Android phone, offline, and you correct any wrong chord with a long press.", "guitar"),
            ("h2", "Check and correct the result"),
            ("ol", ["Play the song and follow the grid. Mark spots where the chord sounds wrong.",
                    "Loop those bars and slow them down.",
                    "Use the bass trick: is the root right? Then check major or minor.",
                    "Compare with the key: a chord far outside the key is suspicious unless you clearly hear it.",
                    "Correct the chord and move on. In repeating sections, the same fix usually applies to every "
                    "chorus."]),
            ("img", "guitar-card", "Guitar chord charts for F7 and C7 with finger numbers",
             "Chord charts with fingering help you check a chord right away on the guitar."),
            ("p", "Once the chart is right, switching to numbers or Roman numerals lets you play it in any key "
                  "– see [Roman numeral chords](guide:roman_numeral_chords)."),
            ("faq", [("Is there an app that tells you the chords of a song?",
                      "Yes. Chord detector apps analyze an audio file or a recording and list the chords with "
                      "their timing. Results are a good draft, but dense or live recordings need checking by ear."),
                     ("How do I figure out chords by ear as a beginner?",
                      "Find the home note (key), follow the bass to get the roots, then try major and minor on "
                      "each root. Start with the I, IV, V and vi chords of the key."),
                     ("Can a chord finder work from an MP3?",
                      "Yes. MP3 works as well as WAV, FLAC, M4A or OGG; very low bitrates and heavy compression "
                      "only matter in extreme cases. The quality of the mix matters far more than the format."),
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
        "title": "Akkorde herausfinden: nach Gehör oder per App erkennen",
        "desc": "Akkorde eines Liedes herausfinden in 6 Schritten: Tonart, Bass, passende Akkorde, Dur oder Moll. "
                "Dazu: Wie Akkorde-erkennen-Apps arbeiten und wo sie irren.",
        "h1": "Akkorde herausfinden – nach Gehör und mit Akkorderkennung",
        "lead": "Um die Akkorde eines Liedes herauszufinden, bestimmst du zuerst die Tonart, hörst am Bass die "
                "Grundtöne heraus, probierst die Akkorde dieser Tonart aus und prüfst jeweils Dur oder Moll. "
                "Eine App zur Akkorderkennung erledigt das automatisch aus einer Audiodatei – das Ergebnis "
                "solltest du trotzdem mit dem Ohr gegenprüfen.",
        "body": [
            ("h2", "Akkorde nach Gehör erkennen: so gehst du vor"),
            ("p", "Ein absolutes Gehör brauchst du nicht. Du brauchst dein Instrument, eine Aufnahme, die du "
                  "anhalten und wiederholen kannst, und etwas Geduld. Arbeite in kurzen Stücken – vier oder acht "
                  "Takte auf einmal."),
            ("h3", "1. Zuerst die Tonart"),
            ("p", "Die **Tonart** erkennst du am Ton, der nach „Zuhause“ klingt – dort kommt das Lied zur Ruhe. "
                  "Summ den letzten Ton des Refrains oder den Schlussakkord mit und such diesen Ton auf deinem "
                  "Instrument. Mit dem Grundton der Tonart weißt du, welche Akkorde wahrscheinlich sind. Wie das "
                  "genau geht, steht in der Anleitung [Tonart eines Liedes bestimmen](guide:find_key_of_a_song)."),
            ("h3", "2. Dem Bass folgen"),
            ("p", "Der Bass spielt meist den **Grundton** des Akkords (den Ton, nach dem der Akkord heißt), vor "
                  "allem auf der Eins des Takts. Hör auf die tiefsten Töne und such sie nacheinander. So bekommst "
                  "du das Gerüst der Akkordfolge, zum Beispiel A … D … E … A. Auf kleinen Lautsprechern geht der "
                  "Bass oft unter – nimm Kopfhörer."),
            ("h3", "3. Die Akkorde der Tonart ausprobieren"),
            ("p", "Die meisten Lieder bleiben weitgehend in einer Tonart. In Dur tragen sechs Akkorde fast alles. "
                  "Fang mit der I., IV., V. und VI. Stufe an – damit kommst du bei Pop, Rock, Folk und Schlager "
                  "erstaunlich weit:"),
            ("table", ["Tonart", "I", "ii", "iii", "IV", "V", "vi"],
             [["C-Dur", "C", "Dm", "Em", "F", "G", "Am"],
              ["G-Dur", "G", "Am", "Bm", "C", "D", "Em"],
              ["D-Dur", "D", "Em", "F#m", "G", "A", "Bm"],
              ["A-Dur", "A", "Bm", "C#m", "D", "E", "F#m"],
              ["E-Dur", "E", "F#m", "G#m", "A", "B", "C#m"],
              ["F-Dur", "F", "Gm", "Am", "Bb", "C", "Dm"]]),
            ("p", "Die Tabelle nutzt internationale Namen wie die App: **B** ist das deutsche H, **Bb** das "
                  "deutsche B. Häufige Gäste von außerhalb der Tonart sind die erniedrigte Sieben (bVII, etwa G "
                  "in A-Dur), die Moll-Vier (iv, etwa Dm in A-Dur) und in Moll die Dur-Fünf (E in A-Moll)."),
            ("h3", "4. Dur oder Moll?"),
            ("p", "Hast du den Grundton, spielst du Dur- und Mollakkord zur Aufnahme. Der falsche reibt deutlich, "
                  "weil die **Terz** – der mittlere Ton des Akkords – nicht passt. Als Faustregel klingt Dur offen "
                  "und hell, Moll dunkler. Septakkorde (G7, Am7) haben einen Ton mehr; klingt der einfache Akkord "
                  "schon richtig, bleib dabei."),
            ("h3", "5. Mitzählen"),
            ("p", "Zähl mit: 1-2-3-4. Akkorde wechseln meistens auf der **Eins**, manchmal in der Taktmitte auf "
                  "der Drei. Schreib das Ergebnis Takt für Takt auf, etwa | A | D | A | E |. Kommt ein Wechsel "
                  "scheinbar vor der Eins, ist es oft eine *Vorziehung* (englisch „push“): Die Band spielt den "
                  "nächsten Akkord eine Achtel zu früh an."),
            ("h3", "6. Typische Akkordfolgen als Abkürzung"),
            ("table", ["Folge", "Beispiel in G-Dur", "Wo sie vorkommt"],
             [["I – V – vi – IV", "G – D – Em – C", "Unzählige Pop- und Rocksongs"],
              ["I – vi – IV – V", "G – Em – C – D", "Balladen der 1950er, Doo-Wop"],
              ["I – IV – V – IV", "G – C – D – C", "Rock, Country, Folk"],
              ["ii – V – I", "Am – D – G", "Jazz, Soul"],
              ["I – bVII – IV – I", "G – F – C – G", "Classic Rock, mixolydische Riffs"],
              ["12-Takt-Blues", "G – C – G – G | C – C – G – G | D – C – G – D", "Blues, Rock ’n’ Roll"]]),
            ("p", "Erkennst du nach zwei, drei Akkorden eines dieser Muster, kannst du den nächsten meist "
                  "erraten und dann prüfen. Genau dieses Denken in Stufen steckt hinter dem "
                  "[Nashville Number System](guide:nashville_number_system)."),
            ("tip", "Mach es langsamer. Eine Stelle mit 70 % Tempo (bei gleicher Tonhöhe) und einen einzelnen "
                    "Takt in der Schleife zu hören, macht schnelle Wechsel viel leichter erkennbar."),
            ("h2", "Akkorde von Websites: praktisch, aber prüfen"),
            ("p", "Akkordseiten sind ein schneller Einstieg, aber die meisten Grifftabellen schreiben Fans. "
                  "Typische Fehler: falsche Tonart, ein verschwiegener Kapodaster, vereinfachte oder aus einer "
                  "anderen Live-Fassung übernommene Akkorde, Wechsel im falschen Takt. Vergleich zwei oder drei "
                  "Versionen und spiel jede zur Aufnahme. Wo sie sich widersprechen, entscheidet dein Ohr."),
            ("h2", "Akkorde automatisch erkennen: wie eine App das macht"),
            ("p", "Eine **App zur Akkorderkennung** nimmt dir das Hinhören ab. Egal ob klassische "
                  "Signalverarbeitung oder maschinelles Lernen – die meisten Verfahren arbeiten in diesen "
                  "Schritten:"),
            ("ol", ["**Tonhöhenklassen (Chroma):** Das Audio wird in kurze Abschnitte zerlegt. Für jeden misst "
                    "die Software, wie stark jeder der 12 Töne C, C#, D … B klingt, egal in welcher Oktave. Ein "
                    "C-Dur-Akkord zeigt sich als starkes C, E und G.",
                    "**Bass:** Der tiefe Bereich wird gesondert ausgewertet. So erkennt die Software "
                    "Slash-Akkorde wie D/F#.",
                    "**Beat-Tracking:** Die Software findet die Schläge, die Einsen und das Tempo, damit die "
                    "Akkorde in Takte passen.",
                    "**Akkordkandidaten:** Jeder Schlag bekommt Bewertungen für viele mögliche Akkorde (C, Cm, "
                    "C7, Csus4 …).",
                    "**Glättung:** Ein Folge-Decoder (oft ein Hidden-Markov-Modell mit Viterbi-Algorithmus) "
                    "wählt die plausibelste Akkordkette und unterdrückt Sprünge, die nur Sekundenbruchteile "
                    "dauern.",
                    "**Tonart:** Aus der Verteilung der Töne und typischen Schlusswendungen ergibt sich die "
                    "Tonart – damit schreibt die Software die Akkorde richtig (F# statt Gb in D-Dur)."]),
            ("h3", "Was die Akkorderkennung gut kann"),
            ("ul", ["Klare Bandaufnahmen, Backing Tracks und Akustik-Demos mit hörbarem Bass",
                    "Lieder aus Dur-, Moll- und Septakkorden",
                    "Gleichmäßiges Tempo mit Wechseln auf dem Schlag",
                    "Dir den Großteil der Arbeit abnehmen: Der Entwurf steht nach etwa einer Minute"]),
            ("h3", "Wo sie sich irrt"),
            ("ul", ["**Dichte Mischungen:** Verzerrte Gitarren erzeugen starke Obertöne, und Powerchords haben gar "
                    "keine Terz – Dur oder Moll lässt sich aus dem Klang allein nicht entscheiden.",
                    "**Live- und Handyaufnahmen:** Hall, Publikum und eine unausgewogene Mischung verwischen die "
                    "Töne.",
                    "**Lauter Gesang oder Soli:** Melodietöne werden für Akkordtöne gehalten.",
                    "**Komplexe Jazz-Harmonik:** Optionen wie 9, 11, 13, alterierte Akkorde und schnelle Wechsel "
                    "sind schwer zu trennen; ein vorsichtiges Verfahren nimmt dann den einfacheren Akkord.",
                    "**Dünne Stellen:** Intros, Breaks oder ein einzelnes Riff enthalten oft zu wenige Töne für "
                    "einen vollen Akkord."]),
            ("p", "Nutzlos ist die automatische Akkorderkennung deshalb nicht – das Ergebnis ist ein Entwurf, den "
                  "du mit dem Ohr bestätigst."),
            ("img", "grid", "Akkordraster von HarmoniChords mit F7 und C7 in Positionsfarben, aktueller Schlag "
                    "gelb markiert", "Die erkannten Akkorde als Raster Takt für Takt, das beim Abspielen mitläuft."),
            ("app", "HarmoniChords erkennt Akkorde, Tonart und Tempo aus einer Audiodatei oder deiner eigenen "
                    "Aufnahme direkt auf dem Android-Telefon, offline – einen falschen Akkord korrigierst du "
                    "per Gedrückthalten.", "guitar"),
            ("h2", "Ergebnis prüfen und korrigieren"),
            ("ol", ["Spiel das Lied ab und lies im Raster mit. Merk dir Stellen, an denen ein Akkord falsch "
                    "klingt.",
                    "Leg diese Takte in eine Schleife und verlangsame sie.",
                    "Nimm den Bass-Trick: Stimmt der Grundton? Dann Dur oder Moll prüfen.",
                    "Vergleich mit der Tonart: Ein Akkord weit außerhalb ist verdächtig, wenn du ihn nicht "
                    "deutlich hörst.",
                    "Korrigier den Akkord und mach weiter. In wiederkehrenden Teilen gilt dieselbe Korrektur "
                    "meist in jedem Refrain."]),
            ("img", "guitar-card", "Gitarren-Griffbilder für F7 und C7 mit Fingernummern",
             "Griffbilder mit Fingersatz: So prüfst du einen Akkord sofort auf der Gitarre."),
            ("p", "Stimmt das Raster, kannst du es als Zahlen oder römische Stufen lesen und in jeder Tonart "
                  "spielen – mehr dazu unter [Stufenakkorde mit römischen Ziffern](guide:roman_numeral_chords)."),
            ("faq", [("Gibt es eine App, die Akkorde eines Liedes erkennt?",
                      "Ja. Apps zur Akkorderkennung werten eine Audiodatei oder Aufnahme aus und zeigen die "
                      "Akkorde mit Zeitpunkt. Das Ergebnis ist ein guter Entwurf; dichte oder Live-Aufnahmen "
                      "solltest du mit dem Ohr prüfen."),
                     ("Wie finde ich als Anfänger Akkorde nach Gehör heraus?",
                      "Grundton der Tonart suchen, dem Bass folgen, dann auf jedem Grundton Dur und Moll "
                      "ausprobieren. Beginne mit der I., IV., V. und VI. Stufe."),
                     ("Funktioniert Akkorderkennung auch mit MP3?",
                      "Ja, MP3 geht genauso wie WAV, FLAC, M4A oder OGG. Viel wichtiger als das Format ist, wie "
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
