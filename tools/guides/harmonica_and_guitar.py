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
        "desc": "How to play harmonica and guitar at the same time: set up a neck holder, pick your first harmonica, build coordination and find the holes for each chord.",
        "h1": "How to play harmonica and guitar at the same time",
        "lead": "Put a C harmonica in a neck holder, play a song in G on the guitar, and start with long notes on the chord changes: draw 2–4 over G, blow 4–6 over C. Learn the harmonica in the rack first, then add simple strumming, then short harmonica fills between the vocal lines.",
        "body": [
            ("h2", "What you need"),
            ("ul", [
                "A guitar and a **10-hole diatonic harmonica**. Start with C (reasons below).",
                "A **harmonica holder** (neck rack): a wire or metal frame that rests on your shoulders and holds the harmonica in front of your mouth.",
                "A few songs with three chords in G. That is the easiest key for this combination.",
            ]),

            ("h2", "Setting up the harmonica holder"),
            ("p", "A badly adjusted holder makes everything harder: you strain your neck, the harmonica slips, and you hit the wrong holes. Take five minutes for this before you play."),
            ("ol", [
                "**Hole 1 to your left.** Clamp the harmonica so the low notes are on your left and the hole numbers face up.",
                "**Height:** stand or sit as you'll play and set the harmonica at lip height with your head straight. You shouldn't have to bend down or stretch your chin.",
                "**Distance:** the harmonica should touch your lips with the mouth relaxed. Too far away and you lean forward; too close and it pushes against your teeth.",
                "**Tilt:** raise the back of the harmonica slightly, the way you'd hold it in your hands. Then your lips seal the holes more easily.",
                "**Tighten everything.** Wing nuts and joints must hold firmly; the harmonica must not wobble when you move your head. Your head moves left and right to change holes, the harmonica stays still.",
            ]),
            ("p", "What to look for when buying: the clamp should fit a standard 10-hole harmonica without forcing it, the joints should lock instead of slowly sinking, and the frame shouldn't press on your collarbone. Spring clamps are quick to change, screw clamps hold more firmly. Chromatic harmonicas usually need a different, larger holder."),
            ("tip", "Mark a good height on the frame with a bit of tape. When you change harmonicas between songs, the holder is back in position much faster."),

            ("h2", "Which harmonica first: C or G?"),
            ("p", "**C** is the best first harmonica. Most lessons and tab books use it, its range is in the middle (not too shrill, not too muddy), and bending is comfortable. With a guitar it fits songs in **G**, one of the easiest guitar keys, in 2nd position (cross harp). Second position means the harmonica is a fourth above the song key; it's the standard sound for blues, rock and folk with guitar."),
            ("p", "A **G harmonica** is a good second one: it sounds lower and softer and fits songs in **D** in 2nd position. After that, A (for songs in E) and D (for songs in A) are the usual next steps. A full chart of all keys is in the [harmonica guitar key chart](guide:harmonica_guitar_key_chart)."),

            ("h2", "Which holes fit which chord"),
            ("p", "Most beginner songs in G use three chords: **G**, **C** and **D** (in numbers: 1, 4 and 5). On a C harmonica the notes are: blow 1–10 C E G C E G C E G C, draw 1–10 D G B D F A B D F A. That gives you these chord sounds:"),
            ("table", ["Chord (song in G)", "C harmonica holes", "Notes", "Remarks"], [
                ["G (1)", "draw 1–4 or draw 2–4", "D G B D / G B D", "Full G major chord. Draw 2–5 adds F: G^7^ for blues."],
                ["C (4)", "blow 1–4 or blow 4–6", "C E G C / C E G", "Full C major chord."],
                ["D (5)", "draw 4 + draw 6, or draw 1 + draw 4", "D A / D D", "Fifth or octave without the third: fits D cleanly."],
                ["D (5), bluesy", "draw 4–6", "D F A", "That's D minor. Against the guitar's F# it rubs; in blues that grit is common, in folk it sounds wrong."],
                ["Em (6m)", "blow 2–3, then draw 3", "E G, B", "Part of the chord; play it as a short melody."],
            ]),
            ("p", "You can't play a full D major chord on a C harmonica without bending: the F# is missing. It's on draw 2 bent down a half step, which is a skill for later. Until then, use draw 4 alone, the fifth draw 4 + draw 6 (block hole 5 with your tongue), or simply play draw 4 and let the guitar supply the third."),
            ("img", "harp-card", "HarmoniChords harmonica chart for an F7 chord on an F harmonica, with blow and draw holes and chord tones in color", "A harmonica chart in HarmoniChords: every hole that fits the chord, root, third and fifth in color."),

            ("h2", "Coordination in four steps"),
            ("p", "Playing two instruments at once is a matter of order. Each step should feel easy before you start the next."),
            ("h3", "Step 1: Harmonica in the holder, no guitar"),
            ("p", "Put the harmonica in the holder and play without your hands: long notes on draw 2, blow 4, draw 4. Practice finding holes by moving your head. Then breathe a slow pattern: four beats draw 2–4, four beats blow 4–6. If you can do that without looking or thinking, move on."),
            ("h3", "Step 2: Simple guitar, harmonica on every change"),
            ("p", "Strum G and C slowly, one strum per bar. Every time the chord changes, play the matching harmonica chord on beat one and hold it: G = draw 2–4, C = blow 4–6. The guitar is the clock, the harmonica follows. Count out loud if it helps."),
            ("h3", "Step 3: Three chords and a steady strum"),
            ("p", "Add D (draw 4 + draw 6, or just draw 4) and a steady strum, for example down strokes on every beat. A 12-bar blues in G is ideal: four bars G, two bars C, two bars G, one bar D, one bar C, two bars G. Keep the harmonica on long notes and simple rhythm (a breathed *train rhythm* on draw 2–4 and blow 4–6 over G works well)."),
            ("h3", "Step 4: Fills between the vocal lines"),
            ("p", "You can't sing and play harmonica at the same moment, so the harmonica fills the gaps: a two- or three-note phrase at the end of each vocal line, then back to singing. Start with draw 2 → draw 3 → draw 4 over G and blow 4 → blow 5 → blow 6 over C. Keep strumming while you play the fill, even if it's just one strum per beat."),
            ("app", "HarmoniChords shows the matching holes for every chord while you play along with the song, so you don't have to work them out chord by chord; it can show guitar chord charts as well ([guitar page](page:guitar)).", "guitar"),
            ("img", "guitar-card", "HarmoniChords guitar chord charts for F7 and C7 with finger numbers", "The same chords as guitar charts with finger numbers, switchable in the app."),

            ("h2", "Easy songs to start with"),
            ("p", "You don't need a song list to start. Look for songs with these properties:"),
            ("ul", [
                "**Three chords in G** (G, C, D): many folk, country and early rock songs. C harmonica in 2nd position.",
                "**12-bar blues in G, A or E**: harmonica in C, D or A. The fixed form helps you plan the fills.",
                "**Two-chord vamps** like G – C over and over: perfect for step 2.",
                "**Slow songs**: more time between changes means more time to find the holes.",
            ]),
            ("p", "Songs in E minor or A minor work too, but they need 3rd position (a D harmonica for Em, a G harmonica for Am). Leave those for when the basics feel easy."),

            ("h2", "Capo and harmonica choice"),
            ("p", "If you use a capo, the harmonica has to match the **sounding** key, not the chord shapes. G shapes with the capo on fret 2 sound in A, so you need a D harmonica instead of a C. The [harmonica guitar key chart](guide:harmonica_guitar_key_chart) has a calculator and a table for this."),

            ("faq", [
                ("Is it hard to play harmonica and guitar at the same time?", "It takes practice, but it's easier than it looks if you go step by step: harmonica in the holder first, then simple strumming, then fills between vocal lines."),
                ("Which harmonica should a guitar player buy first?", "A C harmonica. It fits songs in G in 2nd position, and most lessons use it."),
                ("Does a harmonica holder fit any harmonica?", "Most holders fit standard 10-hole diatonic harmonicas. Chromatic or very wide harmonicas usually need a special holder."),
                ("Can you sing and play harmonica at the same time?", "Not at the same moment. You alternate: sing a line, play a short harmonica fill, sing the next line."),
                ("Why does my D chord sound wrong on the harmonica?", "Draw 4–6 is D minor. Over a D major chord, play draw 4 alone or draw 4 and draw 6 together."),
            ]),
        ],
    },
    "de": {
        "slug": "mundharmonika-und-gitarre-gleichzeitig",
        "nav": "Mundharmonika und Gitarre",
        "title": "Mundharmonika und Gitarre gleichzeitig spielen – so geht's",
        "desc": "Mundharmonika und Gitarre gleichzeitig spielen: Halter einstellen, erste Mundharmonika wählen, Koordination in Stufen und passende Löcher je Akkord.",
        "h1": "Mundharmonika und Gitarre gleichzeitig spielen",
        "lead": "Steck eine C-Mundharmonika in einen Halter, spiel ein Lied in G auf der Gitarre und fang mit langen Tönen auf den Akkordwechseln an: Ziehen 2–4 über G, Blasen 4–6 über C. Übe zuerst die Mundharmonika im Halter allein, dann mit einfacher Begleitung, dann kurze Einwürfe zwischen den Gesangszeilen.",
        "body": [
            ("h2", "Was du brauchst"),
            ("ul", [
                "Eine Gitarre und eine **diatonische 10-Loch-Mundharmonika**. Fang mit C an (warum, steht unten).",
                "Einen **Mundharmonika-Halter** (auch „Rack“ genannt): ein Drahtbügel oder Metallrahmen, der auf den Schultern liegt und die Mundharmonika vor dem Mund hält.",
                "Ein paar Lieder mit drei Akkorden in G. Das ist für diese Kombination die bequemste Tonart.",
            ]),

            ("h2", "Den Mundharmonika-Halter richtig einstellen"),
            ("p", "Ein schlecht eingestellter Halter macht alles schwerer: Der Nacken verspannt, die Mundharmonika rutscht weg, du triffst die falschen Löcher. Nimm dir vor dem ersten Spielen fünf Minuten Zeit."),
            ("ol", [
                "**Loch 1 nach links.** Klemm die Mundharmonika so ein, dass die tiefen Töne links liegen und die Lochnummern nach oben zeigen.",
                "**Höhe:** Steh oder sitz so, wie du spielen wirst, und stell die Mundharmonika bei gerader Kopfhaltung auf Lippenhöhe. Du solltest dich weder bücken noch das Kinn recken müssen.",
                "**Abstand:** Die Mundharmonika berührt die Lippen, während der Mund locker ist. Zu weit weg, und du lehnst dich vor; zu nah, und sie drückt gegen die Zähne.",
                "**Neigung:** Die Rückseite leicht anheben, so wie du die Mundharmonika in der Hand halten würdest. Dann dichten die Lippen die Löcher leichter ab.",
                "**Alles fest anziehen.** Flügelschrauben und Gelenke müssen halten, die Mundharmonika darf beim Kopfbewegen nicht wackeln. Der Kopf wandert nach links und rechts, das Instrument bleibt stehen.",
            ]),
            ("p", "Worauf du beim Kauf achten solltest: Die Klemme nimmt eine normale 10-Loch-Mundharmonika ohne Gewalt auf, die Gelenke rasten fest ein statt langsam abzusinken, und der Bügel drückt nicht aufs Schlüsselbein. Federklemmen sind schnell gewechselt, Schraubklemmen halten fester. Chromatische Mundharmonikas brauchen meist einen anderen, größeren Halter."),
            ("tip", "Markier dir eine gute Höhe mit einem Stück Klebeband am Bügel. Wenn du zwischen den Liedern die Mundharmonika wechselst, ist der Halter so viel schneller wieder richtig eingestellt."),

            ("h2", "Welche Mundharmonika zuerst: C oder G?"),
            ("p", "**C** ist die beste erste Mundharmonika. Die meisten Lehrbücher und Tabs sind dafür geschrieben, sie liegt in der mittleren Lage (nicht zu schrill, nicht zu dumpf), und das Bending (Töne durch die Mundform nach unten ziehen) geht gut. Zur Gitarre passt sie zu Liedern in **G**, einer der einfachsten Gitarrentonarten – in der 2. Position (Cross Harp). 2. Position heißt: Die Mundharmonika steht eine Quarte über der Tonart des Liedes. Das ist der typische Klang für Blues, Rock und Folk mit Gitarre."),
            ("p", "Eine **G-Mundharmonika** ist eine gute zweite: Sie klingt tiefer und weicher und passt in der 2. Position zu Liedern in **D**. Danach kommen meist A (für Lieder in E) und D (für Lieder in A). Alle Tonarten stehen in der [Mundharmonika-Tonart-Tabelle](guide:harmonica_guitar_key_chart)."),

            ("h2", "Welche Löcher zu welchem Akkord passen"),
            ("p", "Die meisten Anfängerlieder in G kommen mit drei Akkorden aus: **G**, **C** und **D** (als Stufen: 1, 4 und 5). Auf einer C-Mundharmonika liegen die Töne so: Blasen 1–10 C E G C E G C E G C, Ziehen 1–10 D G B D F A B D F A (international geschrieben, das B ist das deutsche H). Daraus ergeben sich diese Akkordklänge:"),
            ("table", ["Akkord (Lied in G)", "Löcher auf der C-Harp", "Töne", "Hinweis"], [
                ["G (1)", "Ziehen 1–4 oder Ziehen 2–4", "D G B D / G B D", "Voller G-Dur-Akkord. Ziehen 2–5 nimmt das F dazu: G^7^ für den Blues."],
                ["C (4)", "Blasen 1–4 oder Blasen 4–6", "C E G C / C E G", "Voller C-Dur-Akkord."],
                ["D (5)", "Ziehen 4 + Ziehen 6 oder Ziehen 1 + Ziehen 4", "D A / D D", "Quinte bzw. Oktave ohne Terz: passt sauber zu D."],
                ["D (5), bluesig", "Ziehen 4–6", "D F A", "Das ist d-Moll. Gegen das F# der Gitarre reibt es; im Blues ist das gewollter Dreck, im Folk klingt es falsch."],
                ["Em (6m)", "Blasen 2–3, dann Ziehen 3", "E G, B", "Teil des Akkords; als kleine Melodie spielen."],
            ]),
            ("p", "Einen vollen D-Dur-Akkord gibt es auf der C-Mundharmonika ohne Bending nicht: Das F# fehlt. Es liegt auf Ziehen 2, einen Halbton nach unten gebendet – das ist etwas für später. Bis dahin nimmst du über D nur Ziehen 4, die Quinte Ziehen 4 + Ziehen 6 (Loch 5 mit der Zunge abdecken) oder spielst einfach Ziehen 4 und lässt die Terz der Gitarre."),
            ("img", "harp-card", "HarmoniChords-Karte für den Akkord F7 auf einer F-Mundharmonika mit Blas- und Ziehlöchern und farbigen Akkordtönen", "Eine Mundharmonika-Karte in HarmoniChords: jedes Loch, das zum Akkord passt, Grundton, Terz und Quinte in Farbe."),

            ("h2", "Koordination in vier Stufen"),
            ("p", "Zwei Instrumente gleichzeitig sind vor allem eine Frage der Reihenfolge. Jede Stufe sollte sich leicht anfühlen, bevor du die nächste anfängst."),
            ("h3", "Stufe 1: Mundharmonika im Halter, ohne Gitarre"),
            ("p", "Steck die Mundharmonika in den Halter und spiel ohne Hände: lange Töne auf Ziehen 2, Blasen 4, Ziehen 4. Übe, die Löcher nur mit dem Kopf zu finden. Dann atme ein langsames Muster: vier Schläge Ziehen 2–4, vier Schläge Blasen 4–6. Klappt das ohne Hinschauen und Nachdenken, geht es weiter."),
            ("h3", "Stufe 2: Einfache Gitarre, Mundharmonika auf jedem Wechsel"),
            ("p", "Schlag G und C langsam an, einmal pro Takt. Bei jedem Akkordwechsel spielst du auf der Eins den passenden Mundharmonika-Akkord und hältst ihn: G = Ziehen 2–4, C = Blasen 4–6. Die Gitarre gibt den Takt vor, die Mundharmonika folgt. Zähl laut mit, wenn es hilft."),
            ("h3", "Stufe 3: Drei Akkorde und gleichmäßiger Anschlag"),
            ("p", "Nimm D dazu (Ziehen 4 + Ziehen 6 oder nur Ziehen 4) und schlag gleichmäßig an, zum Beispiel ein Abschlag pro Schlag. Ideal ist ein 12-Takt-Blues in G: vier Takte G, zwei Takte C, zwei Takte G, ein Takt D, ein Takt C, zwei Takte G. Bleib auf der Mundharmonika bei langen Tönen und einfachem Rhythmus – ein geatmeter *Eisenbahn-Rhythmus* auf Ziehen 2–4 und Blasen 4–6 über G passt gut."),
            ("h3", "Stufe 4: Einwürfe zwischen den Gesangszeilen"),
            ("p", "Singen und Mundharmonika gleichzeitig geht nicht – die Mundharmonika füllt also die Lücken: zwei, drei Töne am Ende jeder Gesangszeile, dann wieder singen. Fang mit Ziehen 2 → Ziehen 3 → Ziehen 4 über G an und Blasen 4 → Blasen 5 → Blasen 6 über C. Die Gitarre läuft dabei weiter, notfalls mit einem Anschlag pro Schlag."),
            ("app", "HarmoniChords zeigt dir zu jedem Akkord die passenden Löcher, während du zum Song spielst – du musst sie nicht Akkord für Akkord heraussuchen; Gitarren-Griffbilder zeigt sie auf Wunsch ebenso ([Gitarren-Seite](page:guitar)).", "guitar"),
            ("img", "guitar-card", "HarmoniChords-Griffbilder für F7 und C7 mit Fingernummern", "Dieselben Akkorde als Gitarren-Griffbilder mit Fingernummern, in der App umschaltbar."),

            ("h2", "Einfache Lieder für Mundharmonika und Gitarre"),
            ("p", "Du brauchst keine Liederliste, um anzufangen. Such dir Stücke mit diesen Eigenschaften:"),
            ("ul", [
                "**Drei Akkorde in G** (G, C, D): viele Volkslieder, Country- und frühe Rock-Stücke. C-Mundharmonika in der 2. Position.",
                "**12-Takt-Blues in G, A oder E**: Mundharmonika in C, D oder A. Die feste Form hilft, die Einwürfe zu planen.",
                "**Zwei-Akkord-Schleifen** wie G – C immer wieder: perfekt für Stufe 2.",
                "**Langsame Lieder**: Mehr Zeit zwischen den Wechseln heißt mehr Zeit, die Löcher zu finden.",
            ]),
            ("p", "Lieder in e-Moll oder a-Moll gehen auch, brauchen aber die 3. Position (D-Mundharmonika für Em, G-Mundharmonika für Am). Heb dir die auf, bis die Grundlagen sitzen."),

            ("h2", "Kapodaster und die Wahl der Mundharmonika"),
            ("p", "Mit Kapodaster muss die Mundharmonika zur **klingenden** Tonart passen, nicht zur Griffform. G-Griffe mit Kapo im 2. Bund klingen in A – du brauchst dann eine D-Mundharmonika statt einer C. Rechner und Tabelle dafür findest du in der [Mundharmonika-Tonart-Tabelle](guide:harmonica_guitar_key_chart)."),

            ("faq", [
                ("Ist es schwer, Mundharmonika und Gitarre gleichzeitig zu spielen?", "Es braucht Übung, geht aber leichter als gedacht, wenn du in Stufen vorgehst: erst die Mundharmonika im Halter, dann einfache Begleitung, dann Einwürfe zwischen den Gesangszeilen."),
                ("Welche Mundharmonika sollte ein Gitarrist zuerst kaufen?", "Eine C-Mundharmonika. Sie passt in der 2. Position zu Liedern in G, und die meisten Lehrbücher nutzen sie."),
                ("Passt jeder Mundharmonika-Halter an jede Mundharmonika?", "Die meisten Halter passen für normale diatonische 10-Loch-Mundharmonikas. Chromatische oder sehr breite Modelle brauchen meist einen eigenen Halter."),
                ("Kann man gleichzeitig singen und Mundharmonika spielen?", "Nicht im selben Moment. Du wechselst ab: eine Zeile singen, einen kurzen Einwurf spielen, die nächste Zeile singen."),
                ("Warum klingt mein D-Akkord auf der Mundharmonika schief?", "Ziehen 4–6 ist d-Moll. Über D-Dur spielst du nur Ziehen 4 oder Ziehen 4 und Ziehen 6 zusammen."),
            ]),
        ],
    },
}
