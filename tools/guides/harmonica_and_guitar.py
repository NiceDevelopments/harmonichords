# -*- coding: utf-8 -*-
# Anleitung: Mundharmonika und Gitarre gleichzeitig (Halter, erste Harp, Koordination, Löcher je Akkord).
# Löcher nachgerechnet (C-Harp, Richter): Blasen 1-10 C E G C E G C E G C, Ziehen D G B D F A B D F A.
# 2. Position, Lied in G: G = Ziehen 1-4 (D G B D) / 2-4 (G B D), G7 = Ziehen 2-5 (G B D F),
# C = Blasen 1-4 (C E G C) / 4-6 (C E G), D: Ziehen 4-6 = D F A = d-MOLL (kein D-Dur auf der Harp ohne Bending);
# saubere Quinte D+A = Ziehen 4 + Ziehen 6, Oktave D = Ziehen 1 + Ziehen 4, F# = Ziehen 2 einen Halbton gebendet.

G = {
    "order": 2,
    "related": ["harmonica_guitar_key_chart", "capo_chart"],
    "en": {
        "slug": "harmonica-and-guitar-at-the-same-time",
        "nav": "Harmonica and guitar",
        "title": "How to Play Harmonica and Guitar at the Same Time",
        "desc": "How to play harmonica and guitar at the same time: neck holder setup, which harmonica to buy first, practice steps and the holes for each chord.",
        "h1": "How to play harmonica and guitar at the same time",
        "lead": "Put a C harmonica in a neck holder and play a song in G on the guitar. Start with long notes on the chord changes: draw 2–4 over G, blow 4–6 over C.",
        "body": [
            ("h2", "Equipment"),
            ("ul", [
                "A guitar and a **10-hole diatonic harmonica** in C (reasons below).",
                "A **harmonica holder** (neck rack): a wire frame that rests on your shoulders and holds the harmonica in front of your mouth.",
                "A few three-chord songs in G. This key fits the C harmonica.",
            ]),

            ("h2", "Adjusting the harmonica holder"),
            ("p", "A badly adjusted holder strains your neck, the harmonica slips and you miss holes. Set it up before you play."),
            ("ol", [
                "**Hole 1 to the left.** Clamp the harmonica with the low notes on your left and the hole numbers facing up.",
                "**Height:** sit or stand as you will play. The harmonica is at lip height with your head straight.",
                "**Distance:** the harmonica touches your lips when your mouth is relaxed. Too far and you lean forward; too close and it presses against your teeth.",
                "**Tilt:** raise the back of the harmonica slightly, as you would hold it in your hands. Your lips then seal the holes more easily.",
                "**Tighten everything.** The harmonica must not wobble. Your head moves left and right to change holes; the harmonica stays still.",
            ]),
            ("p", "When buying a holder: the clamp should take a standard 10-hole harmonica without force, the joints should lock instead of slowly sinking, and the frame should not press on your collarbone. Spring clamps are quicker to change, screw clamps hold more firmly. Chromatic harmonicas usually need a larger holder."),
            ("tip", "Mark the right height on the frame with tape. After changing harmonicas between songs, the holder is back in position faster."),

            ("h2", "First harmonica for guitar players: C or G"),
            ("p", "Start with **C**. Most lessons and tab books use it, its range is in the middle, and bending (lowering a note by changing the mouth shape) is comfortable. With a guitar it fits songs in **G** in 2nd position (cross harp). 2nd position means the harmonica is a fourth above the song's key. It is the usual setup for blues, rock and folk with guitar."),
            ("p", "A **G harmonica** is a good second one. It sounds lower and fits songs in **D** in 2nd position. Next are usually A (songs in E) and D (songs in A). All keys: [harmonica guitar key chart](guide:harmonica_guitar_key_chart)."),

            ("h2", "Harmonica holes for G, C and D"),
            ("p", "Most beginner songs in G use three chords: **G**, **C** and **D** (as numbers: 1, 4 and 5). A C harmonica has these notes: blow 1–10 C E G C E G C E G C, draw 1–10 D G B D F A B D F A. That gives these chords:"),
            ("table", ["Chord (song in G)", "C harmonica holes", "Notes", "Remarks"], [
                ["G (1)", "draw 1–4 or draw 2–4", "D G B D / G B D", "Full G major chord. Draw 2–5 adds F: G^7^ for blues."],
                ["C (4)", "blow 1–4 or blow 4–6", "C E G C / C E G", "Full C major chord."],
                ["D (5)", "draw 4 + draw 6, or draw 1 + draw 4", "D A / D D", "Fifth or octave without the third: fits D cleanly."],
                ["D (5), bluesy", "draw 4–6", "D F A", "That's D minor. Against the guitar's F# it rubs; in blues this clash is common, in folk it sounds wrong."],
                ["Em (6m)", "blow 2–3, then draw 3", "E G, B", "Part of the chord; play it as a short melody."],
            ]),
            ("p", "A C harmonica has no full D major chord without bending, because F# is missing. F# is draw 2 bent down a half step, a technique for later. Until then, play draw 4 alone or the fifth draw 4 + draw 6 (block hole 5 with your tongue), and the guitar supplies the third."),
            ("img", "harp-card", "HarmoniChords harmonica chart for an F7 chord on an F harmonica, with blow and draw holes and chord tones in color", "Harmonica chart in HarmoniChords: the holes that fit the chord, with root, third and fifth in color."),

            ("h2", "Practice steps for coordination"),
            ("p", "Learn the two instruments in this order. Move to the next step only when the current one is easy."),
            ("h3", "Step 1: Harmonica in the holder, no guitar"),
            ("p", "Play without hands: long notes on draw 2, blow 4, draw 4. Find the holes by moving your head. Then breathe a slow pattern: four beats draw 2–4, four beats blow 4–6. Continue when this works without looking."),
            ("h3", "Step 2: Two chords, harmonica on each change"),
            ("p", "Strum G and C slowly, one strum per bar. On beat one of each new chord, play and hold the matching harmonica chord: G = draw 2–4, C = blow 4–6. The guitar keeps time, the harmonica follows. Count out loud if it helps."),
            ("h3", "Step 3: Three chords and a steady strum"),
            ("p", "Add D (draw 4 + draw 6, or draw 4 alone) and strum steadily, for example one down stroke per beat. A 12-bar blues in G works well: four bars G, two bars C, two bars G, one bar D, one bar C, two bars G. On the harmonica, stay with long notes and simple rhythm, for example a breathed *train rhythm* on draw 2–4 and blow 4–6 over G."),
            ("h3", "Step 4: Fills between the vocal lines"),
            ("p", "You cannot sing and play harmonica at the same moment. The harmonica fills the gaps: two or three notes at the end of each vocal line. Start with draw 2 → draw 3 → draw 4 over G and blow 4 → blow 5 → blow 6 over C. Keep strumming during the fill, at least once per beat."),
            ("app", "HarmoniChords shows the matching harmonica holes for each chord while the song plays, and can also show guitar chord diagrams ([guitar page](page:guitar)).", "guitar"),
            ("img", "guitar-card", "HarmoniChords guitar chord charts for F7 and C7 with finger numbers", "The same chords as guitar diagrams with finger numbers, switchable in the app."),

            ("h2", "Songs for beginners"),
            ("p", "Look for songs with these properties:"),
            ("ul", [
                "**Three chords in G** (G, C, D): many folk, country and early rock songs. C harmonica in 2nd position.",
                "**12-bar blues in G, A or E**: harmonica in C, D or A. The fixed form makes fills easy to plan.",
                "**Two-chord vamps** such as G – C repeated: good for step 2.",
                "**Slow songs**: more time between changes to find the holes.",
            ]),
            ("p", "Songs in E minor or A minor need 3rd position (D harmonica for Em, G harmonica for Am). Try them after the basics."),

            ("h2", "Choosing the harmonica when using a capo"),
            ("p", "With a capo, the harmonica must match the **sounding** key, not the chord shapes. G shapes with the capo on fret 2 sound in A, so you need a D harmonica instead of C. Calculator and table: [harmonica guitar key chart](guide:harmonica_guitar_key_chart)."),

            ("faq", [
                ("Is it hard to play harmonica and guitar at the same time?", "It takes practice. Go step by step: harmonica in the holder first, then simple strumming, then fills between vocal lines."),
                ("Which harmonica should a guitar player buy first?", "A C harmonica. It fits songs in G in 2nd position, and most lessons use it."),
                ("Does a harmonica holder fit any harmonica?", "Most holders fit standard 10-hole diatonic harmonicas. Chromatic or very wide harmonicas usually need a special holder."),
                ("Can you sing and play harmonica at the same time?", "Not at the same moment. You alternate: sing a line, play a short fill, sing the next line."),
                ("Why does my D chord sound wrong on the harmonica?", "Draw 4–6 is D minor. Over D major, play draw 4 alone or draw 4 and draw 6 together."),
            ]),
        ],
    },
    "de": {
        "slug": "mundharmonika-und-gitarre-gleichzeitig",
        "nav": "Mundharmonika und Gitarre",
        "title": "Mundharmonika und Gitarre gleichzeitig spielen",
        "desc": "Mundharmonika und Gitarre gleichzeitig spielen: Halter einstellen, erste Mundharmonika wählen, Übungsstufen und passende Löcher je Akkord.",
        "h1": "Mundharmonika und Gitarre gleichzeitig spielen",
        "lead": "Steck eine C-Mundharmonika in einen Halter und spiel ein Lied in G auf der Gitarre. Fang mit langen Tönen auf den Akkordwechseln an: Ziehen 2–4 über G, Blasen 4–6 über C.",
        "body": [
            ("h2", "Ausrüstung"),
            ("ul", [
                "Eine Gitarre und eine **diatonische 10-Loch-Mundharmonika** in C (Gründe unten).",
                "Einen **Mundharmonika-Halter** („Rack“): ein Drahtbügel, der auf den Schultern liegt und die Mundharmonika vor dem Mund hält.",
                "Ein paar Lieder mit drei Akkorden in G. Diese Tonart passt zur C-Mundharmonika.",
            ]),

            ("h2", "Mundharmonika-Halter einstellen"),
            ("p", "Bei einem schlecht eingestellten Halter verspannt der Nacken, die Mundharmonika rutscht und du triffst die Löcher nicht. Stell ihn vor dem Spielen ein."),
            ("ol", [
                "**Loch 1 nach links.** Klemm die Mundharmonika so ein, dass die tiefen Töne links liegen und die Lochnummern nach oben zeigen.",
                "**Höhe:** Sitz oder steh wie beim Spielen. Die Mundharmonika ist bei gerader Kopfhaltung auf Lippenhöhe.",
                "**Abstand:** Die Mundharmonika berührt die Lippen, wenn der Mund locker ist. Zu weit weg, und du lehnst dich vor; zu nah, und sie drückt gegen die Zähne.",
                "**Neigung:** Die Rückseite leicht anheben, wie beim Halten in der Hand. Dann dichten die Lippen die Löcher leichter ab.",
                "**Alles fest anziehen.** Die Mundharmonika darf nicht wackeln. Der Kopf wandert nach links und rechts, das Instrument bleibt stehen.",
            ]),
            ("p", "Beim Kauf: Die Klemme nimmt eine normale 10-Loch-Mundharmonika ohne Gewalt auf, die Gelenke rasten fest ein statt langsam abzusinken, und der Bügel drückt nicht aufs Schlüsselbein. Federklemmen sind schneller gewechselt, Schraubklemmen halten fester. Chromatische Mundharmonikas brauchen meist einen größeren Halter."),
            ("tip", "Markier die richtige Höhe mit Klebeband am Bügel. Nach einem Wechsel der Mundharmonika ist der Halter dann schneller wieder eingestellt."),

            ("h2", "Erste Mundharmonika für Gitarristen: C oder G"),
            ("p", "Fang mit **C** an. Die meisten Lehrbücher und Tabs sind dafür geschrieben, sie liegt in der mittleren Lage, und das Bending (Töne durch die Mundform nach unten ziehen) geht gut. Zur Gitarre passt sie zu Liedern in **G** in der 2. Position (Cross Harp). 2. Position heißt: Die Mundharmonika steht eine Quarte über der Tonart des Liedes. So spielt man meist Blues, Rock und Folk mit Gitarre."),
            ("p", "Eine **G-Mundharmonika** ist eine gute zweite. Sie klingt tiefer und passt in der 2. Position zu Liedern in **D**. Danach kommen meist A (Lieder in E) und D (Lieder in A). Alle Tonarten: [Mundharmonika-Tonart-Tabelle](guide:harmonica_guitar_key_chart)."),

            ("h2", "Löcher auf der Mundharmonika für G, C und D"),
            ("p", "Die meisten Anfängerlieder in G haben drei Akkorde: **G**, **C** und **D** (als Stufen: 1, 4 und 5). Die C-Mundharmonika hat diese Töne: Blasen 1–10 C E G C E G C E G C, Ziehen 1–10 D G B D F A B D F A (international geschrieben, B ist das deutsche H). Daraus ergeben sich diese Akkorde:"),
            ("table", ["Akkord (Lied in G)", "Löcher auf der C-Harp", "Töne", "Hinweis"], [
                ["G (1)", "Ziehen 1–4 oder Ziehen 2–4", "D G B D / G B D", "Voller G-Dur-Akkord. Ziehen 2–5 nimmt das F dazu: G^7^ für den Blues."],
                ["C (4)", "Blasen 1–4 oder Blasen 4–6", "C E G C / C E G", "Voller C-Dur-Akkord."],
                ["D (5)", "Ziehen 4 + Ziehen 6 oder Ziehen 1 + Ziehen 4", "D A / D D", "Quinte bzw. Oktave ohne Terz: passt sauber zu D."],
                ["D (5), bluesig", "Ziehen 4–6", "D F A", "Das ist d-Moll. Gegen das F# der Gitarre reibt es; im Blues ist diese Reibung üblich, im Folk klingt es falsch."],
                ["Em (6m)", "Blasen 2–3, dann Ziehen 3", "E G, B", "Teil des Akkords; als kleine Melodie spielen."],
            ]),
            ("p", "Einen vollen D-Dur-Akkord hat die C-Mundharmonika ohne Bending nicht, weil das F# fehlt. Es liegt auf Ziehen 2, einen Halbton nach unten gebendet; das kommt später. Bis dahin spielst du über D nur Ziehen 4 oder die Quinte Ziehen 4 + Ziehen 6 (Loch 5 mit der Zunge abdecken), die Terz kommt von der Gitarre."),
            ("img", "harp-card", "HarmoniChords-Karte für den Akkord F7 auf einer F-Mundharmonika mit Blas- und Ziehlöchern und farbigen Akkordtönen", "Mundharmonika-Karte in HarmoniChords: die Löcher, die zum Akkord passen, mit Grundton, Terz und Quinte in Farbe."),

            ("h2", "Koordination in vier Übungsstufen"),
            ("p", "Lern die beiden Instrumente in dieser Reihenfolge. Geh erst weiter, wenn die aktuelle Stufe leicht geht."),
            ("h3", "Stufe 1: Mundharmonika im Halter, ohne Gitarre"),
            ("p", "Spiel ohne Hände: lange Töne auf Ziehen 2, Blasen 4, Ziehen 4. Finde die Löcher nur mit dem Kopf. Dann atme ein langsames Muster: vier Schläge Ziehen 2–4, vier Schläge Blasen 4–6. Weiter geht es, wenn das ohne Hinschauen klappt."),
            ("h3", "Stufe 2: Zwei Akkorde, Mundharmonika auf jedem Wechsel"),
            ("p", "Schlag G und C langsam an, einmal pro Takt. Auf der Eins jedes neuen Akkords spielst und hältst du den passenden Mundharmonika-Akkord: G = Ziehen 2–4, C = Blasen 4–6. Die Gitarre gibt den Takt vor, die Mundharmonika folgt. Zähl laut mit, wenn es hilft."),
            ("h3", "Stufe 3: Drei Akkorde und gleichmäßiger Anschlag"),
            ("p", "Nimm D dazu (Ziehen 4 + Ziehen 6 oder nur Ziehen 4) und schlag gleichmäßig an, zum Beispiel ein Abschlag pro Schlag. Gut geeignet ist ein 12-Takt-Blues in G: vier Takte G, zwei Takte C, zwei Takte G, ein Takt D, ein Takt C, zwei Takte G. Auf der Mundharmonika bleibst du bei langen Tönen und einfachem Rhythmus, etwa einem geatmeten *Eisenbahn-Rhythmus* auf Ziehen 2–4 und Blasen 4–6 über G."),
            ("h3", "Stufe 4: Einwürfe zwischen den Gesangszeilen"),
            ("p", "Singen und Mundharmonika gleichzeitig geht nicht. Die Mundharmonika füllt die Lücken: zwei, drei Töne am Ende jeder Gesangszeile. Fang mit Ziehen 2 → Ziehen 3 → Ziehen 4 über G an und Blasen 4 → Blasen 5 → Blasen 6 über C. Die Gitarre läuft dabei weiter, mindestens ein Anschlag pro Schlag."),
            ("app", "HarmoniChords zeigt beim Abspielen des Songs zu jedem Akkord die passenden Löcher und auf Wunsch die Gitarren-Griffbilder ([Gitarren-Seite](page:guitar)).", "guitar"),
            ("img", "guitar-card", "HarmoniChords-Griffbilder für F7 und C7 mit Fingernummern", "Dieselben Akkorde als Gitarren-Griffbilder mit Fingernummern, in der App umschaltbar."),

            ("h2", "Lieder für den Anfang"),
            ("p", "Such dir Stücke mit diesen Eigenschaften:"),
            ("ul", [
                "**Drei Akkorde in G** (G, C, D): viele Volkslieder, Country- und frühe Rock-Stücke. C-Mundharmonika in der 2. Position.",
                "**12-Takt-Blues in G, A oder E**: Mundharmonika in C, D oder A. Die feste Form macht die Einwürfe planbar.",
                "**Zwei-Akkord-Schleifen** wie G – C im Wechsel: gut für Stufe 2.",
                "**Langsame Lieder**: mehr Zeit zwischen den Wechseln, um die Löcher zu finden.",
            ]),
            ("p", "Lieder in e-Moll oder a-Moll brauchen die 3. Position (D-Mundharmonika für Em, G-Mundharmonika für Am). Nimm sie dir nach den Grundlagen vor."),

            ("h2", "Mundharmonika wählen beim Spielen mit Kapodaster"),
            ("p", "Mit Kapodaster muss die Mundharmonika zur **klingenden** Tonart passen, nicht zur Griffform. G-Griffe mit Kapo im 2. Bund klingen in A, du brauchst dann eine D-Mundharmonika statt einer C. Rechner und Tabelle: [Mundharmonika-Tonart-Tabelle](guide:harmonica_guitar_key_chart)."),

            ("faq", [
                ("Ist es schwer, Mundharmonika und Gitarre gleichzeitig zu spielen?", "Es braucht Übung. Geh in Stufen vor: erst die Mundharmonika im Halter, dann einfache Begleitung, dann Einwürfe zwischen den Gesangszeilen."),
                ("Welche Mundharmonika sollte ein Gitarrist zuerst kaufen?", "Eine C-Mundharmonika. Sie passt in der 2. Position zu Liedern in G, und die meisten Lehrbücher nutzen sie."),
                ("Passt jeder Mundharmonika-Halter an jede Mundharmonika?", "Die meisten Halter passen für normale diatonische 10-Loch-Mundharmonikas. Chromatische oder sehr breite Modelle brauchen meist einen eigenen Halter."),
                ("Kann man gleichzeitig singen und Mundharmonika spielen?", "Nicht im selben Moment. Du wechselst ab: eine Zeile singen, einen kurzen Einwurf spielen, die nächste Zeile singen."),
                ("Warum klingt mein D-Akkord auf der Mundharmonika schief?", "Ziehen 4–6 ist d-Moll. Über D-Dur spielst du nur Ziehen 4 oder Ziehen 4 und Ziehen 6 zusammen."),
            ]),
        ],
    },
}
