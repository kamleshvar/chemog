/* Print views: typeset every formula, then flag the document as ready for the PDF printer. */
(function () {
  "use strict";

  function typeset() {
    if (!window.katex) return false;
    document.querySelectorAll(".formula-math[data-tex]").forEach(function (el) {
      try {
        window.katex.render(el.dataset.tex, el, { displayMode: true, throwOnError: false, strict: false });
      } catch (e) {
        el.textContent = el.dataset.tex;
      }
    });
    document.querySelectorAll(".m[data-tex]").forEach(function (el) {
      try {
        window.katex.render(el.dataset.tex, el, { throwOnError: false, strict: false });
      } catch (e) {
        el.textContent = el.dataset.tex;
      }
    });
    return true;
  }

  function finish() {
    // Wait for web fonts and the freshly typeset KaTeX boxes to lay out.
    var fonts = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    fonts.then(function () {
      requestAnimationFrame(function () {
        requestAnimationFrame(function () {
          document.documentElement.dataset.katexDone = "1";
        });
      });
    });
  }

  function start() {
    typeset();
    finish();
  }

  if (document.readyState === "complete") {
    start();
  } else {
    window.addEventListener("load", start);
  }
})();
