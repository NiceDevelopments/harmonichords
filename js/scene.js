/* HarmoniChords – Scroll-Szene der Startseite. Daten (Takte, Löcher, Texte) stehen als JSON in #scene-data.
   Scrollen schiebt die 12 Takte unter den Spielkopf; „Play with sound“ spielt den Ausschnitt ab, die Szene folgt der Zeit.
   Bei „Bewegung reduzieren“ bleibt die Szene ein stilles Bild (Takt 1). */
(function () {
  var data = document.getElementById("scene-data");
  var stage = document.querySelector(".stage");
  if (!data || !stage) return;
  var D = JSON.parse(data.textContent);
  var rail = stage.querySelector(".rail"), track = stage.querySelector(".track");
  var bars = rail.querySelectorAll(".bar"), holes = stage.querySelectorAll(".hole"), nts = stage.querySelectorAll(".nt");
  var tones = stage.querySelector(".tones b"), say = stage.querySelector(".say .big"), btn = stage.querySelector(".listen");
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var last = -1, playing = false, audio = null;

  function show(pos) {
    var n = D.song.length; pos = Math.max(0, Math.min(n - 0.001, pos));
    var i = Math.floor(pos), f = pos - i, b = bars[i];
    rail.style.transform = "translateX(" + (track.clientWidth / 2 - (b.offsetLeft + f * b.offsetWidth)) + "px)";
    if (i === last) return; last = i;
    for (var k = 0; k < bars.length; k++) bars[k].classList.toggle("on", k === i);
    var ch = D.song[i], lit = D.holes[ch], row = D.io[ch] === "out" ? "blow" : "draw";
    for (var h = 0; h < holes.length; h++) holes[h].classList.toggle("lit", lit.indexOf(+holes[h].dataset.h) >= 0);
    for (var q = 0; q < nts.length; q++) nts[q].classList.toggle("lit", nts[q].parentNode.classList.contains(row) && lit.indexOf(+nts[q].dataset.h) >= 0);
    tones.textContent = D.tones[ch];
    say.innerHTML = D.bar.replace("{n}", i + 1) + ": <em>" + D.label[i] + "</em> – " + D.way[ch];
  }
  function onScroll() {
    if (playing || reduce) return;
    var r = stage.getBoundingClientRect(), h = stage.offsetHeight - innerHeight;
    show(Math.min(1, Math.max(0, -r.top / h)) * D.song.length);
  }
  function tick() {
    if (!playing) return;
    show(Math.max(0, (audio.currentTime - D.lead) / D.barS));
    requestAnimationFrame(tick);
  }
  function stop() {
    playing = false; btn.setAttribute("aria-pressed", "false"); btn.textContent = "▶ " + D.play;
    if (audio) audio.pause(); last = -1; if (reduce) show(0); else onScroll();
  }
  btn.addEventListener("click", function () {
    if (playing) { stop(); return; }
    if (!audio) { audio = new Audio(D.audio); audio.addEventListener("ended", stop); }
    audio.currentTime = 0; playing = true; last = -1;
    btn.setAttribute("aria-pressed", "true"); btn.textContent = "❚❚ " + D.stop;
    audio.play().then(function () { requestAnimationFrame(tick); }).catch(stop);
  });
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", function () { last = -1; if (reduce) show(0); else onScroll(); });
  if (reduce) show(0); else onScroll();
})();
