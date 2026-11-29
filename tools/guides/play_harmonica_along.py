# Anleitung: Mundharmonika zu Songs spielen (Mitspielen, Backing Tracks, Band)
# Zielsuchen (Google-Autocomplete 29.11.2026): play harmonica along with songs, harmonica play along songs,
# how to play popular songs on harmonica, can you play any song on harmonica, harmonica backing tracks,
# blues harmonica jam, how to play harmonica in a band; de: mundharmonika zu liedern spielen,
# mundharmonika mitspielen, blues mundharmonika.
# Musik geprueft: C-Harp Blasen C E G C E G C E G C, Ziehen D G B D F A B D F A.
# 2. Position auf C-Harp = G: I = G, IV = C, V = D.

G = {
    "order": 3,
    "related": ["find_key_of_a_song", "harmonica_guitar_key_chart", "find_chords_of_a_song"],
    "en": {
        "slug": "play-harmonica-along-with-songs",
        "nav": "Play harmonica along",
        "title": "How to Play Harmonica Along With Any Song (Step by Step)",
        "desc": "Play harmonica along with songs and backing tracks: find the key, pick the right harmonica, "
                "learn which holes fit each chord and jam in a blues band.",
        "h1": "How to play harmonica along with songs",
        "lead": "To play harmonica along with a song, find the song's key, pick the harmonica that fits it "
                "(usually 2nd position: a harmonica a fourth above the song's key, so a C harmonica for a song in G), "
                "learn the chord progression and aim for notes of the current chord on the first beat of each bar.",
        "body": [
            ("p", "You don't need tabs for every song. With a 10-hole diatonic harmonica, a little theory and "
                  "your ears, you can join in with almost any blues, rock, pop or folk song. Here is the method, "
                  "step by step, with a C harmonica as the example."),

            ("h2", "Can you play any song on harmonica?"),
            ("p", "Almost – as long as you use the right harmonica for the key. A diatonic harmonica is built for one "
                  "major scale, so each key needs its own harmonica (or a chromatic harmonica). Songs that stay in "
                  "one key and use mostly the main chords work best. Songs that change key often or use many "
                  "chords from outside the key need bends or a second harmonica."),

            ("h2", "Step 1: Find the key of the song"),
            ("p", "The key is the note the song feels \"at home\" on – usually the first and last chord. Hum along "
                  "and find the note you could hold over the end of the song. If you're unsure, read "
                  "[How to find the key of a song](guide:find_key_of_a_song): it shows three ways, by ear, from "
                  "the chords and with an app."),

            ("h2", "Step 2: Pick the harmonica (position)"),
            ("p", "A *position* describes how you use a harmonica relative to the song's key. Two positions cover "
                  "most music:"),
            ("ul", [
                "**2nd position (cross harp)** – for blues, rock, country and most pop in major keys. The harmonica "
                "is a fourth above the song's key: song in G → C harmonica, song in A → D harmonica, song in E → "
                "A harmonica. Your home note is draw 2 (or blow 3), and the draw notes give you a bluesy sound with bends.",
                "**1st position (straight harp)** – for folk songs, melodies, campfire songs. The harmonica has the "
                "same key as the song: song in C → C harmonica. Home note is blow 4.",
                "**3rd position** – for minor songs: the harmonica is a whole step below the song's key "
                "(song in D minor → C harmonica).",
            ]),
            ("table", ["Song key (major)", "2nd position (blues, rock, pop)", "1st position (folk, melody)"], [
                ["C", "F harmonica", "C harmonica"],
                ["D", "G harmonica", "D harmonica"],
                ["E", "A harmonica", "E harmonica"],
                ["F", "Bb harmonica", "F harmonica"],
                ["G", "C harmonica", "G harmonica"],
                ["A", "D harmonica", "A harmonica"],
                ["Bb", "Eb harmonica", "Bb harmonica"],
                ["B", "E harmonica", "B harmonica"],
            ]),
            ("p", "All 12 keys, minor keys and guitar capo positions are in the "
                  "[harmonica and guitar key chart](guide:harmonica_guitar_key_chart)."),

            ("h2", "Step 3: Know the chord progression"),
            ("p", "Most songs you'll jam to use three chords: I, IV and V – the chords on the 1st, 4th and 5th "
                  "note of the scale. In G that's G, C and D. The classic 12-bar blues in G runs:"),
            ("p", "**| G | G | G | G | C | C | G | G | D | C | G | D |**"),
            ("p", "You don't need to know every chord in advance, but you should know when the change to IV and to "
                  "V comes. If you don't have the chords, see "
                  "[how to find the chords of a song](guide:find_chords_of_a_song)."),

            ("h2", "Step 4: Which holes fit each chord"),
            ("p", "Here is the C harmonica in 2nd position, so the song is in G. As a reminder, a C harmonica "
                  "gives you blow notes C E G C E G C E G C and draw notes D G B D F A B D F A (holes 1 to 10)."),
            ("table", ["Chord", "Chord tones", "Holes that fit (C harmonica)", "Careful with"], [
                ["G (I)", "G B D", "Draw 1–4 (D G B D) as a chord; draw 7 (B), draw 8 (D); blow 3, 6, 9 (G). "
                                   "For G^7^ add draw 5 (F)", "Blow chords (C E G) – that's the IV chord"],
                ["C (IV)", "C E G", "Blow 1–6 (C E G C E G) or any blow chord", "Draw 1–4 (that's the G chord)"],
                ["D (V)", "D F# A", "Draw 1, 4 and 8 (D); draw 6 and 10 (A); F# only as a bend: draw 2 (or blow 9) bent down a half step. "
                                    "For D^7^ the C on blow 4 or 7 fits too",
                 "Draw 5 and draw 9 (F)"],
            ]),
            ("p", "The V chord is the tricky one. Draw 4–6 gives D F A and draw 8–10 gives D F A as well. That is a "
                  "**D minor** chord: the F clashes with the F# of the D major chord the band is playing. So on the D "
                  "chord play draw 4 and draw 6 as single notes, or draw 8 and draw 10, and skip the F in between. "
                  "In a blues, a short F can work as a passing \"blue note\", but held as a chord it sounds wrong."),
            ("p", "In 1st position (song in C on a C harmonica) it's simpler: C is any blow chord, G is draw 1–4, "
                  "and F fits draw 5 (F), draw 6 (A), blow 7 (C) and draw 9–10 (F A)."),
            ("img", "harp-card", "HarmoniChords harmonica card showing the holes for an F7 chord on an F harmonica, "
                                 "root, third and fifth in different colors",
             "The harmonica card in HarmoniChords: holes for the current chord, root, third and fifth in color."),

            ("h2", "Step 5: Play target notes on the one"),
            ("p", "You don't have to play chords all the time. Single notes sound great if you land on a chord tone – "
                  "the root, third or fifth – when the chord changes, usually on beat 1 of the bar. In between you "
                  "can play anything from the scale; the target note makes it sound intentional."),
            ("ul", [
                "**G chord:** root G = draw 2 or blow 3, third B = draw 3 or draw 7, fifth D = draw 4.",
                "**C chord:** root C = blow 4, third E = blow 5, fifth G = blow 6.",
                "**D chord:** root D = draw 4, fifth A = draw 6, third F# = draw 2 bent down a half step.",
            ]),
            ("tip", "Start with roots only: play the root of every chord on beat 1 and hold it. Once that feels easy, "
                    "add the fifth, then short phrases that end on a chord tone."),
            ("app", "HarmoniChords listens to the song, shows the key and the harmonica to use and, for every chord, "
                    "the holes that fit – in time with the music.", "home"),

            ("h2", "Practice with backing tracks"),
            ("p", "Backing tracks are recordings without a lead instrument, made to jam along with. Look for "
                  "\"blues backing track in A\" or similar and pick a D harmonica for 2nd position. Tips:"),
            ("ul", [
                "Start slow. A backing track at 70–80 BPM gives you time to hear the chord changes.",
                "Loop one section, for example the four bars where the chord moves to IV and back.",
                "Count the bars of a 12-bar blues out loud until you feel the changes without counting.",
                "Record yourself and listen back: do your long notes land on chord tones?",
            ]),
            ("img", "grid", "Chord grid in HarmoniChords with F7 and C7, the current beat highlighted in yellow",
             "The chord grid follows the music – you always see which chord comes next."),
            ("p", "In HarmoniChords you can open a backing track file, slow it down to 50 % without changing the "
                  "pitch and loop single bars. Scales, positions and chord tones for every key are on our sister "
                  "site [Harmonica Cheatsheet](cheatsheet:/)."),

            ("h2", "How to play harmonica in a band"),
            ("ul", [
                "**Leave space.** Play between the vocal lines, not on top of them. Short fills at the end of a line "
                "work better than constant playing.",
                "**Watch the volume.** Through a mic, cup it with your hands and keep a steady distance. Unplugged, "
                "stand where you can hear yourself without blowing too hard.",
                "**Agree on solos.** Take a solo when it's your turn, then step back for guitar or keys.",
                "**Have the right keys ready.** Write the key of each song on the set list with the harmonica next "
                "to it, and lay the harmonicas out in order.",
                "**Play rhythm.** Chugging draw chords on 1–4 in time with the drums gives a blues band drive without "
                "getting in the way.",
            ]),

            ("faq", [
                ("Can you play any song on harmonica?",
                 "Most songs, yes, if you use a harmonica in the right key. Songs with many chords outside the key "
                 "need bends, a second harmonica or a chromatic harmonica."),
                ("What harmonica do I need for a blues in A?",
                 "A D harmonica in 2nd position. For a blues in E use an A harmonica, for G a C harmonica."),
                ("Do I need to bend notes to play along?",
                 "No. You can start with blow and draw notes only. Bends add the blues sound and give you notes like "
                 "the F# for the V chord in 2nd position."),
                ("Why does my harmonica sound wrong on one chord?",
                 "Often it's the V chord in 2nd position: draw 4–6 and draw 8–10 form a minor chord. Play draw 4 and 6 "
                 "(or 8 and 10) as single notes instead."),
            ]),
        ],
    },
    "de": {
        "slug": "mundharmonika-zu-liedern-spielen",
        "nav": "Mundharmonika mitspielen",
        "title": "Mundharmonika zu Liedern spielen: so spielst du mit",
        "desc": "Mundharmonika zu Liedern spielen: Tonart finden, passende Mundharmonika wählen, die richtigen "
                "Löcher zu jedem Akkord – und im Blues mitjammen.",
        "h1": "Mundharmonika zu Liedern spielen: Mitspielen Schritt für Schritt",
        "lead": "Um Mundharmonika zu einem Lied zu spielen, bestimmst du die Tonart, nimmst die passende Mundharmonika "
                "(meist 2. Position: eine Quarte über der Tonart des Lieds, also C-Mundharmonika für ein Lied in G), "
                "lernst die Akkordfolge und triffst auf der Eins jedes Takts einen Ton des aktuellen Akkords.",
        "body": [
            ("p", "Du brauchst nicht für jedes Lied eine Tabulatur. Mit einer 10-Loch-Mundharmonika, etwas Theorie und "
                  "deinem Gehör kannst du bei fast jedem Blues-, Rock-, Pop- oder Folksong mitspielen. Hier der Weg "
                  "Schritt für Schritt, am Beispiel einer C-Harp."),

            ("h2", "Kann man jedes Lied auf der Mundharmonika spielen?"),
            ("p", "Fast – wenn die Mundharmonika zur Tonart passt. Eine diatonische Harp ist auf eine Dur-Tonleiter "
                  "gestimmt, deshalb brauchst du je Tonart eine eigene (oder eine chromatische). Am besten klappen Lieder, "
                  "die in einer Tonart bleiben und vor allem die Hauptakkorde nutzen. Häufige Tonartwechsel oder viele "
                  "fremde Akkorde verlangen Bendings oder eine zweite Harp."),

            ("h2", "Schritt 1: Tonart des Lieds finden"),
            ("p", "Die Tonart ist der Ton, auf dem das Lied „zu Hause“ ist – meist der erste und der letzte Akkord. Summ "
                  "mit und such den Ton, den du über dem Schluss lange halten könntest. Wie das sicher geht, steht in "
                  "[Tonart eines Liedes bestimmen](guide:find_key_of_a_song): nach Gehör, aus den Akkorden und per App."),

            ("h2", "Schritt 2: Die passende Mundharmonika wählen (Position)"),
            ("p", "Die *Position* sagt, wie du eine Harp im Verhältnis zur Tonart des Lieds spielst. Zwei Positionen "
                  "decken das meiste ab:"),
            ("ul", [
                "**2. Position (Cross Harp)** – für Blues, Rock, Country und die meisten Dur-Popsongs. Die Harp liegt "
                "eine Quarte über der Tonart des Lieds: Lied in G → C-Harp, Lied in A → D-Harp, Lied in E → A-Harp. "
                "Dein Grundton ist Ziehen 2 (oder Blasen 3); die Ziehtöne mit Bendings klingen bluesig.",
                "**1. Position (Straight Harp)** – für Volkslieder, Melodien, Lagerfeuer. Harp und Lied haben dieselbe "
                "Tonart: Lied in C → C-Harp. Grundton ist Blasen 4.",
                "**3. Position** – für Moll-Lieder: Die Harp liegt einen Ganzton unter der Tonart des Lieds "
                "(Lied in D-Moll → C-Harp).",
            ]),
            ("table", ["Tonart des Lieds (Dur)", "2. Position (Blues, Rock, Pop)", "1. Position (Folk, Melodie)"], [
                ["C", "F-Mundharmonika", "C-Mundharmonika"],
                ["D", "G-Mundharmonika", "D-Mundharmonika"],
                ["E", "A-Mundharmonika", "E-Mundharmonika"],
                ["F", "Bb-Mundharmonika", "F-Mundharmonika"],
                ["G", "C-Mundharmonika", "G-Mundharmonika"],
                ["A", "D-Mundharmonika", "A-Mundharmonika"],
                ["Bb", "Eb-Mundharmonika", "Bb-Mundharmonika"],
                ["B (dt. H)", "E-Mundharmonika", "B-Mundharmonika (dt. H)"],
            ]),
            ("p", "Alle 12 Tonarten, Moll und Kapodaster-Lagen findest du in der "
                  "[Tonart-Tabelle für Mundharmonika und Gitarre](guide:harmonica_guitar_key_chart)."),

            ("h2", "Schritt 3: Die Akkordfolge kennen"),
            ("p", "Die meisten Lieder zum Mitjammen kommen mit drei Akkorden aus: I, IV und V – den Akkorden auf dem "
                  "1., 4. und 5. Ton der Tonleiter. In G sind das G, C und D. Der klassische 12-Takt-Blues in G:"),
            ("p", "**| G | G | G | G | C | C | G | G | D | C | G | D |**"),
            ("p", "Du musst nicht jeden Akkord vorher kennen, aber du solltest wissen, wann der Wechsel zur IV und zur V "
                  "kommt. Fehlen dir die Akkorde: [Akkorde eines Liedes herausfinden](guide:find_chords_of_a_song)."),

            ("h2", "Schritt 4: Welche Löcher zu welchem Akkord passen"),
            ("p", "Beispiel C-Harp in 2. Position, das Lied steht also in G. Zur Erinnerung: Die C-Harp hat auf den "
                  "Löchern 1 bis 10 die Blastöne C E G C E G C E G C und die Ziehtöne D G B D F A B D F A "
                  "(B ist das deutsche H)."),
            ("table", ["Akkord", "Akkordtöne", "Passende Löcher (C-Harp)", "Vorsicht bei"], [
                ["G (I)", "G B D", "Ziehen 1–4 (D G B D) als Akkord; Ziehen 7 (B), Ziehen 8 (D); Blasen 3, 6, 9 (G). "
                                   "Für G^7^ zusätzlich Ziehen 5 (F)", "Blasakkorden (C E G) – das ist die IV"],
                ["C (IV)", "C E G", "Blasen 1–6 (C E G C E G) oder jeder Blasakkord", "Ziehen 1–4 (das ist der G-Akkord)"],
                ["D (V)", "D F# A", "Ziehen 1, 4 und 8 (D); Ziehen 6 und 10 (A); F# nur als Bending: Ziehen 2 (oder Blasen 9), einen Halbton "
                                    "heruntergebendet. Für D^7^ passt auch das C auf Blasen 4 oder 7",
                 "Ziehen 5 und Ziehen 9 (F)"],
            ]),
            ("p", "Knifflig ist die V. Ziehen 4–6 ergibt D F A, Ziehen 8–10 ebenfalls D F A. Das ist ein **D-Moll**-Akkord: "
                  "Das F reibt sich mit dem F# des D-Dur-Akkords, den die Band spielt. Spiel beim D also Ziehen 4 und "
                  "Ziehen 6 als Einzeltöne oder Ziehen 8 und Ziehen 10 – und lass das F dazwischen weg. Im Blues kann "
                  "ein kurzes F als „Blue Note“ im Vorbeigehen klingen, als gehaltener Akkord klingt es falsch."),
            ("p", "In 1. Position (Lied in C, C-Harp) ist es einfacher: C ist jeder Blasakkord, G ist Ziehen 1–4, und zum "
                  "F passen Ziehen 5 (F), Ziehen 6 (A), Blasen 7 (C) und Ziehen 9–10 (F A)."),
            ("img", "harp-card", "Mundharmonika-Karte von HarmoniChords mit den Löchern für einen F7-Akkord auf einer "
                                 "F-Mundharmonika, Grundton, Terz und Quinte farbig",
             "Die Mundharmonika-Karte in HarmoniChords: Löcher zum aktuellen Akkord, Grundton, Terz und Quinte in Farbe."),

            ("h2", "Schritt 5: Zieltöne auf der Eins"),
            ("p", "Du musst nicht dauernd Akkorde spielen. Einzeltöne klingen gut, wenn du beim Akkordwechsel – meist "
                  "auf der Eins des Takts – auf einem Akkordton landest: Grundton, Terz oder Quinte. Dazwischen darfst "
                  "du alles aus der Tonleiter spielen; der Zielton lässt es gewollt klingen."),
            ("ul", [
                "**G-Akkord:** Grundton G = Ziehen 2 oder Blasen 3, Terz B (H) = Ziehen 3 oder Ziehen 7, Quinte D = Ziehen 4.",
                "**C-Akkord:** Grundton C = Blasen 4, Terz E = Blasen 5, Quinte G = Blasen 6.",
                "**D-Akkord:** Grundton D = Ziehen 4, Quinte A = Ziehen 6, Terz F# = Ziehen 2 mit Halbton-Bending.",
            ]),
            ("tip", "Fang nur mit Grundtönen an: Spiel auf der Eins den Grundton jedes Akkords und halte ihn. Sitzt das, "
                    "nimm die Quinte dazu, dann kurze Phrasen, die auf einem Akkordton enden."),
            ("app", "HarmoniChords hört sich das Lied an, zeigt Tonart und passende Mundharmonika und zu jedem Akkord die "
                    "Löcher – im Takt der Musik.", "home"),

            ("h2", "Mit Backing Tracks üben"),
            ("p", "Backing Tracks sind Aufnahmen ohne Soloinstrument, gemacht zum Mitspielen. Such zum Beispiel "
                  "„Blues Backing Track in A“ und nimm eine D-Harp für die 2. Position. So übst du sinnvoll:"),
            ("ul", [
                "Langsam anfangen. Bei 70–80 BPM hörst du die Akkordwechsel kommen.",
                "Einen Teil in Schleife spielen, etwa die vier Takte, in denen es zur IV und zurück geht.",
                "Beim 12-Takt-Blues laut mitzählen, bis du die Wechsel ohne Zählen spürst.",
                "Dich selbst aufnehmen und anhören: Landen die langen Töne auf Akkordtönen?",
            ]),
            ("img", "grid", "Akkordraster in HarmoniChords mit F7 und C7, der aktuelle Schlag gelb hervorgehoben",
             "Das Akkordraster läuft mit – du siehst immer, welcher Akkord als Nächstes kommt."),
            ("p", "In HarmoniChords öffnest du die Datei eines Backing Tracks, bremst sie auf 50 % ohne Tonhöhenänderung "
                  "und spielst einzelne Takte in Schleife. Tonleitern, Positionen und Akkordtöne für jede Tonart findest "
                  "du auf unserer Schwesterseite [Harmonica Cheatsheet](cheatsheet:/)."),

            ("h2", "Blues-Mundharmonika in der Band"),
            ("ul", [
                "**Platz lassen.** Spiel zwischen den Gesangszeilen, nicht darüber. Kurze Fills am Zeilenende wirken "
                "mehr als Dauerspiel.",
                "**Auf die Lautstärke achten.** Am Mikrofon die Hände um Harp und Mikro schließen und den Abstand "
                "gleich halten. Ohne Verstärker so stehen, dass du dich hörst, ohne zu pressen.",
                "**Soli absprechen.** Spiel dein Solo, wenn du dran bist, und nimm dich danach für Gitarre oder Keys zurück.",
                "**Die richtigen Harps bereitlegen.** Schreib zu jedem Lied auf der Setliste Tonart und Harp und leg die "
                "Mundharmonikas in dieser Reihenfolge hin.",
                "**Rhythmus spielen.** Ziehakkorde auf 1–4 im Takt des Schlagzeugs geben einer Bluesband Schub, "
                "ohne im Weg zu sein.",
            ]),

            ("faq", [
                ("Kann man jedes Lied mit der Mundharmonika spielen?",
                 "Die meisten, wenn die Harp in der passenden Tonart ist. Lieder mit vielen Akkorden außerhalb der "
                 "Tonart brauchen Bendings, eine zweite Harp oder eine chromatische Mundharmonika."),
                ("Welche Mundharmonika brauche ich für einen Blues in A?",
                 "Eine D-Mundharmonika in 2. Position. Für einen Blues in E eine A-Harp, für G eine C-Harp."),
                ("Muss ich Bendings können, um mitzuspielen?",
                 "Nein. Blas- und Ziehtöne reichen für den Anfang. Bendings bringen den Bluesklang und Töne wie das F# "
                 "für die V in 2. Position."),
                ("Warum klingt meine Mundharmonika bei einem Akkord schief?",
                 "Oft ist es die V in 2. Position: Ziehen 4–6 und Ziehen 8–10 ergeben einen Moll-Akkord. Spiel stattdessen "
                 "Ziehen 4 und 6 (oder 8 und 10) als Einzeltöne."),
            ]),
        ],
    },
}
