# Anleitung: Mundharmonika zu Songs spielen (Mitspielen, Backing Tracks, Band)
# Zielsuchen (Google-Autocomplete 29.11.2026): play harmonica along with songs, harmonica play along songs,
# how to play popular songs on harmonica, can you play any song on harmonica, harmonica backing tracks,
# blues harmonica jam, how to play harmonica in a band; de: mundharmonika zu liedern spielen,
# mundharmonika mitspielen, blues mundharmonika.
# Musik geprueft: C-Harp Blasen C E G C E G C E G C, Ziehen D G B D F A B D F A.
# 2. Position auf C-Harp = G: I = G, IV = C, V = D.
# Text gestrafft 29.11.2026 (Inhaber: „voller Gelaber“): Ueberschriften sachlich, keine Fuellsaetze.

G = {
    "order": 3,
    "related": ["find_key_of_a_song", "harmonica_guitar_key_chart", "find_chords_of_a_song"],
    "en": {
        "slug": "play-harmonica-along-with-songs",
        "nav": "Play harmonica along",
        "title": "How to Play Harmonica Along With Songs: Key, Holes, Chords",
        "desc": "Play harmonica along with songs and backing tracks: find the key, choose the harmonica, "
                "see which holes fit each chord, play in a blues band.",
        "h1": "How to play harmonica along with songs",
        "lead": "Find the key of the song and choose the matching harmonica. For blues, rock and pop this is usually "
                "2nd position: a harmonica a fourth above the song's key, so a C harmonica for a song in G. Then play "
                "notes of the current chord on the first beat of each bar.",
        "body": [
            ("p", "You do not need tabs for this. The examples use a 10-hole diatonic harmonica in C."),

            ("h2", "Which songs can be played on harmonica"),
            ("p", "A diatonic harmonica is tuned to one major scale, so each key needs its own harmonica (or a "
                  "chromatic harmonica). Songs that stay in one key and mostly use the main chords work best. Songs "
                  "that change key often or use many chords from outside the key need bends or a second harmonica."),

            ("h2", "Step 1: Find the key of the song"),
            ("p", "The key is the note on which the song sounds finished, usually the first and last chord. Hum the "
                  "note you could hold over the end of the song. Three methods (by ear, from the chords, with an app) "
                  "are in [How to find the key of a song](guide:find_key_of_a_song)."),

            ("h2", "Step 2: Choose the harmonica (position)"),
            ("p", "A *position* describes how you use a harmonica relative to the song's key. Three positions cover "
                  "most music:"),
            ("ul", [
                "**2nd position (cross harp)** – blues, rock, country and most pop in major keys. The harmonica "
                "is a fourth above the song's key: song in G → C harmonica, song in A → D harmonica, song in E → "
                "A harmonica. The home note is draw 2 (or blow 3). The draw notes and bends give the blues sound.",
                "**1st position (straight harp)** – folk songs and melodies. The harmonica has the "
                "same key as the song: song in C → C harmonica. Home note is blow 4.",
                "**3rd position** – minor songs. The harmonica is a whole step below the song's key "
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
            ("p", "All 12 keys, minor keys and guitar capo positions: "
                  "[harmonica and guitar key chart](guide:harmonica_guitar_key_chart)."),

            ("h2", "Step 3: Learn the chord progression"),
            ("p", "Most songs for jamming use three chords: I, IV and V, the chords on the 1st, 4th and 5th "
                  "note of the scale. In G these are G, C and D. A 12-bar blues in G:"),
            ("p", "**| G | G | G | G | C | C | G | G | D | C | G | D |**"),
            ("p", "You should know when the change to IV and to V comes. How to work out the chords: "
                  "[how to find the chords of a song](guide:find_chords_of_a_song)."),

            ("h2", "Step 4: Holes for each chord on a C harmonica (song in G)"),
            ("p", "C harmonica in 2nd position, song in G. Holes 1 to 10: blow notes C E G C E G C E G C, "
                  "draw notes D G B D F A B D F A."),
            ("table", ["Chord", "Chord tones", "Holes that fit (C harmonica)", "Careful with"], [
                ["G (I)", "G B D", "Draw 1–4 (D G B D) as a chord; draw 7 (B), draw 8 (D); blow 3, 6, 9 (G). "
                                   "For G^7^ add draw 5 (F)", "Blow chords (C E G) – that's the IV chord"],
                ["C (IV)", "C E G", "Blow 1–6 (C E G C E G) or any blow chord", "Draw 1–4 (that's the G chord)"],
                ["D (V)", "D F# A", "Draw 1, 4 and 8 (D); draw 6 and 10 (A); F# only as a bend: draw 2 (or blow 9) bent down a half step. "
                                    "For D^7^ the C on blow 4 or 7 fits too",
                 "Draw 5 and draw 9 (F)"],
            ]),
            ("p", "Draw 4–6 and draw 8–10 both give D F A, a **D minor** chord. Its F clashes with the F# of the "
                  "D major chord the band plays. On the D chord, play draw 4 and draw 6 (or draw 8 and draw 10) as "
                  "single notes and skip the F. In a blues a short F works as a passing \"blue note\"; held as a "
                  "chord it sounds wrong."),
            ("p", "In 1st position (song in C on a C harmonica): C is any blow chord, G is draw 1–4, "
                  "and F fits draw 5 (F), draw 6 (A), blow 7 (C) and draw 9–10 (F A)."),
            ("img", "harp-card", "HarmoniChords harmonica card showing the holes for an F7 chord on an F harmonica, "
                                 "root, third and fifth in different colors",
             "The harmonica card in HarmoniChords: holes for the current chord, root, third and fifth in color."),

            ("h2", "Step 5: Chord tones on beat 1"),
            ("p", "You do not have to play chords all the time. Single notes fit when you land on a chord tone (root, "
                  "third or fifth) at the chord change, usually on beat 1 of the bar. In between you can play any "
                  "note of the scale."),
            ("ul", [
                "**G chord:** root G = draw 2 or blow 3, third B = draw 3 or draw 7, fifth D = draw 4.",
                "**C chord:** root C = blow 4, third E = blow 5, fifth G = blow 6.",
                "**D chord:** root D = draw 4, fifth A = draw 6, third F# = draw 2 bent down a half step.",
            ]),
            ("tip", "Start with roots: play the root of each chord on beat 1 and hold it. Then add the fifth, "
                    "then short phrases that end on a chord tone."),
            ("app", "HarmoniChords detects the key and chords of the song, suggests the harmonica and shows the "
                    "holes for the current chord while the song plays.", "home"),

            ("h2", "Practice with backing tracks"),
            ("p", "Backing tracks are recordings without a lead instrument, made for playing along. For a "
                  "\"blues backing track in A\" use a D harmonica (2nd position)."),
            ("ul", [
                "Start at 70–80 BPM so you can hear the chord changes coming.",
                "Loop one section, for example the four bars where the chord moves to IV and back.",
                "Count the bars of a 12-bar blues out loud until you feel the changes without counting.",
                "Record yourself and check whether your long notes land on chord tones.",
            ]),
            ("img", "grid", "Chord grid in HarmoniChords with F7 and C7, the current beat highlighted in yellow",
             "The chord grid follows the music and shows the next chord."),
            ("p", "In HarmoniChords you can open a backing track file, slow it down to 50 % without changing the "
                  "pitch and loop single bars. Scales, positions and chord tones for every key are on the sister "
                  "site [Harmonica Cheatsheet](cheatsheet:/)."),

            ("h2", "Playing harmonica in a band"),
            ("ul", [
                "**Leave space.** Play between the vocal lines, not over them. Short fills at the end of a line "
                "work better than constant playing.",
                "**Volume.** With a mic, cup it with your hands and keep the same distance. Without a mic, "
                "stand where you can hear yourself without blowing too hard.",
                "**Agree on solos.** Take your solo, then step back for guitar or keys.",
                "**Harmonicas in order.** Write the key and the harmonica of each song on the set list and lay the "
                "harmonicas out in that order.",
                "**Rhythm.** Draw chords on holes 1–4 in time with the drums add drive to a blues band.",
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
        "title": "Mundharmonika zu Liedern spielen: Tonart, Löcher, Akkorde",
        "desc": "Mundharmonika zu Liedern spielen: Tonart bestimmen, passende Mundharmonika wählen, Löcher zu "
                "jedem Akkord, Spielen in der Bluesband.",
        "h1": "Mundharmonika zu Liedern spielen",
        "lead": "Bestimme die Tonart des Lieds und nimm die passende Mundharmonika. Für Blues, Rock und Pop ist das "
                "meist die 2. Position: eine Mundharmonika eine Quarte über der Tonart des Lieds, also eine C-Harp für "
                "ein Lied in G. Auf der Eins jedes Takts spielst du einen Ton des aktuellen Akkords.",
        "body": [
            ("p", "Eine Tabulatur brauchst du dafür nicht. Die Beispiele gelten für eine diatonische "
                  "10-Loch-Mundharmonika in C."),

            ("h2", "Welche Lieder auf der Mundharmonika gehen"),
            ("p", "Eine diatonische Harp ist auf eine Dur-Tonleiter gestimmt. Du brauchst deshalb je Tonart eine eigene "
                  "(oder eine chromatische). Am besten gehen Lieder, die in einer Tonart bleiben und vor allem die "
                  "Hauptakkorde nutzen. Häufige Tonartwechsel oder viele fremde Akkorde verlangen Bendings oder eine "
                  "zweite Harp."),

            ("h2", "Schritt 1: Tonart des Lieds finden"),
            ("p", "Die Tonart ist der Ton, auf dem das Lied abgeschlossen klingt, meist der erste und der letzte Akkord. "
                  "Summ den Ton, den du über dem Schluss lange halten könntest. Drei Wege (nach Gehör, aus den Akkorden, "
                  "per App) stehen in [Tonart eines Liedes bestimmen](guide:find_key_of_a_song)."),

            ("h2", "Schritt 2: Mundharmonika wählen (Position)"),
            ("p", "Die *Position* gibt an, wie du eine Harp im Verhältnis zur Tonart des Lieds spielst. Drei Positionen "
                  "decken das meiste ab:"),
            ("ul", [
                "**2. Position (Cross Harp)** – Blues, Rock, Country und die meisten Dur-Popsongs. Die Harp liegt "
                "eine Quarte über der Tonart des Lieds: Lied in G → C-Harp, Lied in A → D-Harp, Lied in E → A-Harp. "
                "Grundton ist Ziehen 2 (oder Blasen 3). Ziehtöne und Bendings ergeben den Bluesklang.",
                "**1. Position (Straight Harp)** – Volkslieder und Melodien. Harp und Lied haben dieselbe "
                "Tonart: Lied in C → C-Harp. Grundton ist Blasen 4.",
                "**3. Position** – Moll-Lieder. Die Harp liegt einen Ganzton unter der Tonart des Lieds "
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
            ("p", "Alle 12 Tonarten, Moll und Kapodaster-Lagen: "
                  "[Tonart-Tabelle für Mundharmonika und Gitarre](guide:harmonica_guitar_key_chart)."),

            ("h2", "Schritt 3: Akkordfolge lernen"),
            ("p", "Die meisten Lieder zum Mitspielen haben drei Akkorde: I, IV und V, die Akkorde auf dem "
                  "1., 4. und 5. Ton der Tonleiter. In G sind das G, C und D. Ein 12-Takt-Blues in G:"),
            ("p", "**| G | G | G | G | C | C | G | G | D | C | G | D |**"),
            ("p", "Du solltest wissen, wann der Wechsel zur IV und zur V kommt. Wie du die Akkorde herausfindest: "
                  "[Akkorde eines Liedes herausfinden](guide:find_chords_of_a_song)."),

            ("h2", "Schritt 4: Löcher je Akkord auf der C-Mundharmonika (Lied in G)"),
            ("p", "C-Harp in 2. Position, Lied in G. Löcher 1 bis 10: Blastöne C E G C E G C E G C, "
                  "Ziehtöne D G B D F A B D F A (B ist das deutsche H)."),
            ("table", ["Akkord", "Akkordtöne", "Passende Löcher (C-Harp)", "Vorsicht bei"], [
                ["G (I)", "G B D", "Ziehen 1–4 (D G B D) als Akkord; Ziehen 7 (B), Ziehen 8 (D); Blasen 3, 6, 9 (G). "
                                   "Für G^7^ zusätzlich Ziehen 5 (F)", "Blasakkorden (C E G) – das ist die IV"],
                ["C (IV)", "C E G", "Blasen 1–6 (C E G C E G) oder jeder Blasakkord", "Ziehen 1–4 (das ist der G-Akkord)"],
                ["D (V)", "D F# A", "Ziehen 1, 4 und 8 (D); Ziehen 6 und 10 (A); F# nur als Bending: Ziehen 2 (oder Blasen 9), einen Halbton "
                                    "heruntergebendet. Für D^7^ passt auch das C auf Blasen 4 oder 7",
                 "Ziehen 5 und Ziehen 9 (F)"],
            ]),
            ("p", "Ziehen 4–6 und Ziehen 8–10 ergeben beide D F A, einen **D-Moll**-Akkord. Sein F reibt sich mit dem F# "
                  "des D-Dur-Akkords, den die Band spielt. Spiel beim D deshalb Ziehen 4 und Ziehen 6 (oder Ziehen 8 und "
                  "Ziehen 10) als Einzeltöne und lass das F weg. Im Blues passt ein kurzes F als „Blue Note“ im "
                  "Vorbeigehen; als gehaltener Akkord klingt es falsch."),
            ("p", "In 1. Position (Lied in C, C-Harp): C ist jeder Blasakkord, G ist Ziehen 1–4, und zum "
                  "F passen Ziehen 5 (F), Ziehen 6 (A), Blasen 7 (C) und Ziehen 9–10 (F A)."),
            ("img", "harp-card", "Mundharmonika-Karte von HarmoniChords mit den Löchern für einen F7-Akkord auf einer "
                                 "F-Mundharmonika, Grundton, Terz und Quinte farbig",
             "Die Mundharmonika-Karte in HarmoniChords: Löcher zum aktuellen Akkord, Grundton, Terz und Quinte in Farbe."),

            ("h2", "Schritt 5: Akkordtöne auf der Eins"),
            ("p", "Du musst nicht dauernd Akkorde spielen. Einzeltöne passen, wenn du beim Akkordwechsel, meist auf der "
                  "Eins des Takts, auf einem Akkordton landest: Grundton, Terz oder Quinte. Dazwischen kannst du jeden "
                  "Ton der Tonleiter spielen."),
            ("ul", [
                "**G-Akkord:** Grundton G = Ziehen 2 oder Blasen 3, Terz B (H) = Ziehen 3 oder Ziehen 7, Quinte D = Ziehen 4.",
                "**C-Akkord:** Grundton C = Blasen 4, Terz E = Blasen 5, Quinte G = Blasen 6.",
                "**D-Akkord:** Grundton D = Ziehen 4, Quinte A = Ziehen 6, Terz F# = Ziehen 2 mit Halbton-Bending.",
            ]),
            ("tip", "Fang mit Grundtönen an: Spiel auf der Eins den Grundton jedes Akkords und halte ihn. Dann die "
                    "Quinte dazu, dann kurze Phrasen, die auf einem Akkordton enden."),
            ("app", "HarmoniChords erkennt Tonart und Akkorde des Lieds, schlägt die Mundharmonika vor und zeigt beim "
                    "Abspielen die Löcher zum aktuellen Akkord.", "home"),

            ("h2", "Mit Backing Tracks üben"),
            ("p", "Backing Tracks sind Aufnahmen ohne Soloinstrument, gemacht zum Mitspielen. Zu einem "
                  "„Blues Backing Track in A“ passt eine D-Harp (2. Position)."),
            ("ul", [
                "Bei 70–80 BPM anfangen, dann hörst du die Akkordwechsel kommen.",
                "Einen Teil in Schleife spielen, etwa die vier Takte, in denen es zur IV und zurück geht.",
                "Beim 12-Takt-Blues laut mitzählen, bis du die Wechsel ohne Zählen spürst.",
                "Dich aufnehmen und prüfen, ob die langen Töne auf Akkordtönen landen.",
            ]),
            ("img", "grid", "Akkordraster in HarmoniChords mit F7 und C7, der aktuelle Schlag gelb hervorgehoben",
             "Das Akkordraster läuft mit der Musik und zeigt den nächsten Akkord."),
            ("p", "In HarmoniChords öffnest du die Datei eines Backing Tracks, bremst sie auf 50 % ohne Tonhöhenänderung "
                  "und spielst einzelne Takte in Schleife. Tonleitern, Positionen und Akkordtöne für jede Tonart stehen "
                  "auf der Schwesterseite [Harmonica Cheatsheet](cheatsheet:/)."),

            ("h2", "Mundharmonika in der Bluesband"),
            ("ul", [
                "**Platz lassen.** Spiel zwischen den Gesangszeilen, nicht darüber. Kurze Fills am Zeilenende passen "
                "besser als Dauerspiel.",
                "**Lautstärke.** Am Mikrofon die Hände um Harp und Mikro schließen und den Abstand gleich halten. "
                "Ohne Verstärker so stehen, dass du dich hörst, ohne zu pressen.",
                "**Soli absprechen.** Spiel dein Solo und nimm dich danach für Gitarre oder Keys zurück.",
                "**Harps in Reihenfolge.** Schreib zu jedem Lied auf der Setliste Tonart und Harp und leg die "
                "Mundharmonikas in dieser Reihenfolge hin.",
                "**Rhythmus.** Ziehakkorde auf den Löchern 1–4 im Takt des Schlagzeugs geben einer Bluesband Schub.",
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
