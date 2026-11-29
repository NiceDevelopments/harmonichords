/* HarmoniChords – Live-Demo: 12-Takt-Blues in G auf der C-Mundharmonika (2. Position).
   Rein optisch, kein Ton. Raster wie in der App (jeder Schlag ein Kästchen, aktueller Schlag gelb),
   darunter die Lochtabelle der C-Richter-Mundharmonika mit Akkordtönen. Texte kommen aus data-Attributen. */
(function () {
  var root = document.getElementById("demo");
  if (!root) return;
  var NAMES = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"];
  var PC = {}; NAMES.forEach(function (n, i) { PC[n] = i; }); PC["Gb"] = 6; PC["C#"] = 1; PC["G#"] = 8;
  // C-Richter: Blasen, Ziehen, Ziehbendings, Blasbendings
  var BLOW = ["C", "E", "G", "C", "E", "G", "C", "E", "G", "C"];
  var DRAW = ["D", "G", "B", "D", "F", "A", "B", "D", "F", "A"];
  var DBEND = [["Db"], ["Gb", "F"], ["Bb", "A", "Ab"], ["Db"], [], ["Ab"], [], [], [], []];
  var BBEND = [[], [], [], [], [], [], [], ["Eb"], ["F#"], ["B", "Bb"]];
  var CH = { "G7": [7, [7, 11, 2, 5], 1], "C7": [0, [0, 4, 7, 10], 4], "D7": [2, [2, 6, 9, 0], 5] };
  var SONG = ["G7", "C7", "G7", "G7", "C7", "C7", "G7", "G7", "D7", "C7", "G7", "D7"];
  var NUM = { "G7": "1", "C7": "4", "D7": "5" };
  var d = root.dataset;
  var gridEl = root.querySelector(".grid"), titleEl = root.querySelector(".harp .title b");
  var tableEl = root.querySelector(".harp table"), btn = root.querySelector(".demo-ctrl button");
  var barEl = root.querySelector(".demo-ctrl .bar i"), modeBtns = root.querySelectorAll("[data-mode]");
  var beat = 0, timer = null, mode = "chords", total = SONG.length * 4;

  function label(ch) { return (mode === "numbers" ? NUM[ch] : ch.slice(0, -1)) + "<sup>7</sup>"; }
  function role(note, ch) {
    var c = CH[ch], i = c[1].indexOf(PC[note]);
    return i < 0 ? "" : ["r", "t", "f", "s"][i];
  }
  function cell(note, ch) {
    var r = role(note, ch);
    // Grundton wie in der App mit Ring
    return '<td class="' + r + '">' + (r === "r" ? '<span class="ring">' + note + "</span>" : note) + "</td>";
  }
  function stack(list, ch) {
    if (!list.length) return "<td style='border:0'></td>";
    return "<td>" + list.map(function (n) { var r = role(n, ch); return r ? "<span class='bn " + r + "'>" + n + "</span>" : n; }).join("<br>") + "</td>";
  }
  function harp(ch) {
    titleEl.innerHTML = label(ch);
    var rows = [];
    rows.push("<tr><td class='rowlabel'>" + d.bends + "</td>" + BBEND.map(function (l) { return stack(l, ch); }).join("") + "</tr>");
    rows.push("<tr><td class='rowlabel'>" + d.blow + "</td>" + BLOW.map(function (n) { return cell(n, ch); }).join("") + "</tr>");
    rows.push("<tr class='num'><td class='rowlabel' style='background:none'></td>" + BLOW.map(function (_, i) { return "<td>" + (i + 1) + "</td>"; }).join("") + "</tr>");
    rows.push("<tr><td class='rowlabel'>" + d.draw + "</td>" + DRAW.map(function (n) { return cell(n, ch); }).join("") + "</tr>");
    rows.push("<tr><td class='rowlabel'>" + d.bends + "</td>" + DBEND.map(function (l) { return stack(l, ch); }).join("") + "</tr>");
    tableEl.innerHTML = rows.join("");
  }
  function render() {
    var bar = Math.floor(beat / 4), start = Math.min(bar, SONG.length - 3), html = "";
    for (var b = start; b < start + 3; b++) {
      var ch = SONG[b], deg = CH[ch][2];
      for (var k = 0; k < 4; k++) {
        var now = b * 4 + k === beat;
        // Farben wie die Positionsfarben der App (Stufe zur Songtonart): 1 Blau, 4 Pfirsich, 5 Hellblau;
        // der laufende Takt wird wie in der App abgedunkelt, der aktuelle Schlag gelb.
        html += '<div class="cell c' + deg + (b < bar ? " dim" : "") + (b === bar && !now ? " cur" : "") + (now ? " now" : "") + '">' + (k === 0 ? label(ch) : "") + "</div>";
      }
    }
    gridEl.innerHTML = html;
    harp(SONG[bar]);
    barEl.style.width = ((beat + 1) / total * 100) + "%";
  }
  function step() { beat = (beat + 1) % total; render(); }
  function play() { timer = setInterval(step, 625); btn.textContent = "❚❚"; btn.setAttribute("aria-label", d.pause); }
  function pause() { clearInterval(timer); timer = null; btn.textContent = "▶"; btn.setAttribute("aria-label", d.play); }
  btn.addEventListener("click", function () { timer ? pause() : play(); });
  Array.prototype.forEach.call(modeBtns, function (b) {
    b.addEventListener("click", function () {
      mode = b.getAttribute("data-mode");
      Array.prototype.forEach.call(modeBtns, function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      render();
    });
  });
  render();
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduce && "IntersectionObserver" in window) {
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting && !timer && !root.dataset.stopped) play(); else if (!e.isIntersecting && timer) pause(); });
    }).observe(root);
    btn.addEventListener("click", function () { root.dataset.stopped = timer ? "" : "1"; });
  }
})();

/* Kapo-Rechner (Anleitung „Harmonica & guitar key chart“): Griffform + Kapobund -> klingende Tonart -> Mundharmonika. */
(function () {
  var t = document.getElementById("capo-tool");
  if (!t) return;
  var N = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"];
  var shape = t.querySelector("#capo-shape"), fret = t.querySelector("#capo-fret"), out = t.querySelector("output");
  function upd() {
    var s = +shape.value, f = +fret.value, key = (s + f) % 12;
    var first = N[key], second = N[(key + 5) % 12], third = N[(key + 10) % 12];
    out.innerHTML = t.dataset.result.replace("{key}", "<b>" + first + "</b>").replace("{p2}", "<b>" + second + "</b>")
      .replace("{p1}", "<b>" + first + "</b>").replace("{p3}", "<b>" + third + "</b>");
  }
  shape.addEventListener("change", upd); fret.addEventListener("change", upd); upd();
})();
