# Anleitung: Tonart eines Liedes bestimmen (nach Gehoer, aus den Akkorden, per App)
# Zielsuchen: how to find the key of a song (by ear, from chords), what key is this song in, song key finder;
# de: tonart eines liedes bestimmen, tonart erkennen, tonart herausfinden.
# Tabelle der leitereigenen Akkorde je Dur-Tonart geprueft (Schreibweise je Tonart: F# hat E#, Gb hat Cb).

_KEYS_EN = [
    ["C", "C", "Dm", "Em", "F", "G", "Am", "B°"],
    ["Db", "Db", "Ebm", "Fm", "Gb", "Ab", "Bbm", "C°"],
    ["D", "D", "Em", "F#m", "G", "A", "Bm", "C#°"],
    ["Eb", "Eb", "Fm", "Gm", "Ab", "Bb", "Cm", "D°"],
    ["E", "E", "F#m", "G#m", "A", "B", "C#m", "D#°"],
    ["F", "F", "Gm", "Am", "Bb", "C", "Dm", "E°"],
    ["F#", "F#", "G#m", "A#m", "B", "C#", "D#m", "E#°"],
    ["Gb", "Gb", "Abm", "Bbm", "Cb", "Db", "Ebm", "F°"],
    ["G", "G", "Am", "Bm", "C", "D", "Em", "F#°"],
    ["Ab", "Ab", "Bbm", "Cm", "Db", "Eb", "Fm", "G°"],
    ["A", "A", "Bm", "C#m", "D", "E", "F#m", "G#°"],
    ["Bb", "Bb", "Cm", "Dm", "Eb", "F", "Gm", "A°"],
    ["B", "B", "C#m", "D#m", "E", "F#", "G#m", "A#°"],
]

G = {
    "order": 4,
    "related": ["find_chords_of_a_song", "harmonica_guitar_key_chart", "play_harmonica_along"],
    "en": {
        "slug": "how-to-find-the-key-of-a-song",
        "nav": "Find the key of a song",
        "title": "How to Find the Key of a Song: By Ear, From Chords, With an App",
        "desc": "How to find the key of a song: hear the home note, read the key from the chords with a chart of all "
                "12 major keys, or let a song key finder do it.",
        "h1": "How to find the key of a song",
        "lead": "The key of a song is the note and chord it feels at rest on – usually the last chord and often the "
                "first. To find it, hum the note the song comes home to, or compare the song's chords with the seven "
                "chords of each major key: the key whose chords contain them all, with a strong V → I, is your key.",
        "body": [
            ("p", "Knowing the key tells you which harmonica to grab, where to put a capo, which notes are safe for a "
                  "solo and how to transpose. There are three ways to find it. Use the one that fits what you have: "
                  "just the recording, a chord sheet, or your phone."),

            ("h2", "Way 1: Find the key by ear"),
            ("ol", [
                "**Listen to the end of the song.** Most songs end on the tonic – the home chord. The last chord is "
                "your best first guess.",
                "**Hum the home note.** Pause the song at a random spot and hum the note that would make it feel "
                "finished. That note is the tonic.",
                "**Find the note on an instrument.** Play single notes on a guitar, piano or harmonica until one "
                "matches the note you hum. Check it at several places in the song: it should fit everywhere as a "
                "resting point.",
                "**Major or minor?** Play the major and the minor chord on that note along with the song. The one "
                "that sounds right tells you the mode: A major or A minor.",
            ]),
            ("tip", "The bass often gives the key away. At the end of a phrase it usually lands on the tonic."),

            ("h2", "Way 2: Find the key from the chords"),
            ("p", "If you know the chords, compare them with the chords that belong to each key. Every major key has "
                  "seven *diatonic* chords – chords built only from the notes of its scale. Their pattern is always "
                  "the same: I, ii, iii, IV, V, vi and vii° (major, minor, minor, major, major, minor, diminished)."),
            ("table", ["Key", "I", "ii", "iii", "IV", "V", "vi", "vii°"], _KEYS_EN),
            ("p", "F# major and Gb major sound the same; use whichever spelling the song or your bandmates use. "
                  "To read the table:"),
            ("ol", [
                "Write down all chords of the song (or of one section).",
                "Find the row that contains all of them, or almost all of them.",
                "If two rows fit, look at which chord the song resolves to and which one feels like home.",
            ]),
            ("p", "Example: a song uses G, C, D and Em. These chords appear in the row for G (I, IV, V, vi) and – "
                  "except for D – also in C. The D major chord rules out C, so the key is **G major**."),

            ("h3", "The V7 → I clue"),
            ("p", "A dominant seventh chord (like D^7^) wants to resolve to the chord a fifth below (G). If you hear "
                  "D^7^ → G at the end of a phrase, G is very likely the key. In minor keys the V is often a major "
                  "chord too: E or E^7^ going to Am points to **A minor**."),

            ("h3", "Relative major and minor"),
            ("p", "Every major key shares its chords with a minor key: the vi chord of the row. C major and A minor "
                  "use the same chords, G major and E minor too. Which one it is depends on the home chord. If the song "
                  "starts and ends on Am and keeps returning to it, it's in A minor, even though all chords also fit C."),

            ("h3", "Modes and key changes"),
            ("p", "Some songs fit no row exactly. Three common cases:"),
            ("ul", [
                "**Dorian** – a minor key with a major IV chord, for example Am and D. That's *A Dorian*, often "
                "written \"A minor (Dorian)\".",
                "**Mixolydian** – a major key with a major chord a whole step below the tonic, for example D, C and G "
                "with D as home. That's *D Mixolydian*, common in rock.",
                "**Modulation** – the song changes key, often a half or whole step up for the last chorus. Find the "
                "key of each section separately.",
            ]),
            ("app", "HarmoniChords detects the key from your audio file or recording – modes included, for example "
                    "\"A minor (Dorian)\" – and marks key changes right in the chord grid.", "home"),

            ("h2", "Way 3: Use a song key finder"),
            ("p", "Key finder apps analyze the recording and suggest a key. They're fast, but not perfect: songs with "
                  "a lot of modal harmony, a long intro on another chord or a key change can confuse them. Treat the "
                  "result as a strong suggestion and check it by ear or with the table above. HarmoniChords runs the "
                  "analysis offline on your Android phone and shows the chords too, so you can check the key against "
                  "them. To find the chords themselves, see "
                  "[how to find the chords of a song](guide:find_chords_of_a_song)."),

            ("h2", "Key of the song → which harmonica"),
            ("p", "Once you know the key, picking the harmonica is easy:"),
            ("ul", [
                "**2nd position** (blues, rock, pop): harmonica a fourth above the song's key – song in G → C "
                "harmonica, song in A → D harmonica, song in E → A harmonica.",
                "**1st position** (folk, melodies): harmonica in the song's key – song in C → C harmonica.",
                "**3rd position** (minor, Dorian): harmonica a whole step below – song in D minor → C harmonica.",
            ]),
            ("p", "All keys at a glance, with capo positions for guitar: "
                  "[harmonica and guitar key chart](guide:harmonica_guitar_key_chart)."),

            ("faq", [
                ("Is the key always the first chord?",
                 "Often, but not always. Some songs start on IV or V. The last chord and the chord the song keeps "
                 "returning to are more reliable."),
                ("What's the difference between C major and A minor?",
                 "They use the same notes and chords. The difference is the home chord: C in C major, Am in A minor."),
                ("Can a song be in two keys?",
                 "Yes. Many songs modulate, for example one step up in the last chorus. Each section then has its own key."),
                ("How accurate are song key finder apps?",
                 "They usually get the key right on clear recordings, but can mix up relative major and minor or "
                 "modes. Check the result against the chords."),
            ]),
        ],
    },
    "de": {
        "slug": "tonart-eines-liedes-bestimmen",
        "nav": "Tonart bestimmen",
        "title": "Tonart eines Liedes bestimmen: nach Gehör, Akkorden, App",
        "desc": "Tonart eines Liedes bestimmen: Grundton heraushören, Tonart aus den Akkorden ablesen (Tabelle aller "
                "12 Dur-Tonarten) oder per App erkennen lassen.",
        "h1": "Tonart eines Liedes bestimmen",
        "lead": "Die Tonart eines Liedes ist der Ton und Akkord, auf dem es zur Ruhe kommt – meist der Schlussakkord, "
                "oft auch der erste. Du findest sie, indem du den Ton summst, zu dem das Lied heimkehrt, oder die "
                "Akkorde mit den sieben Akkorden jeder Dur-Tonart vergleichst: Die Tonart, die alle enthält und einen "
                "deutlichen Schritt V → I hat, ist es.",
        "body": [
            ("p", "Wer die Tonart kennt, weiß, welche Mundharmonika er nimmt, wo der Kapodaster hinkommt, welche Töne im "
                  "Solo sicher sind und wie man transponiert. Es gibt drei Wege, die Tonart herauszufinden – je nachdem, "
                  "ob du nur die Aufnahme hast, ein Akkordblatt oder dein Handy."),

            ("h2", "Weg 1: Tonart nach Gehör erkennen"),
            ("ol", [
                "**Hör dir den Schluss an.** Die meisten Lieder enden auf der Tonika, dem Heimatakkord. Der letzte "
                "Akkord ist dein erster Verdacht.",
                "**Summ den Heimatton.** Halte das Lied an einer beliebigen Stelle an und summ den Ton, mit dem es "
                "fertig klingen würde. Das ist der Grundton der Tonart.",
                "**Such den Ton auf einem Instrument.** Spiel auf Gitarre, Klavier oder Mundharmonika Einzeltöne, bis "
                "einer zu deinem gesummten Ton passt. Prüf ihn an mehreren Stellen: Als Ruhepunkt sollte er überall passen.",
                "**Dur oder Moll?** Spiel den Dur- und den Moll-Akkord auf diesem Ton zum Lied. Der passende verrät das "
                "Tongeschlecht: A-Dur oder A-Moll.",
            ]),
            ("tip", "Oft verrät der Bass die Tonart: Am Ende einer Phrase landet er meist auf dem Grundton."),

            ("h2", "Weg 2: Tonart aus den Akkorden bestimmen"),
            ("p", "Kennst du die Akkorde, vergleich sie mit den Akkorden, die zu jeder Tonart gehören. Jede Dur-Tonart "
                  "hat sieben *leitereigene* Akkorde – Akkorde nur aus Tönen ihrer Tonleiter. Das Muster ist immer "
                  "gleich: I, ii, iii, IV, V, vi und vii° (Dur, Moll, Moll, Dur, Dur, Moll, vermindert)."),
            ("table", ["Tonart", "I", "ii", "iii", "IV", "V", "vi", "vii°"], _KEYS_EN),
            ("p", "Die Tabelle nutzt internationale Namen wie in der App: B ist das deutsche H, Bb das deutsche B. "
                  "Fis-Dur (F#) und Ges-Dur (Gb) klingen gleich; nimm die Schreibweise, die im Lied oder in deiner Band "
                  "üblich ist. So liest du die Tabelle:"),
            ("ol", [
                "Schreib alle Akkorde des Lieds (oder eines Teils) auf.",
                "Such die Zeile, die alle oder fast alle enthält.",
                "Passen zwei Zeilen, achte darauf, zu welchem Akkord das Lied auflöst und welcher wie zu Hause klingt.",
            ]),
            ("p", "Beispiel: Ein Lied hat G, C, D und Em. Die stehen alle in der Zeile G (I, IV, V, vi) – und bis auf D "
                  "auch in C. Der D-Dur-Akkord schließt C aus, also ist die Tonart **G-Dur**."),

            ("h3", "Das Indiz V7 → I"),
            ("p", "Ein Dominantseptakkord (etwa D^7^) will in den Akkord eine Quinte tiefer (G). Hörst du am Phrasenende "
                  "D^7^ → G, ist G sehr wahrscheinlich die Tonart. In Moll ist die V oft ebenfalls Dur: E oder E^7^ nach "
                  "Am deutet auf **A-Moll**."),

            ("h3", "Paralleltonarten: Dur und Moll"),
            ("p", "Jede Dur-Tonart teilt ihre Akkorde mit einer Moll-Tonart, dem vi-Akkord der Zeile. C-Dur und A-Moll "
                  "nutzen dieselben Akkorde, G-Dur und E-Moll ebenso. Welche es ist, entscheidet der Heimatakkord: "
                  "Beginnt und endet das Lied auf Am und kehrt immer wieder dorthin zurück, steht es in A-Moll – "
                  "obwohl alle Akkorde auch zu C passen."),

            ("h3", "Kirchentonarten und Tonartwechsel"),
            ("p", "Manche Lieder passen in keine Zeile genau. Drei häufige Fälle:"),
            ("ul", [
                "**Dorisch** – Moll mit Dur-Akkord auf der IV, etwa Am und D. Das ist *A-Dorisch*, oft geschrieben als "
                "„A-Moll (dorisch)“.",
                "**Mixolydisch** – Dur mit einem Dur-Akkord einen Ganzton unter der Tonika, etwa D, C und G mit D als "
                "Heimat. Das ist *D-Mixolydisch*, verbreitet im Rock.",
                "**Modulation** – das Lied wechselt die Tonart, oft einen Halb- oder Ganzton nach oben im letzten "
                "Refrain. Bestimm die Tonart dann je Teil.",
            ]),
            ("app", "HarmoniChords erkennt die Tonart aus deiner Audiodatei oder Aufnahme – samt Kirchentonart, etwa "
                    "„A-Moll (dorisch)“ – und markiert Tonartwechsel direkt im Akkordraster.", "home"),

            ("h2", "Weg 3: Tonart per App erkennen lassen"),
            ("p", "Tonart-Apps analysieren die Aufnahme und schlagen eine Tonart vor. Das geht schnell, ist aber nicht "
                  "unfehlbar: viel modale Harmonik, ein langes Intro auf einem anderen Akkord oder ein Tonartwechsel "
                  "können sie täuschen. Nimm das Ergebnis als starken Hinweis und prüf es per Gehör oder mit der Tabelle. "
                  "HarmoniChords rechnet offline auf deinem Android-Handy und zeigt auch die Akkorde, sodass du die "
                  "Tonart daran gegenprüfen kannst. Die Akkorde selbst herausfinden: "
                  "[Akkorde eines Liedes herausfinden](guide:find_chords_of_a_song)."),

            ("h2", "Für Mundharmonika: von der Tonart zur Harp"),
            ("p", "Steht die Tonart fest, ist die Wahl der Mundharmonika schnell erledigt:"),
            ("ul", [
                "**2. Position** (Blues, Rock, Pop): Harp eine Quarte über der Tonart des Lieds – Lied in G → C-Harp, "
                "Lied in A → D-Harp, Lied in E → A-Harp.",
                "**1. Position** (Volkslied, Melodie): Harp in der Tonart des Lieds – Lied in C → C-Harp.",
                "**3. Position** (Moll, dorisch): Harp einen Ganzton tiefer – Lied in D-Moll → C-Harp.",
            ]),
            ("p", "Alle Tonarten auf einen Blick, mit Kapodaster-Lagen für die Gitarre: "
                  "[Tonart-Tabelle für Mundharmonika und Gitarre](guide:harmonica_guitar_key_chart)."),

            ("faq", [
                ("Ist der erste Akkord immer die Tonart?",
                 "Oft, aber nicht immer. Manche Lieder beginnen auf der IV oder V. Verlässlicher sind der Schlussakkord "
                 "und der Akkord, zu dem das Lied immer wieder zurückkehrt."),
                ("Was ist der Unterschied zwischen C-Dur und A-Moll?",
                 "Gleiche Töne, gleiche Akkorde. Der Unterschied ist der Heimatakkord: C in C-Dur, Am in A-Moll."),
                ("Kann ein Lied zwei Tonarten haben?",
                 "Ja. Viele Lieder modulieren, etwa einen Ton höher im letzten Refrain. Jeder Teil hat dann seine eigene Tonart."),
                ("Wie zuverlässig erkennen Apps die Tonart?",
                 "Bei klaren Aufnahmen meist richtig, sie verwechseln aber gern Dur und Parallel-Moll oder Kirchentonarten. "
                 "Prüf das Ergebnis an den Akkorden."),
            ]),
        ],
    },
}
