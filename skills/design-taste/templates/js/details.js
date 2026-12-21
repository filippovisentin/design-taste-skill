// Editorial detail kit: the number sits in a gap of the dimension line; measure each number so the gap fits it.
(function () {
  function fit() {
    document.querySelectorAll(".dim").forEach(function (d) {
      var s = d.querySelector(":scope > span"); if (!s) return;
      var r = s.getBoundingClientRect();
      var len = d.classList.contains("dim--h") ? r.height : r.width;
      d.style.setProperty("--gapw", (len + 18) + "px");
    });
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit); else window.addEventListener("load", fit);
})();
