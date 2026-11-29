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
                "12 major keys, or use a key finder app.",
        "h1": "How to find the key of a song",
        "lead": "The key is the note and chord a song comes to rest on, usually the last chord. Hum that note, or "
                "find the major key whose seven chords contain all chords of the song.",
        "body": [
            ("p", "The key tells you which harmonica to use, where to put a capo and which notes fit a solo. There are "
                  "three methods: by ear, from the chords, or with an app."),

            ("h2", "Finding the key by ear"),
            ("ol", [
                "**Listen to the end.** Most songs end on the tonic, the home chord. Start with the last chord.",
                "**Hum the home note.** Pause the song anywhere and hum the note that would make it sound finished. "
                "That note is the tonic.",
                "**Find the note on an instrument.** Play single notes until one matches. Check it at several places "
                "in the song; it should work as a resting point everywhere.",
                "**Major or minor.** Play the major and the minor chord on that note along with the song. The one "
                "that fits gives the mode: A major or A minor.",
            ]),
            ("tip", "At the end of a phrase the bass usually lands on the tonic."),

            ("h2", "Finding the key from the chords"),
            ("p", "Every major key has seven *diatonic* chords, built only from the notes of its scale. The pattern is "
                  "always I, ii, iii, IV, V, vi, vii° (major, minor, minor, major, major, minor, diminished)."),
            ("table", ["Key", "I", "ii", "iii", "IV", "V", "vi", "vii°"], _KEYS_EN),
            ("p", "F# major and Gb major sound the same; use the spelling the song uses. How to use the table:"),
            ("ol", [
                "Write down all chords of the song (or of one section).",
                "Find the row that contains all or almost all of them.",
                "If two rows fit, the key is the one whose I chord the song resolves to.",
            ]),
            ("p", "Example: a song uses G, C, D and Em. All four are in the row for G (I, IV, V, vi). C would also fit "
                  "except for D major, so the key is **G major**."),

            ("h3", "Dominant seventh resolving to I"),
            ("p", "A dominant seventh chord (like D^7^) leads to the chord a fifth below (G). D^7^ → G at the end of a "
                  "phrase points to G as the key. In minor keys the V is often major too: E or E^7^ → Am points to "
                  "**A minor**."),

            ("h3", "Relative major and minor"),
            ("p", "Every major key shares its chords with a minor key, the vi chord of its row: C major and A minor, "
                  "G major and E minor. The home chord decides. If the song starts, ends and keeps returning to Am, it "
                  "is in A minor, although all chords also fit C."),

            ("h3", "Modes and key changes"),
            ("p", "Some songs fit no row exactly. Three common cases:"),
            ("ul", [
                "**Dorian**: a minor key with a major IV chord, for example Am and D. That is *A Dorian*, often "
                "written \"A minor (Dorian)\".",
                "**Mixolydian**: a major key with a major chord a whole step below the tonic, for example D, C and G "
                "with D as home. That is *D Mixolydian*, common in rock.",
                "**Modulation**: the song changes key, often a half or whole step up for the last chorus. Find the "
                "key of each section separately.",
            ]),
            ("app", "HarmoniChords detects the key from an audio file or recording, including modes such as "
                    "\"A minor (Dorian)\", and marks key changes in the chord grid.", "home"),

            ("h2", "Finding the key with an app"),
            ("p", "Key finder apps analyze the recording and suggest a key. Modal harmony, a long intro on another "
                  "chord or a key change can lead to a wrong result, so check it by ear or with the table above. "
                  "HarmoniChords runs offline on Android and also shows the chords, so you can compare the key with "
                  "them. For the chords themselves, see "
                  "[how to find the chords of a song](guide:find_chords_of_a_song)."),

            ("h2", "Which harmonica for the song's key"),
            ("ul", [
                "**2nd position** (blues, rock, pop): harmonica a fourth above the song's key. Song in G → C "
                "harmonica, song in A → D harmonica, song in E → A harmonica.",
                "**1st position** (folk, melodies): harmonica in the song's key. Song in C → C harmonica.",
                "**3rd position** (minor, Dorian): harmonica a whole step below. Song in D minor → C harmonica.",
            ]),
            ("p", "All keys with capo positions for guitar: "
                  "[harmonica and guitar key chart](guide:harmonica_guitar_key_chart)."),

            ("faq", [
                ("Is the key always the first chord?",
                 "No. Some songs start on IV or V. The last chord and the chord the song keeps returning to are more "
                 "reliable."),
                ("What's the difference between C major and A minor?",
                 "Same notes and chords, different home chord: C in C major, Am in A minor."),
                ("Can a song be in two keys?",
                 "Yes. Many songs modulate, for example a step up in the last chorus. Each section then has its own key."),
                ("How accurate are song key finder apps?",
                 "On clear recordings they are usually right. They can confuse relative major and minor, or modes. "
                 "Check the result against the chords."),
            ]),
        ],
    },
    "de": {
        "slug": "tonart-eines-liedes-bestimmen",
        "nav": "Tonart bestimmen",
        "title": "Tonart eines Liedes bestimmen: nach Gehör, Akkorden, App",
        "desc": "Tonart eines Liedes bestimmen: Grundton heraushören, Tonart aus den Akkorden ablesen (Tabelle aller "
                "12 Dur-Tonarten) oder per App erkennen.",
        "h1": "Tonart eines Liedes bestimmen",
        "lead": "Die Tonart ist der Ton und Akkord, auf dem ein Lied zur Ruhe kommt, meist der Schlussakkord. Summ "
                "diesen Ton oder such die Dur-Tonart, deren sieben Akkorde alle Akkorde des Lieds enthalten.",
        "body": [
            ("p", "Die Tonart bestimmt, welche Mundharmonika du nimmst, wo der Kapodaster sitzt und welche Töne im Solo "
                  "passen. Es gibt drei Wege: nach Gehör, aus den Akkorden oder per App."),

            ("h2", "Tonart nach Gehör bestimmen"),
            ("ol", [
                "**Hör dir den Schluss an.** Die meisten Lieder enden auf der Tonika, dem Heimatakkord. Beginn mit dem "
                "letzten Akkord.",
                "**Summ den Heimatton.** Halte das Lied irgendwo an und summ den Ton, mit dem es fertig klingen würde. "
                "Das ist der Grundton der Tonart.",
                "**Such den Ton auf einem Instrument.** Spiel Einzeltöne, bis einer passt. Prüf ihn an mehreren "
                "Stellen; als Ruhepunkt sollte er überall passen.",
                "**Dur oder Moll.** Spiel den Dur- und den Moll-Akkord auf diesem Ton zum Lied. Der passende ergibt das "
                "Tongeschlecht: A-Dur oder A-Moll.",
            ]),
            ("tip", "Am Ende einer Phrase landet der Bass meist auf dem Grundton."),

            ("h2", "Tonart aus den Akkorden bestimmen"),
            ("p", "Jede Dur-Tonart hat sieben *leitereigene* Akkorde, gebildet nur aus Tönen ihrer Tonleiter. Das Muster "
                  "ist immer I, ii, iii, IV, V, vi, vii° (Dur, Moll, Moll, Dur, Dur, Moll, vermindert)."),
            ("table", ["Tonart", "I", "ii", "iii", "IV", "V", "vi", "vii°"], _KEYS_EN),
            ("p", "Die Tabelle nutzt internationale Namen wie die App: B ist das deutsche H, Bb das deutsche B. "
                  "Fis-Dur (F#) und Ges-Dur (Gb) klingen gleich; nimm die Schreibweise des Lieds. So nutzt du die Tabelle:"),
            ("ol", [
                "Schreib alle Akkorde des Lieds (oder eines Teils) auf.",
                "Such die Zeile, die alle oder fast alle enthält.",
                "Passen zwei Zeilen, gilt die, zu deren I-Akkord das Lied auflöst.",
            ]),
            ("p", "Beispiel: Ein Lied hat G, C, D und Em. Alle vier stehen in der Zeile G (I, IV, V, vi). C würde bis auf "
                  "D-Dur auch passen, also ist die Tonart **G-Dur**."),

            ("h3", "Dominantseptakkord vor der I"),
            ("p", "Ein Dominantseptakkord (etwa D^7^) führt in den Akkord eine Quinte tiefer (G). D^7^ → G am "
                  "Phrasenende spricht für G als Tonart. In Moll ist die V oft ebenfalls Dur: E oder E^7^ → Am spricht "
                  "für **A-Moll**."),

            ("h3", "Paralleltonarten: Dur und Moll"),
            ("p", "Jede Dur-Tonart teilt ihre Akkorde mit einer Moll-Tonart, dem vi-Akkord ihrer Zeile: C-Dur und A-Moll, "
                  "G-Dur und E-Moll. Es entscheidet der Heimatakkord. Beginnt und endet das Lied auf Am und kehrt immer "
                  "wieder dorthin zurück, steht es in A-Moll, obwohl alle Akkorde auch zu C passen."),

            ("h3", "Kirchentonarten und Tonartwechsel"),
            ("p", "Manche Lieder passen in keine Zeile genau. Drei häufige Fälle:"),
            ("ul", [
                "**Dorisch**: Moll mit Dur-Akkord auf der IV, etwa Am und D. Das ist *A-Dorisch*, oft geschrieben als "
                "„A-Moll (dorisch)“.",
                "**Mixolydisch**: Dur mit einem Dur-Akkord einen Ganzton unter der Tonika, etwa D, C und G mit D als "
                "Heimat. Das ist *D-Mixolydisch*, verbreitet im Rock.",
                "**Modulation**: Das Lied wechselt die Tonart, oft einen Halb- oder Ganzton nach oben im letzten "
                "Refrain. Bestimm die Tonart dann je Teil.",
            ]),
            ("app", "HarmoniChords erkennt die Tonart aus einer Audiodatei oder Aufnahme, auch Kirchentonarten wie "
                    "„A-Moll (dorisch)“, und markiert Tonartwechsel im Akkordraster.", "home"),

            ("h2", "Tonart per App bestimmen"),
            ("p", "Tonart-Apps analysieren die Aufnahme und schlagen eine Tonart vor. Modale Harmonik, ein langes Intro "
                  "auf einem anderen Akkord oder ein Tonartwechsel können zu einem falschen Ergebnis führen. Prüf es "
                  "deshalb per Gehör oder mit der Tabelle. HarmoniChords rechnet offline auf Android und zeigt auch die "
                  "Akkorde, sodass du die Tonart daran prüfen kannst. Zu den Akkorden selbst: "
                  "[Akkorde eines Liedes herausfinden](guide:find_chords_of_a_song)."),

            ("h2", "Welche Mundharmonika zur Tonart passt"),
            ("ul", [
                "**2. Position** (Blues, Rock, Pop): Harp eine Quarte über der Tonart des Lieds. Lied in G → C-Harp, "
                "Lied in A → D-Harp, Lied in E → A-Harp.",
                "**1. Position** (Volkslied, Melodie): Harp in der Tonart des Lieds. Lied in C → C-Harp.",
                "**3. Position** (Moll, dorisch): Harp einen Ganzton tiefer. Lied in D-Moll → C-Harp.",
            ]),
            ("p", "Alle Tonarten mit Kapodaster-Lagen für die Gitarre: "
                  "[Tonart-Tabelle für Mundharmonika und Gitarre](guide:harmonica_guitar_key_chart)."),

            ("faq", [
                ("Ist der erste Akkord immer die Tonart?",
                 "Nein. Manche Lieder beginnen auf der IV oder V. Verlässlicher sind der Schlussakkord und der Akkord, "
                 "zu dem das Lied immer wieder zurückkehrt."),
                ("Was ist der Unterschied zwischen C-Dur und A-Moll?",
                 "Gleiche Töne und Akkorde, anderer Heimatakkord: C in C-Dur, Am in A-Moll."),
                ("Kann ein Lied zwei Tonarten haben?",
                 "Ja. Viele Lieder modulieren, etwa einen Ton höher im letzten Refrain. Jeder Teil hat dann seine eigene Tonart."),
                ("Wie zuverlässig erkennen Apps die Tonart?",
                 "Bei klaren Aufnahmen meist richtig. Sie verwechseln manchmal Dur und Parallel-Moll oder Kirchentonarten. "
                 "Prüf das Ergebnis an den Akkorden."),
            ]),
        ],
    },
}
