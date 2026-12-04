/* =====================================================================
   MHPSS Nepal -- plain labels and finished states (script part)
   ---------------------------------------------------------------------
   Loaded after assets/i18n-strings.js and before assets/i18n.js by Home,
   Resources, Contact and About this website (4 Dec 2026).
   1. text: no arrow after link text (both languages); the Home title and
      a few English lines reworded; publisher lines on Resources end with
      a full stop where they had a spaced dash. These move into
      i18n-strings.js when the remaining pages follow.
   2. footer: one link to About this website
   3. alignment: text is justified only where it runs past three lines
   ===================================================================== */
(function () {
  "use strict";
  var S = window.I18N_STRINGS;
  if (S && S.en) {
    var en = S.en, ne = S.ne || {}, k;
    var NEW = {
      "fx.about": "About this website",
      "fx.sources": "Sources and methods",
      "fx.privacy": "Data and privacy",
      "fx.src.res": "Each resource links to the body that published it; nothing is listed that has not been found at its source.",
      "fx.src.naming": "Contributing organisations are listed by category, not by name, until each has agreed to be named."
    };
    var EDIT = {
      "res.p003": "Published guidance, tools and research for the organisations working on mental health and psychosocial support in Nepal. Each item links to the body that published it.",
      "res.p002": "<b>Adding a resource.</b> Send the published link through the roles on the <a href=\"contact-us.html\">Contact page</a>. A resource is listed when it can be opened at its source, and under the name its publisher gives it.",
      "res.gallery.count": "{n} items",
      "contact.p004": "For coordination of mental health and psychosocial support in the response.",
      "hl.all": "All helplines, with sources and hours",
      "home.hero.title": "<span class=\"l1\">Mental health and psychosocial support</span> <span class=\"l2\">(MHPSS) for Nepal, in one place</span>"
    };
    for (k in NEW) if (Object.prototype.hasOwnProperty.call(NEW, k)) en[k] = NEW[k];
    for (k in EDIT) if (Object.prototype.hasOwnProperty.call(EDIT, k)) en[k] = EDIT[k];
    var arrow = function (s) {
      if (typeof s !== "string" || !/[→↑]/.test(s)) return s;
      return s.replace(/\s*[→↑](\s*<\/a>)/g, "$1").replace(/\s*[→↑]\s*$/, "");
    };
    [en, ne].forEach(function (d) {
      for (var key in d) {
        if (!Object.prototype.hasOwnProperty.call(d, key) || key === "hub.oneway") continue;
        d[key] = arrow(d[key]);
      }
    });
    for (k in en) {
      if (!Object.prototype.hasOwnProperty.call(en, k)) continue;
      if (k.indexOf("res.") !== 0 || EDIT[k] || typeof en[k] !== "string" || en[k].indexOf(" — ") < 0) continue;
      en[k] = en[k].split(" — ").map(function (p, i) {
        return i === 0 ? p : p.charAt(0).toUpperCase() + p.slice(1);
      }).join(". ");
    }
  }

  function footer() {
    var p = document.querySelector(".gfoot .sv-notes");
    if (!p || p.querySelector(".fx-about")) return;
    var a = document.createElement("a");
    a.className = "fx-about"; a.href = "about-this-website.html"; a.setAttribute("data-i18n", "fx.about");
    p.appendChild(a);
  }

  /* Justify only what runs past three lines. Measured, because the same
     sentence is two lines on a laptop and six on a phone. */
  function align() {
    document.querySelectorAll("body.story p, body.story li, body.story h3, body.story .sv-stat span").forEach(function (el) {
      el.classList.remove("fx-short");
      var cs = getComputedStyle(el);
      if (cs.textAlign !== "justify" || !el.offsetHeight) return;
      var lh = parseFloat(cs.lineHeight);
      if (!lh) lh = parseFloat(cs.fontSize) * 1.5;
      var h = el.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
      if (Math.round(h / lh) <= 3) el.classList.add("fx-short");
    });
  }
  var timer;
  function later() { clearTimeout(timer); timer = setTimeout(align, 120); }

  function boot() {
    footer();
    document.addEventListener("i18n:changed", later);
    window.addEventListener("resize", later);
    window.addEventListener("load", later);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(later);
    later();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
