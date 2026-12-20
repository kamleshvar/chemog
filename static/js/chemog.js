/* chemog — small progressive enhancements: math, reader controls, checks, filters. */
(function () {
  "use strict";

  var root = document.documentElement;
  var body = document.body;

  /* ------------------------------------------------------------ math typesetting */
  function typesetMath(scope) {
    if (!window.katex) return;
    (scope || document).querySelectorAll(".formula-math[data-tex]").forEach(function (el) {
      if (el.dataset.done) return;
      try {
        window.katex.render(el.dataset.tex, el, { displayMode: true, throwOnError: false, strict: false });
        el.dataset.done = "1";
      } catch (err) {
        el.textContent = el.dataset.tex;
      }
    });
    (scope || document).querySelectorAll(".m[data-tex]").forEach(function (el) {
      if (el.dataset.done) return;
      try {
        window.katex.render(el.dataset.tex, el, { throwOnError: false, strict: false });
        el.dataset.done = "1";
      } catch (err) {
        el.textContent = el.dataset.tex;
      }
    });
  }
  typesetMath();

  /* ------------------------------------------------------------ mobile nav */
  var navToggle = document.querySelector(".nav-toggle");
  if (navToggle) {
    navToggle.addEventListener("click", function () {
      var open = body.classList.toggle("nav-open");
      navToggle.setAttribute("aria-expanded", String(open));
    });
    document.querySelectorAll(".site-nav a").forEach(function (a) {
      a.addEventListener("click", function () {
        body.classList.remove("nav-open");
        navToggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  /* ------------------------------------------------------------ theme + reader font size */
  var THEME_KEY = "chemog:theme";
  var SIZE_KEY = "chemog:size";
  var SIZES = ["1.02rem", "1.08rem", "1.14rem", "1.22rem", "1.31rem", "1.4rem"];
  var DEFAULT_SIZE = 2;
  var savedTheme = "paper";
  try { savedTheme = localStorage.getItem(THEME_KEY) || "paper"; } catch (e) {}
  if (["paper", "sepia", "night"].indexOf(savedTheme) < 0) savedTheme = "paper";

  function setTheme(theme) {
    root.dataset.theme = theme;
    try { localStorage.setItem(THEME_KEY, theme); } catch (e) {}
    document.querySelectorAll("[data-theme-set]").forEach(function (b) {
      var on = b.dataset.themeSet === theme;
      b.classList.toggle("is-active", on);
      b.setAttribute("aria-pressed", String(on));
    });
  }
  setTheme(savedTheme);

  var sizeIndex = DEFAULT_SIZE;
  try {
    var stored = parseInt(localStorage.getItem(SIZE_KEY), 10);
    if (!isNaN(stored)) sizeIndex = Math.min(SIZES.length - 1, Math.max(0, stored));
  } catch (e) {}

  function applySize() {
    if (document.querySelector(".chapter")) {
      root.style.setProperty("--reader-size", SIZES[sizeIndex]);
    }
    try { localStorage.setItem(SIZE_KEY, String(sizeIndex)); } catch (e) {}
  }

  var dec = document.getElementById("font-dec");
  var inc = document.getElementById("font-inc");
  if (dec && inc) {
    dec.addEventListener("click", function () { sizeIndex = Math.max(0, sizeIndex - 1); applySize(); });
    inc.addEventListener("click", function () { sizeIndex = Math.min(SIZES.length - 1, sizeIndex + 1); applySize(); });
    applySize();
  }
  document.querySelectorAll("[data-theme-set]").forEach(function (b) {
    b.addEventListener("click", function () { setTheme(b.dataset.themeSet); });
  });

  /* ------------------------------------------------------------ quick checks */
  document.querySelectorAll("[data-check]").forEach(function (box) {
    var answer = Number(box.dataset.answer);
    var opts = Array.prototype.slice.call(box.querySelectorAll(".check-opt"));
    var feedback = box.querySelector(".check-feedback");
    var verdict = box.querySelector(".check-verdict");
    var reset = box.querySelector(".check-reset");

    opts.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var picked = Number(btn.dataset.i);
        var ok = picked === answer;
        opts.forEach(function (b) {
          b.disabled = true;
          b.classList.remove("is-wrong");
          b.setAttribute("aria-pressed", "false");
        });
        if (!ok) opts[answer].classList.add("is-correct");
        btn.classList.add(ok ? "is-correct" : "is-wrong");
        btn.setAttribute("aria-pressed", "true");
        verdict.textContent = ok
          ? "Correct."
          : "Not quite. The answer is (" + "abcd"[answer] + ").";
        verdict.className = "check-verdict " + (ok ? "ok" : "no");
        feedback.hidden = false;
        if (reset) reset.focus();
      });
    });

    if (reset) {
      reset.addEventListener("click", function () {
        opts.forEach(function (b) {
          b.disabled = false;
          b.classList.remove("is-correct", "is-wrong");
          b.removeAttribute("aria-pressed");
        });
        feedback.hidden = true;
        opts[0].focus();
      });
    }
  });

  /* ------------------------------------------------------------ recall reveal */
  document.querySelectorAll(".recall .reveal-btn").forEach(function (btn) {
    var ans = btn.parentElement.querySelector(".recall-ans");
    btn.addEventListener("click", function () {
      var show = ans.hidden;
      ans.hidden = !show;
      btn.setAttribute("aria-expanded", String(show));
      btn.textContent = show ? "Hide answer" : "Show answer";
    });
  });

  /* ------------------------------------------------------------ chapter reading progress + TOC */
  var chapter = document.querySelector(".chapter");
  if (chapter) {
    var article = document.querySelector(".chapter-sheet");
    var bar = document.getElementById("read-progress");
    var tocBar = document.getElementById("toc-progress");
    var pct = document.getElementById("chapter-pct");
    var slug = body.dataset.chapter;
    var PROG_KEY = "chemog:progress";
    var lastSaved = 0;

    function readProgress() {
      try { return JSON.parse(localStorage.getItem(PROG_KEY) || "{}") || {}; } catch (e) { return {}; }
    }
    function paint() {
      if (!article) return;
      var r = article.getBoundingClientRect();
      var seen = Math.min(r.height, Math.max(0, window.innerHeight - r.top - 60));
      var p = Math.min(1, Math.max(0, seen / r.height));
      var p100 = Math.round(p * 100);
      if (bar) bar.style.width = p100 + "%";
      if (tocBar) tocBar.style.width = p100 + "%";
      if (pct) pct.textContent = p100 + "%";
      var now = Date.now();
      if (p100 > 0 && now - lastSaved > 900 && slug) {
        lastSaved = now;
        var all = readProgress();
        all[slug] = Math.max(all[slug] || 0, p100);
        try { localStorage.setItem(PROG_KEY, JSON.stringify(all)); } catch (e) {}
      }
    }
    var ticking = false;
    function onScroll() {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(function () { ticking = false; paint(); });
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    paint();

    var links = Array.prototype.slice.call(document.querySelectorAll("[data-toc-link]"));
    var targets = links.map(function (a) { return document.querySelector(a.getAttribute("href")); }).filter(Boolean);
    if ("IntersectionObserver" in window && targets.length) {
      var visible = {};
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { visible[en.target.id] = en.isIntersecting; });
        var current = null;
        targets.forEach(function (t) { if (visible[t.id]) current = t.id; });
        if (!current) return;
        links.forEach(function (a) {
          a.classList.toggle("is-current", a.getAttribute("href") === "#" + current);
        });
      }, { rootMargin: "-100px 0px -62% 0px", threshold: 0 });
      targets.forEach(function (t) { io.observe(t); });
    }
  }

  /* ------------------------------------------------------------ practice filters + reveal */
  var qlist = document.getElementById("qlist");
  if (qlist) {
    var cards = Array.prototype.slice.call(qlist.querySelectorAll(".qcard"));
    var fChapter = document.getElementById("f-chapter");
    var fKind = document.getElementById("f-kind");
    var fSearch = document.getElementById("f-search");
    var shownEl = document.getElementById("q-shown");
    var emptyEl = document.getElementById("q-empty");
    var clearEl = document.getElementById("clear-filters");
    var revealAll = document.getElementById("reveal-all");

    try {
      var params = new URLSearchParams(window.location.search);
      var wanted = params.get("chapter");
      if (wanted && fChapter && fChapter.querySelector('option[value="' + wanted.replace(/"/g, '\\"') + '"]')) {
        fChapter.value = wanted;
      }
    } catch (e) {}

    function applyFilters() {
      var ch = fChapter ? fChapter.value : "";
      var kind = fKind ? fKind.value : "";
      var term = fSearch ? fSearch.value.trim().toLowerCase() : "";
      var n = 0;
      cards.forEach(function (card) {
        var ok = (!ch || card.dataset.chapter === ch) &&
                 (!kind || card.dataset.kind === kind) &&
                 (!term || card.textContent.toLowerCase().indexOf(term) !== -1);
        card.hidden = !ok;
        if (ok) n += 1;
      });
      if (shownEl) shownEl.textContent = String(n);
      if (emptyEl) emptyEl.hidden = n > 0;
      if (clearEl) clearEl.hidden = !(ch || kind || term);
    }

    function setReveal(card, on) {
      var btn = card.querySelector(".q-reveal");
      var ans = card.querySelector(".q-answer");
      if (!btn || !ans) return;
      ans.hidden = !on;
      btn.setAttribute("aria-expanded", String(on));
      btn.textContent = on ? "Hide answer" : "Show answer";
    }

    if (fChapter) fChapter.addEventListener("change", applyFilters);
    if (fKind) fKind.addEventListener("change", applyFilters);
    if (fSearch) fSearch.addEventListener("input", applyFilters);
    if (clearEl) {
      clearEl.addEventListener("click", function () {
        if (fChapter) fChapter.value = "";
        if (fKind) fKind.value = "";
        if (fSearch) fSearch.value = "";
        applyFilters();
        if (fChapter) fChapter.focus();
      });
    }
    qlist.addEventListener("click", function (ev) {
      var btn = ev.target.closest(".q-reveal");
      if (!btn) return;
      var card = btn.closest(".qcard");
      setReveal(card, btn.getAttribute("aria-expanded") !== "true");
    });
    if (revealAll) {
      revealAll.addEventListener("click", function () {
        var on = revealAll.getAttribute("aria-pressed") !== "true";
        cards.forEach(function (c) { setReveal(c, on); });
        revealAll.setAttribute("aria-pressed", String(on));
        revealAll.textContent = on ? "Hide all answers" : "Reveal all answers";
      });
    }
    applyFilters();
  }

  /* ------------------------------------------------------------ sample paper marking schemes */
  document.querySelectorAll(".paper").forEach(function (paper) {
    var btn = paper.querySelector(".paper-toggle");
    if (!btn) return;
    btn.addEventListener("click", function () {
      var on = paper.dataset.scheme !== "on";
      paper.dataset.scheme = on ? "on" : "off";
      btn.setAttribute("aria-pressed", String(on));
      btn.textContent = on ? "Hide marking scheme" : "Show marking scheme";
      btn.setAttribute("aria-label", (on ? "Hide" : "Show") + " marking scheme for paper " + paper.id.replace("paper-", ""));
    });
  });
})();
