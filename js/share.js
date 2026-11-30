/* HarmoniChords – Teilen-Knopf: Web Share API, sonst Link in die Zwischenablage. Keine Fremd-Skripte, kein Tracking. */
(function () {
  var btns = document.querySelectorAll(".share-btn");
  Array.prototype.forEach.call(btns, function (b) {
    var url = b.dataset.url, title = b.dataset.title, msg = b.parentNode.querySelector(".share-msg");
    if (!navigator.share && !(navigator.clipboard && navigator.clipboard.writeText)) return;  // bleibt verborgen
    b.hidden = false;
    b.addEventListener("click", function () {
      if (navigator.share) {
        navigator.share({ title: title, url: url }).catch(function () {});
      } else {
        navigator.clipboard.writeText(url).then(function () {
          msg.textContent = b.dataset.done;
          setTimeout(function () { msg.textContent = ""; }, 2500);
        });
      }
    });
  });
})();
