# Anleitung: Nashville Number System (Akkordfolgen in Zahlen)
G = {
    "order": 6,
    "related": ["roman_numeral_chords", "find_chords_of_a_song", "find_key_of_a_song"],
    "en": {
        "slug": "nashville-number-system",
        "nav": "Nashville number system",
        "title": "Nashville Number System: Chart for All Keys and Minor Keys",
        "desc": "The Nashville number system: chord numbers for all 12 major keys, two ways to write minor keys, "
                "chart symbols and examples such as the 12-bar blues.",
        "h1": "Nashville number system",
        "lead": "The Nashville number system writes chords as numbers: the chord on the home note of the key is 1, "
                "the others are counted up the major scale. C – F – G in C and G – C – D in G are both 1 – 4 – 5, "
                "so one chart works in every key.",
        "body": [
            ("h2", "How the numbers work"),
            ("p", "Number the notes of the key's major scale from 1 to 7. In C major: C=1, D=2, E=3, F=4, G=5, "
                  "A=6, B=7. A chord gets the number of its **root** (the note it is built on). A plain number is "
                  "a major chord. Minor gets an **m** (some charts use a minus: 6-), diminished a small circle: 7°."),
            ("p", "Chords built on each note of a major scale, using only notes of that scale, always follow the "
                  "same pattern: **1 2m 3m 4 5 6m 7°**. This pattern applies to every major key."),
            ("p", "The system is usually credited to Neal Matthews Jr. of the Jordanaires, a Nashville session "
                  "singer, in the late 1950s. Studio musicians adopted it because the key could be changed "
                  "without rewriting the chart."),
            ("h2", "Table: chord numbers in all 12 major keys"),
            ("table", ["Key", "1", "2m", "3m", "4", "5", "6m", "7°"],
             [["C", "C", "Dm", "Em", "F", "G", "Am", "B°"],
              ["G", "G", "Am", "Bm", "C", "D", "Em", "F#°"],
              ["D", "D", "Em", "F#m", "G", "A", "Bm", "C#°"],
              ["A", "A", "Bm", "C#m", "D", "E", "F#m", "G#°"],
              ["E", "E", "F#m", "G#m", "A", "B", "C#m", "D#°"],
              ["B", "B", "C#m", "D#m", "E", "F#", "G#m", "A#°"],
              ["F#", "F#", "G#m", "A#m", "B", "C#", "D#m", "E#°"],
              ["Db", "Db", "Ebm", "Fm", "Gb", "Ab", "Bbm", "C°"],
              ["Ab", "Ab", "Bbm", "Cm", "Db", "Eb", "Fm", "G°"],
              ["Eb", "Eb", "Fm", "Gm", "Ab", "Bb", "Cm", "D°"],
              ["Bb", "Bb", "Cm", "Dm", "Eb", "F", "Gm", "A°"],
              ["F", "F", "Gm", "Am", "Bb", "C", "Dm", "E°"]]),
            ("p", "F# major sounds the same as Gb major (Gb – Abm – Bbm – Cb – Db – Ebm – F°); the spelling "
                  "depends on the context. The 7° chord is rare in pop and rock."),
            ("h3", "Chords outside the key"),
            ("p", "A flat or sharp before the number lowers or raises the root by a half step, measured from the "
                  "major scale. In C: Bb = **b7**, Eb = **b3**, Ab = **b6**, F# = **#4**. A major chord where the "
                  "scale gives minor is written without the m: E major in C is **3**, D major is **2**. D major "
                  "often leads to the 5."),
            ("h2", "Minor keys"),
            ("p", "Charts use one of two conventions:"),
            ("ul", ["**1m-based (minor tonic = 1):** the home chord of the minor key is 1m. The other chords are "
                    "counted from it, with flats where minor differs from major. A minor: Am = 1m, C = b3, "
                    "Dm = 4m, E = 5, F = b6, G = b7.",
                    "**6m-based (relative major):** the chart is written in the relative major key, the minor "
                    "tonic is 6m. A minor is read as C major: Am = 6m, C = 1, Dm = 2m, E = 3, F = 4, G = 5. Many "
                    "Nashville players use this because the numbers match the major key."]),
            ("table", ["Chord in A minor", "1m-based", "6m-based (C major)", "Roman numeral"],
             [["Am", "1m", "6m", "i"],
              ["B°", "2°", "7°", "ii°"],
              ["C", "b3", "1", "bIII"],
              ["Dm", "4m", "2m", "iv"],
              ["Em", "5m", "3m", "v"],
              ["E (or E7)", "5 (5^7^)", "3 (3^7^)", "V (V7)"],
              ["F", "b6", "4", "bVI"],
              ["G", "b7", "5", "bVII"]]),
            ("p", "**HarmoniChords uses the 1m-based convention.** The minor tonic is 1 and the minor quality is "
                  "shown: in C minor, Cm = 1m, Eb = b3, Fm = 4m, G = 5. The app does not switch to the relative "
                  "major, so 1 is always the chord the song resolves to."),
            ("h2", "Chart symbols: sevenths, slash chords, rhythm"),
            ("ul", ["**Sevenths and extensions** are added to the number, usually raised: 5^7^ (dominant seventh "
                    "on the 5, G7 in C), 2m^7^ (Dm7), 4maj^7^ (Fmaj7). Some charts write 5(7).",
                    "**Slash chords** write the bass note as a number too: 1/3 is C with E in the bass (C/E). In "
                    "C, D/F# is 2/#4.",
                    "**Bars:** each number fills one bar. Several numbers in one bar (a split bar) are underlined "
                    "or boxed together.",
                    "**Rhythm marks** (conventions vary): a diamond around a number means hit and let ring. A "
                    "caret (^) above it means a *push*: the chord comes an eighth note early."]),
            ("tip", "Slash chords as numbers show the bass line: 1 – 1/7 – 6m – 6m/5 is a descending bass, in C: "
                    "C – C/B – Am – Am/G."),
            ("h2", "Examples of chord progressions in numbers"),
            ("h3", "12-bar blues"),
            ("table", ["Bars", "Numbers", "In A", "In E"],
             [["1–4", "1 – 4 – 1 – 1", "A – D – A – A", "E – A – E – E"],
              ["5–8", "4 – 4 – 1 – 1", "D – D – A – A", "A – A – E – E"],
              ["9–12", "5 – 4 – 1 – 5", "E – D – A – E", "B – A – E – B"]]),
            ("p", "In blues all three chords are often sevenths: 1^7^, 4^7^, 5^7^. The 4 in bar 2 is the *quick "
                  "change*; many blues songs stay on the 1 there."),
            ("h3", "Other common progressions"),
            ("table", ["Numbers", "Roman", "In C", "In G", "In D"],
             [["1 – 5 – 6m – 4", "I – V – vi – IV", "C – G – Am – F", "G – D – Em – C", "D – A – Bm – G"],
              ["1 – 6m – 4 – 5", "I – vi – IV – V", "C – Am – F – G", "G – Em – C – D", "D – Bm – G – A"],
              ["2m – 5 – 1", "ii – V – I", "Dm – G – C", "Am – D – G", "Em – A – D"],
              ["1 – b7 – 4 – 1", "I – bVII – IV – I", "C – Bb – F – C", "G – F – C – G", "D – C – G – D"],
              ["1m – b7 – b6 – 5", "i – bVII – bVI – V", "Cm – Bb – Ab – G", "Gm – F – Eb – D", "Dm – C – Bb – A"]]),
            ("p", "In the last row the columns are minor keys (C minor, G minor, D minor). Roman numerals (I, IV, "
                  "V; upper case for major, lower case for minor) follow the same logic: "
                  "[Roman numeral chords](guide:roman_numeral_chords)."),
            ("h2", "Chord numbers on the harmonica and in a band"),
            ("ul", ["**Changing the key:** if the singer wants the song a whole step lower, everyone plays the "
                    "same numbers in the new key.",
                    "**Harmonica:** you pick a harmonica for the song key and play in a position. In 2nd position "
                    "(C harmonica in G), the 1 chord is the draw chord on holes 1–4 (G – B – D) and the 4 chord is "
                    "the blow chord (C – E – G). This holds on every harmonica, so the numbers tell you what to "
                    "play.",
                    "**Learning by ear:** a pattern such as 1 – 5 – 6m – 4 appears in many songs. Knowing the "
                    "numbers makes [finding the chords of a song](guide:find_chords_of_a_song) faster."]),
            ("img", "grid-numbers", "HarmoniChords chord grid shown as numbers 4⁷ and 1⁷",
             "The chord grid as Nashville numbers: 4⁷ and 1⁷ instead of F7 and C7."),
            ("app", "HarmoniChords detects the chords of a song and switches between numbers, Roman numerals and "
                    "chord names without analyzing the song again.", "home"),
            ("img", "numbers-card", "HarmoniChords harmonica chart labeled with scale degrees like 4⁷ and b3",
             "The harmonica chart in scale degrees: each note shows its function, not only its name."),
            ("faq", [("What does 1 4 5 mean in music?",
                      "The chords on the 1st, 4th and 5th note of the major scale of the key. In C: C, F and G; "
                      "in G: G, C and D."),
                     ("How do you write minor chords in the Nashville number system?",
                      "With an m or a minus after the number: 6m or 6-. In a major key the 2, 3 and 6 chords "
                      "are minor."),
                     ("How do minor keys work in Nashville numbers?",
                      "Either the minor tonic is 1m (A minor: Am = 1m, C = b3) or the chart is written in the "
                      "relative major with the tonic as 6m (Am = 6m, C = 1). Check which one a chart uses."),
                     ("Is the Nashville number system the same as Roman numerals?",
                      "Same idea, different notation: Nashville uses 1, 4, 5m; Roman numerals use I, IV, v. "
                      "Nashville charts also contain rhythm marks for the band."),
                     ("Which chord is 7 in the Nashville number system?",
                      "The diminished chord on the 7th scale degree, written 7° (B° in C). In rock and blues the "
                      "b7 is more common: a major chord a whole step below the 1 (Bb in C).")]),
        ],
    },
    "de": {
        "slug": "nashville-number-system-deutsch",
        "nav": "Nashville Number System",
        "title": "Nashville Number System auf Deutsch: Akkordfolgen in Zahlen",
        "desc": "Nashville Number System auf Deutsch: Stufenakkorde aller 12 Dur-Tonarten als Tabelle, "
                "Molltonarten, Zeichen und Beispiele wie der 12-Takt-Blues.",
        "h1": "Nashville Number System: Akkordfolgen in Zahlen",
        "lead": "Im Nashville Number System stehen Akkorde als Zahlen: Der Akkord auf dem Grundton der Tonart "
                "ist die 1, die übrigen zählst du die Dur-Tonleiter hinauf. C – F – G in C-Dur und G – C – D in "
                "G-Dur sind beide 1 – 4 – 5; ein Zahlenblatt gilt deshalb in jeder Tonart.",
        "body": [
            ("h2", "So funktionieren die Zahlen"),
            ("p", "Nummeriere die Töne der Dur-Tonleiter von 1 bis 7. In C-Dur: C=1, D=2, E=3, F=4, G=5, A=6, "
                  "B=7 (das deutsche H). Jeder Akkord bekommt die Zahl seines **Grundtons**. Eine Zahl allein "
                  "bedeutet Dur, Moll bekommt ein **m** (manche schreiben ein Minus: 6-), vermindert einen "
                  "kleinen Kreis: 7°."),
            ("p", "Baust du auf jedem Ton der Dur-Tonleiter einen Akkord nur aus Tönen dieser Tonleiter, ergibt "
                  "sich immer dasselbe Muster: **1 2m 3m 4 5 6m 7°**. Das sind die **Stufenakkorde**. Das Muster "
                  "gilt in jeder Dur-Tonart."),
            ("p", "Als Erfinder gilt Neal Matthews Jr. von den Jordanaires, Ende der 1950er Studiosänger in "
                  "Nashville. Die Studiomusiker übernahmen das System, weil sich die Tonart wechseln ließ, ohne "
                  "das Blatt neu zu schreiben."),
            ("h2", "Tabelle: Stufenakkorde aller 12 Dur-Tonarten"),
            ("p", "Die Tabelle nutzt internationale Notennamen wie die App: **B** entspricht dem deutschen H, "
                  "**Bb** dem deutschen B."),
            ("table", ["Tonart", "1", "2m", "3m", "4", "5", "6m", "7°"],
             [["C-Dur", "C", "Dm", "Em", "F", "G", "Am", "B°"],
              ["G-Dur", "G", "Am", "Bm", "C", "D", "Em", "F#°"],
              ["D-Dur", "D", "Em", "F#m", "G", "A", "Bm", "C#°"],
              ["A-Dur", "A", "Bm", "C#m", "D", "E", "F#m", "G#°"],
              ["E-Dur", "E", "F#m", "G#m", "A", "B", "C#m", "D#°"],
              ["B-Dur (H-Dur)", "B", "C#m", "D#m", "E", "F#", "G#m", "A#°"],
              ["F#-Dur", "F#", "G#m", "A#m", "B", "C#", "D#m", "E#°"],
              ["Db-Dur", "Db", "Ebm", "Fm", "Gb", "Ab", "Bbm", "C°"],
              ["Ab-Dur", "Ab", "Bbm", "Cm", "Db", "Eb", "Fm", "G°"],
              ["Eb-Dur", "Eb", "Fm", "Gm", "Ab", "Bb", "Cm", "D°"],
              ["Bb-Dur", "Bb", "Cm", "Dm", "Eb", "F", "Gm", "A°"],
              ["F-Dur", "F", "Gm", "Am", "Bb", "C", "Dm", "E°"]]),
            ("p", "F#-Dur klingt wie Gb-Dur (Gb – Abm – Bbm – Cb – Db – Ebm – F°); die Schreibweise hängt vom "
                  "Zusammenhang ab. Der 7°-Akkord ist in Pop und Rock selten."),
            ("h3", "Akkorde außerhalb der Tonart"),
            ("p", "Ein b oder # vor der Zahl erniedrigt oder erhöht den Grundton um einen Halbton, gemessen an der "
                  "Dur-Tonleiter. In C-Dur: Bb = **b7**, Eb = **b3**, Ab = **b6**, F# = **#4**. Ein Durakkord, wo "
                  "die Tonleiter Moll ergäbe, steht ohne m: E-Dur in C ist **3**, D-Dur ist **2**. D-Dur führt "
                  "oft zur 5."),
            ("h2", "Molltonarten: zwei Schreibweisen"),
            ("p", "Zahlenblätter nutzen eine von zwei Konventionen:"),
            ("ul", ["**Moll-Grundton = 1m:** Der Grundakkord der Molltonart ist 1m, die übrigen zählst du von "
                    "dort, mit b, wo Moll von Dur abweicht. A-Moll: Am = 1m, C = b3, Dm = 4m, E = 5, F = b6, G = b7.",
                    "**Paralleles Dur (6m):** Das Blatt steht in der parallelen Durtonart, der Moll-Grundton ist "
                    "6m. A-Moll wird wie C-Dur gelesen: Am = 6m, C = 1, Dm = 2m, E = 3, F = 4, G = 5. Viele "
                    "Nashville-Musiker nutzen das, weil die Zahlen dieselben bleiben wie in Dur."]),
            ("table", ["Akkord in A-Moll", "1m-Schreibweise", "6m-Schreibweise (C-Dur)", "Römisch"],
             [["Am", "1m", "6m", "i"],
              ["B° (H°)", "2°", "7°", "ii°"],
              ["C", "b3", "1", "bIII"],
              ["Dm", "4m", "2m", "iv"],
              ["Em", "5m", "3m", "v"],
              ["E (oder E7)", "5 (5^7^)", "3 (3^7^)", "V (V7)"],
              ["F", "b6", "4", "bVI"],
              ["G", "b7", "5", "bVII"]]),
            ("p", "**HarmoniChords nutzt die 1m-Schreibweise.** Der Moll-Grundton ist die 1, das Moll steht dabei: "
                  "In C-Moll gilt Cm = 1m, Eb = b3, Fm = 4m, G = 5. Die App rechnet nicht ins parallele Dur um; "
                  "die 1 ist immer der Akkord, auf dem das Lied zur Ruhe kommt."),
            ("h2", "Schreibweisen: Septimen, Slash-Akkorde, Rhythmus"),
            ("ul", ["**Septimen und Optionen** stehen an der Zahl, meist hochgestellt: 5^7^ (Dominantseptakkord "
                    "auf der 5, in C also G7), 2m^7^ (Dm7), 4maj^7^ (Fmaj7). Manche schreiben 5(7).",
                    "**Slash-Akkorde** zeigen auch den Basston als Zahl: 1/3 ist C mit E im Bass (C/E); D/F# in "
                    "C-Dur ist 2/#4.",
                    "**Takte:** Jede Zahl füllt einen Takt. Mehrere Zahlen in einem Takt werden unterstrichen "
                    "oder eingerahmt.",
                    "**Rhythmuszeichen** (die Bräuche sind verschieden): Eine Raute um die Zahl heißt anschlagen "
                    "und klingen lassen. Ein Dach darüber (^) ist eine *Vorziehung* (englisch „push“): Der Akkord "
                    "kommt eine Achtel früher."]),
            ("tip", "Slash-Akkorde in Zahlen zeigen die Basslinie: 1 – 1/7 – 6m – 6m/5 ist ein absteigender Bass, "
                    "in C-Dur C – C/B – Am – Am/G."),
            ("h2", "Beispiele: Akkordfolgen in Zahlen"),
            ("h3", "12-Takt-Blues"),
            ("table", ["Takte", "Zahlen", "In A-Dur", "In E-Dur"],
             [["1–4", "1 – 4 – 1 – 1", "A – D – A – A", "E – A – E – E"],
              ["5–8", "4 – 4 – 1 – 1", "D – D – A – A", "A – A – E – E"],
              ["9–12", "5 – 4 – 1 – 5", "E – D – A – E", "B – A – E – B"]]),
            ("p", "Im Blues sind oft alle drei Septakkorde: 1^7^, 4^7^, 5^7^. Die 4 im zweiten Takt heißt "
                  "*Quick Change*; viele Blues bleiben dort auf der 1."),
            ("h3", "Weitere häufige Folgen"),
            ("table", ["Zahlen", "Römisch", "In C-Dur", "In G-Dur", "In D-Dur"],
             [["1 – 5 – 6m – 4", "I – V – vi – IV", "C – G – Am – F", "G – D – Em – C", "D – A – Bm – G"],
              ["1 – 6m – 4 – 5", "I – vi – IV – V", "C – Am – F – G", "G – Em – C – D", "D – Bm – G – A"],
              ["2m – 5 – 1", "ii – V – I", "Dm – G – C", "Am – D – G", "Em – A – D"],
              ["1 – b7 – 4 – 1", "I – bVII – IV – I", "C – Bb – F – C", "G – F – C – G", "D – C – G – D"],
              ["1m – b7 – b6 – 5", "i – bVII – bVI – V", "Cm – Bb – Ab – G", "Gm – F – Eb – D", "Dm – C – Bb – A"]]),
            ("p", "In der letzten Zeile sind die Spalten Molltonarten (C-Moll, G-Moll, D-Moll). Römische Ziffern "
                  "(I, IV, V; groß für Dur, klein für Moll) folgen derselben Logik: "
                  "[Stufenakkorde mit römischen Ziffern](guide:roman_numeral_chords)."),
            ("h2", "Zahlen auf der Mundharmonika und in der Band"),
            ("ul", ["**Tonart wechseln:** Will die Sängerin einen Ganzton tiefer, spielen alle dieselben Zahlen "
                    "in der neuen Tonart.",
                    "**Mundharmonika:** Du wählst die Mundharmonika zur Tonart und spielst in einer Position. In "
                    "der 2. Position (C-Harp in G-Dur) ist der 1-Akkord der Ziehakkord auf Loch 1–4 (G – B – D), "
                    "der 4-Akkord der Blasakkord (C – E – G). Das gilt auf jeder Mundharmonika; die Zahlen sagen "
                    "dir, was du spielst.",
                    "**Nach Gehör lernen:** Ein Muster wie 1 – 5 – 6m – 4 kommt in vielen Liedern vor. Mit den "
                    "Zahlen geht das [Akkorde herausfinden](guide:find_chords_of_a_song) schneller.",
                    "**Verständigung:** „Jetzt auf die 4“ gilt bei der Session in jeder Tonart."]),
            ("img", "grid-numbers", "Akkordraster von HarmoniChords in Zahlen: 4⁷ und 1⁷",
             "Das Akkordraster in Nashville-Zahlen: 4⁷ und 1⁷ statt F7 und C7."),
            ("app", "HarmoniChords erkennt die Akkorde eines Liedes und wechselt zwischen Zahlen, römischen Stufen "
                    "und Akkordnamen, ohne das Lied neu zu analysieren.", "home"),
            ("img", "numbers-card", "Mundharmonika-Karte von HarmoniChords mit Stufen wie 4⁷ und b3",
             "Die Mundharmonika-Karte in Stufen: Jeder Ton zeigt seine Funktion, nicht nur seinen Namen."),
            ("faq", [("Was bedeutet 1 – 4 – 5 in der Musik?",
                      "Die Akkorde auf dem 1., 4. und 5. Ton der Dur-Tonleiter: in C-Dur C, F und G, in G-Dur G, "
                      "C und D."),
                     ("Wie schreibt man Mollakkorde im Nashville Number System?",
                      "Mit m oder Minus hinter der Zahl: 6m oder 6-. In Dur sind die Stufen 2, 3 und 6 Moll."),
                     ("Wie funktionieren Molltonarten in Zahlen?",
                      "Entweder ist der Moll-Grundton 1m (A-Moll: Am = 1m, C = b3) oder das Blatt steht im "
                      "parallelen Dur mit dem Grundton als 6m (Am = 6m, C = 1). Achte darauf, welche Schreibweise "
                      "ein Blatt nutzt."),
                     ("Ist das dasselbe wie Stufentheorie mit römischen Ziffern?",
                      "Dieselbe Idee, andere Schrift: Nashville schreibt 1, 4, 5m, römisch heißt es I, IV, v. "
                      "Nashville-Blätter enthalten zusätzlich Rhythmuszeichen für die Band."),
                     ("Was ist die 7 im Nashville Number System?",
                      "Der verminderte Akkord auf der 7. Stufe, geschrieben 7° (B° bzw. H° in C-Dur). In Rock und "
                      "Blues ist die b7 häufiger: ein Durakkord einen Ganzton unter der 1 (Bb in C-Dur).")]),
        ],
    },
}
