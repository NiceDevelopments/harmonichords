# Anleitung: Nashville Number System (Akkordfolgen in Zahlen)
G = {
    "order": 6,
    "related": ["roman_numeral_chords", "find_chords_of_a_song", "find_key_of_a_song"],
    "en": {
        "slug": "nashville-number-system",
        "nav": "Nashville number system",
        "title": "Nashville Number System: Chart for All Keys + Minor Keys",
        "desc": "The Nashville number system explained: chord progression numbers for all 12 keys, how minor keys "
                "work, chart symbols and examples like the 12-bar blues.",
        "h1": "The Nashville number system explained",
        "lead": "The Nashville number system writes chords as numbers instead of letters: the chord on the key's "
                "home note is 1, the others are counted up the major scale. In C, C – F – G is 1 – 4 – 5; in G, "
                "the same progression G – C – D is also 1 – 4 – 5. That's why one number chart works in every key.",
        "body": [
            ("h2", "How the numbers work"),
            ("p", "Take the major scale of the key and number its notes 1 to 7. In C major that's C=1, D=2, E=3, "
                  "F=4, G=5, A=6, B=7. Each chord is named by the number of its **root** (the note the chord is "
                  "built on). A plain number means a major chord; minor gets an **m** (some charts use a minus: "
                  "6-), diminished gets a small circle: 7°."),
            ("p", "If you build a chord on every note of the major scale using only notes of that scale, you "
                  "always get the same pattern: **1 2m 3m 4 5 6m 7°**. Learn this once, and you know the chords "
                  "of every major key."),
            ("p", "The system is usually credited to Neal Matthews Jr. of the Jordanaires, who developed it as a "
                  "Nashville session singer in the late 1950s; studio musicians there adopted it because a "
                  "singer could change the key in the studio without anyone rewriting the chart."),
            ("h2", "Nashville number system chart: all 12 major keys"),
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
            ("p", "F# major is the same as Gb major (Gb – Abm – Bbm – Cb – Db – Ebm – F°); which spelling you "
                  "use depends on the music around it. The 7° chord is rare in pop and rock; the other six do "
                  "almost all the work."),
            ("h3", "Chords outside the key"),
            ("p", "A flat or sharp in front of the number lowers or raises the root by a half step, measured "
                  "from the major scale. In C: Bb = **b7**, Eb = **b3**, Ab = **b6**, F# = **#4**. A major chord "
                  "where the scale would give minor is just the plain number: E major in C is **3**, D major is "
                  "**2** – very common as a lead-in to the 5."),
            ("h2", "Nashville numbers in minor keys"),
            ("p", "This is where charts differ. There are two conventions, and you should know which one a chart "
                  "uses:"),
            ("ul", ["**1m-based (minor tonic = 1):** the home chord of the minor key is 1m, and the other chords "
                    "are counted from it, with flats where the minor scale differs from major. A minor: Am = 1m, "
                    "C = b3, Dm = 4m, E = 5, F = b6, G = b7.",
                    "**6m-based (relative major):** the chart is written in the relative major key, and the minor "
                    "tonic is 6m. A minor is read as C major: Am = 6m, C = 1, Dm = 2m, E = 3, F = 4, G = 5. Many "
                    "Nashville players prefer this because the numbers stay the same as in the major key."]),
            ("table", ["Chord in A minor", "1m-based", "6m-based (C major)", "Roman numeral"],
             [["Am", "1m", "6m", "i"],
              ["B°", "2°", "7°", "ii°"],
              ["C", "b3", "1", "bIII"],
              ["Dm", "4m", "2m", "iv"],
              ["Em", "5m", "3m", "v"],
              ["E (or E7)", "5 (5^7^)", "3 (3^7^)", "V (V7)"],
              ["F", "b6", "4", "bVI"],
              ["G", "b7", "5", "bVII"]]),
            ("p", "**HarmoniChords uses the 1m-based convention:** the minor tonic is always 1, and the minor "
                  "quality is shown explicitly. In C minor, Cm = 1m, Eb = b3, Fm = 4m and G = 5. The app never "
                  "silently switches to the relative major, so the 1 is always the chord the song resolves to."),
            ("h2", "Chart symbols: sevenths, slash chords, rhythm"),
            ("ul", ["**Sevenths and extensions** are added to the number, usually raised: 5^7^ (a dominant "
                    "seventh on the 5, e.g. G7 in C), 2m^7^ (Dm7), 4maj^7^ (Fmaj7). Some charts write 5(7).",
                    "**Slash chords** show the bass note as a number too: 1/3 is C with E in the bass (C/E); in C, "
                    "D/F# is 2/#4.",
                    "**Bars:** each number normally fills one bar. Several numbers in one bar (a split bar) are "
                    "underlined or boxed together.",
                    "**Rhythm marks** (only briefly, as conventions vary): a diamond around a number means hit "
                    "and let ring; a caret or arrow above it (^) means a *push* – the chord comes an eighth note "
                    "early."]),
            ("tip", "Writing slash chords as numbers shows the bass line at a glance: 1 – 1/7 – 6m – 6m/5 is "
                    "the classic descending bass, in C: C – C/B – Am – Am/G."),
            ("h2", "Examples: chord progression numbers"),
            ("h3", "12-bar blues"),
            ("table", ["Bars", "Numbers", "In A", "In E"],
             [["1–4", "1 – 4 – 1 – 1", "A – D – A – A", "E – A – E – E"],
              ["5–8", "4 – 4 – 1 – 1", "D – D – A – A", "A – A – E – E"],
              ["9–12", "5 – 4 – 1 – 5", "E – D – A – E", "B – A – E – B"]]),
            ("p", "In blues, all three chords are often played as sevenths: 1^7^, 4^7^, 5^7^. The 4 in bar 2 is "
                  "called the *quick change*; many blues tunes stay on the 1 there."),
            ("h3", "More common progressions"),
            ("table", ["Numbers", "Roman", "In C", "In G", "In D"],
             [["1 – 5 – 6m – 4", "I – V – vi – IV", "C – G – Am – F", "G – D – Em – C", "D – A – Bm – G"],
              ["1 – 6m – 4 – 5", "I – vi – IV – V", "C – Am – F – G", "G – Em – C – D", "D – Bm – G – A"],
              ["2m – 5 – 1", "ii – V – I", "Dm – G – C", "Am – D – G", "Em – A – D"],
              ["1 – b7 – 4 – 1", "I – bVII – IV – I", "C – Bb – F – C", "G – F – C – G", "D – C – G – D"],
              ["1m – b7 – b6 – 5", "i – bVII – bVI – V", "Cm – Bb – Ab – G", "Gm – F – Eb – D", "Dm – C – Bb – A"]]),
            ("p", "In the last row the columns are the minor keys (C minor, G minor, D minor). If you prefer Roman numerals (I, IV, V, upper case for major, lower case for minor), the logic "
                  "is identical – see [Roman numeral chords](guide:roman_numeral_chords)."),
            ("h2", "Why harmonica players and bands think in numbers"),
            ("ul", ["**Any key, same chart:** the singer wants it a whole step lower? Everyone just plays the same "
                    "numbers in the new key.",
                    "**Harmonica:** harmonica players pick a harmonica for the song's key and think in positions. "
                    "In 2nd position (a C harmonica in G), the 1 chord is the draw chord on holes 1–4 (G – B – "
                    "D) and the 4 chord is the blow chord (C – E – G). Those relationships hold on every "
                    "harmonica, so numbers translate directly to what you play.",
                    "**Learning by ear:** once you know a song is 1 – 5 – 6m – 4, you recognize the same pattern in "
                    "hundreds of others – the method in [finding the chords of a song](guide:find_chords_of_a_song) "
                    "gets much faster."]),
            ("img", "grid-numbers", "HarmoniChords chord grid shown as numbers 4⁷ and 1⁷",
             "The same chord grid as Nashville numbers: 4⁷ and 1⁷ instead of F7 and C7."),
            ("app", "HarmoniChords detects the chords of a song and shows them with one tap as numbers, Roman "
                    "numerals or chord names – no new analysis needed.", "home"),
            ("img", "numbers-card", "HarmoniChords harmonica chart labeled with scale degrees like 4⁷ and b3",
             "The harmonica chart in degrees: you see the function of every note, not only its name."),
            ("faq", [("What does 1 4 5 mean in music?",
                      "The chords on the 1st, 4th and 5th note of the major scale of the key – in C: C, F and G; "
                      "in G: G, C and D."),
                     ("How do you write minor chords in the Nashville number system?",
                      "With an m or a minus after the number: 6m or 6-. In the major key the 2, 3 and 6 chords "
                      "are minor."),
                     ("How do minor keys work in Nashville numbers?",
                      "Either the minor tonic is 1m (A minor: Am = 1m, C = b3) or the chart is written in the "
                      "relative major with the tonic as 6m (Am = 6m, C = 1). Check which one a chart uses."),
                     ("Is the Nashville number system the same as Roman numerals?",
                      "Same idea, different writing: Nashville uses 1, 4, 5m; Roman numerals use I, IV, v. "
                      "Nashville charts also carry rhythm marks for the band."),
                     ("Which chord is 7 in the Nashville number system?",
                      "The diminished chord on the 7th scale degree, written 7° (B° in C). In rock and blues you "
                      "far more often meet the b7, a major chord a whole step below the 1 (Bb in C).")]),
        ],
    },
    "de": {
        "slug": "nashville-number-system-deutsch",
        "nav": "Nashville Number System",
        "title": "Nashville Number System auf Deutsch: Akkordfolgen in Zahlen",
        "desc": "Nashville Number System auf Deutsch: Stufenakkorde aller 12 Dur-Tonarten als Tabelle, "
                "Molltonarten, Schreibweisen und Beispiele wie der 12-Takt-Blues.",
        "h1": "Nashville Number System: Akkordfolgen in Zahlen",
        "lead": "Im Nashville Number System schreibst du Akkorde als Zahlen statt Buchstaben: Der Akkord auf dem "
                "Grundton der Tonart ist die 1, die übrigen zählst du die Dur-Tonleiter hinauf. In C-Dur ist C – "
                "F – G also 1 – 4 – 5, in G-Dur ist G – C – D ebenfalls 1 – 4 – 5. Deshalb gilt ein Zahlenblatt in "
                "jeder Tonart.",
        "body": [
            ("h2", "So funktionieren die Stufen"),
            ("p", "Nimm die Dur-Tonleiter der Tonart und nummeriere ihre Töne von 1 bis 7. In C-Dur: C=1, D=2, "
                  "E=3, F=4, G=5, A=6, B=7 (das deutsche H). Jeder Akkord bekommt die Zahl seines **Grundtons**. "
                  "Eine Zahl allein bedeutet Dur, Moll bekommt ein **m** (manche schreiben ein Minus: 6-), "
                  "vermindert einen kleinen Kreis: 7°."),
            ("p", "Baust du auf jedem Ton der Dur-Tonleiter einen Akkord nur aus Tönen dieser Tonleiter, kommt "
                  "immer dasselbe Muster heraus: **1 2m 3m 4 5 6m 7°**. Das sind die **Stufenakkorde**. Einmal "
                  "gelernt, kennst du die Akkorde jeder Dur-Tonart."),
            ("p", "Erfunden hat das System nach gängiger Darstellung Neal Matthews Jr. von den Jordanaires, "
                  "Ende der 1950er als Studiosänger in Nashville. Die Studiomusiker übernahmen es, weil man so die "
                  "Tonart im Studio wechseln konnte, ohne das Blatt neu zu schreiben."),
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
            ("p", "F#-Dur klingt wie Gb-Dur (Gb – Abm – Bbm – Cb – Db – Ebm – F°); welche Schreibweise passt, "
                  "hängt vom Zusammenhang ab. Der 7°-Akkord ist in Pop und Rock selten, die übrigen sechs tragen "
                  "fast alles."),
            ("h3", "Akkorde außerhalb der Tonart"),
            ("p", "Ein b oder # vor der Zahl erniedrigt oder erhöht den Grundton um einen Halbton, gemessen an der "
                  "Dur-Tonleiter. In C-Dur: Bb = **b7**, Eb = **b3**, Ab = **b6**, F# = **#4**. Ein Durakkord, wo "
                  "die Tonleiter Moll ergäbe, ist einfach die Zahl ohne m: E-Dur in C ist **3**, D-Dur ist **2** – "
                  "sehr häufig als Überleitung zur 5."),
            ("h2", "Molltonarten: zwei Schreibweisen"),
            ("p", "Hier unterscheiden sich Zahlenblätter. Es gibt zwei Konventionen – schau nach, welche ein "
                  "Blatt verwendet:"),
            ("ul", ["**Moll-Grundton = 1m:** Der Grundakkord der Molltonart ist 1m, die übrigen zählst du von "
                    "dort, mit b, wo Moll von Dur abweicht. A-Moll: Am = 1m, C = b3, Dm = 4m, E = 5, F = b6, G = b7.",
                    "**Paralleles Dur (6m):** Das Blatt steht in der parallelen Durtonart, der Moll-Grundton ist "
                    "6m. A-Moll wird wie C-Dur gelesen: Am = 6m, C = 1, Dm = 2m, E = 3, F = 4, G = 5. Viele "
                    "Nashville-Musiker mögen das, weil die Zahlen dieselben bleiben wie in Dur."]),
            ("table", ["Akkord in A-Moll", "1m-Schreibweise", "6m-Schreibweise (C-Dur)", "Römisch"],
             [["Am", "1m", "6m", "i"],
              ["B° (H°)", "2°", "7°", "ii°"],
              ["C", "b3", "1", "bIII"],
              ["Dm", "4m", "2m", "iv"],
              ["Em", "5m", "3m", "v"],
              ["E (oder E7)", "5 (5^7^)", "3 (3^7^)", "V (V7)"],
              ["F", "b6", "4", "bVI"],
              ["G", "b7", "5", "bVII"]]),
            ("p", "**HarmoniChords nutzt die 1m-Schreibweise:** Der Moll-Grundton ist immer die 1, das Moll steht "
                  "ausdrücklich dabei. In C-Moll gilt Cm = 1m, Eb = b3, Fm = 4m und G = 5. Die App rechnet nie "
                  "stillschweigend ins parallele Dur um – die 1 ist immer der Akkord, auf dem das Lied zur Ruhe "
                  "kommt."),
            ("h2", "Schreibweisen: Septimen, Slash-Akkorde, Rhythmus"),
            ("ul", ["**Septimen und Optionen** hängst du an die Zahl, meist hochgestellt: 5^7^ (Dominantseptakkord "
                    "auf der 5, in C also G7), 2m^7^ (Dm7), 4maj^7^ (Fmaj7). Manche schreiben 5(7).",
                    "**Slash-Akkorde** zeigen auch den Basston als Zahl: 1/3 ist C mit E im Bass (C/E); D/F# in "
                    "C-Dur ist 2/#4.",
                    "**Takte:** Jede Zahl füllt normalerweise einen Takt. Mehrere Zahlen in einem Takt werden "
                    "unterstrichen oder eingerahmt.",
                    "**Rhythmuszeichen** (nur kurz, die Bräuche sind verschieden): Eine Raute um die Zahl heißt "
                    "anschlagen und klingen lassen; ein Dach darüber (^) ist eine *Vorziehung* (englisch „push“) "
                    "– der Akkord kommt eine Achtel früher."]),
            ("tip", "Slash-Akkorde in Zahlen zeigen die Basslinie auf einen Blick: 1 – 1/7 – 6m – 6m/5 ist der "
                    "klassische absteigende Bass, in C-Dur C – C/B – Am – Am/G."),
            ("h2", "Beispiele: Akkordfolgen in Zahlen"),
            ("h3", "12-Takt-Blues"),
            ("table", ["Takte", "Zahlen", "In A-Dur", "In E-Dur"],
             [["1–4", "1 – 4 – 1 – 1", "A – D – A – A", "E – A – E – E"],
              ["5–8", "4 – 4 – 1 – 1", "D – D – A – A", "A – A – E – E"],
              ["9–12", "5 – 4 – 1 – 5", "E – D – A – E", "B – A – E – B"]]),
            ("p", "Im Blues spielt man oft alle drei als Septakkorde: 1^7^, 4^7^, 5^7^. Die 4 im zweiten Takt "
                  "heißt *Quick Change*; viele Blues bleiben dort auf der 1."),
            ("h3", "Weitere typische Folgen"),
            ("table", ["Zahlen", "Römisch", "In C-Dur", "In G-Dur", "In D-Dur"],
             [["1 – 5 – 6m – 4", "I – V – vi – IV", "C – G – Am – F", "G – D – Em – C", "D – A – Bm – G"],
              ["1 – 6m – 4 – 5", "I – vi – IV – V", "C – Am – F – G", "G – Em – C – D", "D – Bm – G – A"],
              ["2m – 5 – 1", "ii – V – I", "Dm – G – C", "Am – D – G", "Em – A – D"],
              ["1 – b7 – 4 – 1", "I – bVII – IV – I", "C – Bb – F – C", "G – F – C – G", "D – C – G – D"],
              ["1m – b7 – b6 – 5", "i – bVII – bVI – V", "Cm – Bb – Ab – G", "Gm – F – Eb – D", "Dm – C – Bb – A"]]),
            ("p", "Bei der letzten Zeile ist die Spalte die Molltonart (C-Moll, G-Moll, D-Moll). Liest du lieber "
                  "römische Ziffern (I, IV, V; groß für Dur, klein für Moll), ist die Logik dieselbe – siehe "
                  "[Stufenakkorde mit römischen Ziffern](guide:roman_numeral_chords)."),
            ("h2", "Warum Mundharmonika-Spieler und Bands in Zahlen denken"),
            ("ul", ["**Jede Tonart, dasselbe Blatt:** Die Sängerin will einen Ganzton tiefer? Alle spielen "
                    "dieselben Zahlen in der neuen Tonart.",
                    "**Mundharmonika:** Du wählst die Mundharmonika passend zur Tonart und denkst in Positionen. In "
                    "der 2. Position (C-Harp in G-Dur) ist der 1-Akkord der Ziehakkord auf Loch 1–4 (G – B – D), "
                    "der 4-Akkord der Blasakkord (C – E – G). Das gilt auf jeder Mundharmonika – die Zahlen sagen "
                    "dir direkt, was du spielst.",
                    "**Nach Gehör lernen:** Weißt du, dass ein Lied 1 – 5 – 6m – 4 ist, erkennst du das Muster in "
                    "hunderten anderen wieder. So geht auch das [Akkorde herausfinden](guide:find_chords_of_a_song) "
                    "viel schneller.",
                    "**Verständigung:** „Jetzt auf die 4“ versteht bei der Session jeder, egal in welcher Tonart."]),
            ("img", "grid-numbers", "Akkordraster von HarmoniChords in Zahlen: 4⁷ und 1⁷",
             "Dasselbe Akkordraster in Nashville-Zahlen: 4⁷ und 1⁷ statt F7 und C7."),
            ("app", "HarmoniChords erkennt die Akkorde eines Liedes und zeigt sie mit einem Tipp als Zahlen, "
                    "römische Stufen oder Akkordnamen – ohne neue Analyse.", "home"),
            ("img", "numbers-card", "Mundharmonika-Karte von HarmoniChords mit Stufen wie 4⁷ und b3",
             "Die Mundharmonika-Karte in Stufen: Du siehst die Funktion jedes Tons, nicht nur seinen Namen."),
            ("faq", [("Was bedeutet 1 – 4 – 5 in der Musik?",
                      "Die Akkorde auf dem 1., 4. und 5. Ton der Dur-Tonleiter – in C-Dur C, F und G, in G-Dur G, "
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
                      "Blues triffst du viel öfter die b7, einen Durakkord einen Ganzton unter der 1 (Bb in "
                      "C-Dur).")]),
        ],
    },
}
