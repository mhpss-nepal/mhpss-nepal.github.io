/* =====================================================================
   MHPSS Nepal -- plain labels and finished states (script part)
   ---------------------------------------------------------------------
   Loaded after assets/i18n-strings.js and before assets/i18n.js by every
   public page (4 Dec 2026).
   1. text, in both languages: no arrow after link text; a bold label takes
      a colon; lists of short facts take commas; section headings carry no
      number, so no line refers to one; a few lines reworded. These move
      into i18n-strings.js at the next revision of the dictionary.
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
      "iec.soon.h": "The “After the Flood” series",
      "refdir.find.seeStaff": "Until then, the staff section below shows where the response’s staff are, by district and palika.",
      "refdir.dir.published": "The published rows appear under Find a service, where they can be filtered and are drawn on the map.",
      "refdir.p006": "The fifteen palikas the Government has declared disaster crisis areas. They are the palikas filled in on the map.",
      "home.hero.title": "<span class=\"l1\">Mental health and psychosocial support</span> <span class=\"l2\">(MHPSS) for Nepal, in one place</span>"
    };
    /* Nepali for the lines above. Where the English line was shortened, the
       Nepali keeps the reviewed wording of the part that stays. */
    var NE = {
      "fx.about": "यो वेबसाइटबारे",
      "fx.sources": "स्रोत र विधि",
      "fx.privacy": "डेटा र गोपनीयता",
      "fx.src.naming": "योगदानकर्ता संस्थाहरूलाई नामअनुसार नभई वर्गअनुसार सूचीकृत गरिएको छ; प्रत्येक संस्थाले नाम राख्न सहमति दिएपछि नाम थपिन्छ।",
      "res.gallery.count": "{n} वस्तु",
      "hl.all": "सबै हेल्पलाइन, स्रोत र समयसहित",
      "home.hero.title": "<span class=\"l1\">नेपालका लागि मानसिक स्वास्थ्य तथा</span> <span class=\"l2\">मनोसामाजिक सहयोग (MHPSS), एकै ठाउँमा</span>"
    };
    var cut = function (key, mark) {           /* keep the text before mark */
      var v = ne[key], i = typeof v === "string" ? v.indexOf(mark) : -1;
      return i < 0 ? v : v.slice(0, i).replace(/\s+$/, "");
    };
    if (typeof ne["res.p003"] === "string") {
      var semi = ne["res.p003"].indexOf(";"), stop = ne["res.p003"].indexOf("। ");
      if (semi > -1 && stop > -1 && stop < semi) {
        NE["fx.src.res"] = ne["res.p003"].slice(stop + 2);
        NE["res.p003"] = ne["res.p003"].slice(0, semi) + "।";
      }
    }
    if (typeof ne["contact.p004"] === "string" && ne["contact.p004"].indexOf("। ") > -1) NE["contact.p004"] = cut("contact.p004", "। ") + "।";
    if (typeof ne["res.p002"] === "string") NE["res.p002"] = ne["res.p002"].replace("</b> — ", "।</b> ");
    if (typeof ne["iec.soon.h"] === "string") NE["iec.soon.h"] = ne["iec.soon.h"].replace(/^आउँदैछ:\s*/, "");
    if (typeof ne["refdir.find.seeStaff"] === "string") NE["refdir.find.seeStaff"] = ne["refdir.find.seeStaff"].replace("खण्ड ५ ले", "तलको खण्डले");
    if (typeof ne["refdir.dir.published"] === "string") NE["refdir.dir.published"] = ne["refdir.dir.published"].replace("खण्ड २, ", "");
    if (typeof ne["refdir.p006"] === "string") NE["refdir.p006"] = ne["refdir.p006"].replace("खण्ड २ को ", "");
    for (k in NEW) if (Object.prototype.hasOwnProperty.call(NEW, k)) en[k] = NEW[k];
    for (k in EDIT) if (Object.prototype.hasOwnProperty.call(EDIT, k)) en[k] = EDIT[k];
    for (k in NE) if (Object.prototype.hasOwnProperty.call(NE, k) && typeof NE[k] === "string") ne[k] = NE[k];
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
    /* Punctuation, the same in both languages: a bold label takes a colon
       before its text; lists of short facts take commas; a reference to a
       numbered section goes with the numbers. */
    var SEP = { "wf.legend": ": ", "wf.row.small": ", ", "wf.district.summary": ", ", "wf.ge3": ", " };
    [en, ne].forEach(function (d) {
      var key, v;
      for (key in d) {
        if (!Object.prototype.hasOwnProperty.call(d, key) || typeof d[key] !== "string") continue;
        if (key.indexOf("hub.") === 0 || key.indexOf("ml.") === 0) continue;
        v = d[key];
        if (SEP[key]) v = v.split(" — ").join(SEP[key]);
        else if (key.indexOf("iec.batch.") === 0) v = v.replace(" — ", ": ");
        if (key !== "wf.src") v = v.replace(/^(<b>[^<]{1,40})<\/b> — /, "$1:</b> ");
        /* helpline cards: "Women · toll free · 24/7" reads "Women, toll free, 24/7" */
        if (/^hl\..+\.kind$/.test(key)) v = v.split(" · ").join(", ");
        /* video cards: the language is the section heading, so the line names the publisher only */
        if (key.indexOf("vid.by.") === 0) v = v.split(" · ")[0];
        if (key === "flood.p031" || key === "flood.p040") v = v.replace(/ \((?:section|खण्ड) [2२]\)/, "");
        d[key] = v;
      }
      /* the date tile: "2026 · 10 Bhadra 2083, ..." reads "2026 (10 Bhadra 2083), ..." */
      if (d["story.what.s1.t"]) d["story.what.s1.t"] = d["story.what.s1.t"].replace(/^(\S+) · ([^,]+),/, "$1 ($2),");
      /* one heading, not two, above "Taking part" */
      if (d["flood.p081"]) d["flood.p083"] = d["flood.p081"];
    });
    /* the videos note keeps the sentence about YouTube and privacy */
    if (en["vid.note"]) en["vid.note"] = en["vid.note"].replace(/^Videos in Nepali come first, followed by videos in English\. /, "");
    if (ne["vid.note"]) ne["vid.note"] = ne["vid.note"].replace(/^[^।]+। /, "");
    /* language of a source, in sentence case */
    for (k in en) if (en[k] === "ENGLISH") en[k] = "English"; else if (en[k] === "NEPALI") en[k] = "Nepali";
    /* publisher lines end with a full stop where they had a spaced dash */
    var BY = { "flood.p164": 1, "flood.p172": 1, "flood.src.edcd": 1, "flood.src.heoc": 1 };
    for (k in en) {
      if (!Object.prototype.hasOwnProperty.call(en, k)) continue;
      if ((k.indexOf("res.") !== 0 && !BY[k]) || EDIT[k] || typeof en[k] !== "string" || en[k].indexOf(" — ") < 0) continue;
      en[k] = en[k].split(" — ").map(function (p, i) {
        return i === 0 ? p : p.charAt(0).toUpperCase() + p.slice(1);
      }).join(". ");
    }
    for (k in ne) {
      if (!Object.prototype.hasOwnProperty.call(ne, k)) continue;
      if ((k.indexOf("res.") !== 0 && !BY[k]) || NE[k] || typeof ne[k] !== "string" || ne[k].indexOf(" — ") < 0) continue;
      ne[k] = ne[k].split(" — ").join("। ");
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
    var els = document.querySelectorAll("body.story p, body.story li, body.story h3, body.story dd, body.story td, body.story th, body.story .sv-stat span, body.story .srclist .by");
    var i, el, cs, lh, h, short = [];
    for (i = 0; i < els.length; i++) els[i].classList.remove("fx-short");
    for (i = 0; i < els.length; i++) {
      el = els[i]; cs = getComputedStyle(el);
      if (cs.textAlign !== "justify" || !el.offsetHeight) continue;
      lh = parseFloat(cs.lineHeight);
      if (!lh) lh = parseFloat(cs.fontSize) * 1.5;
      h = el.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
      if (Math.round(h / lh) <= 3) short.push(el);
    }
    for (i = 0; i < short.length; i++) short[i].classList.add("fx-short");
  }
  var timer;
  function later() { clearTimeout(timer); timer = setTimeout(align, 120); }

  function boot() {
    footer();
    document.addEventListener("i18n:changed", later);
    window.addEventListener("resize", later);
    window.addEventListener("load", later);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(later);
    /* Lists drawn after the page has loaded (search results, tables) are
       measured when they change. */
    if (window.MutationObserver) {
      var mo = new MutationObserver(later);
      document.querySelectorAll(".fres, .wf").forEach(function (n) { mo.observe(n, { childList: true, subtree: true }); });
    }
    later();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
