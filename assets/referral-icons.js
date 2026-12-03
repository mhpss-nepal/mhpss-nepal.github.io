/* =====================================================================
   MHPSS Nepal -- map pins for the Referral Directory, one per kind of place
   ---------------------------------------------------------------------
   Proposal, 1 December 2026 (not yet in the site). Every pin keeps the
   shape of the existing hospital pin in assets/referral-map.js (32x42,
   tip at the location) so that the old and new pins read as one family;
   only the colour and the white glyph change. Shape carries the meaning,
   colour helps: each colour holds white at 4.5:1 or more, so the glyph
   stays readable, and no two kinds differ by colour alone.

   Kinds follow the "Where the service is delivered" codes of the
   Referral Directory form (HOST in form/preview/referral-directory.html),
   with one addition, SCH, for school-based services (School Health
   Nurses). TEL has no location and never becomes a pin; it is listed in
   the key and in the list only. Safe houses and child shelters are never
   drawn on any map (sensitive), whatever their host code.
   ===================================================================== */
(function () {
  "use strict";
  var GLYPH = {
    /* hospital or health post: the cross already used on the site */
    cross: '<path d="M13.6 9.5h4.8v5.1h5.1v4.8h-5.1v5.1h-4.8v-5.1H8.5v-4.8h5.1z" fill="#fff"/>',
    /* school: an open book */
    book: '<path d="M7.5 11.2c2.9-.9 5.6-.6 7.9.9v12.1c-2.3-1.5-5-1.8-7.9-.9z' +
          'M24.5 11.2c-2.9-.9-5.6-.6-7.9.9v12.1c2.3-1.5 5-1.8 7.9-.9z" fill="#fff"/>',
    /* organisation centre: a small house with a heart in the doorway */
    house: '<path d="M16 7.6l9 7.2v10.4H7V14.8z" fill="#fff"/>' +
           '<path d="M16 23.2s-4-2.6-4-5.1c0-1.3 1-2.2 2.1-2.2.8 0 1.5.4 1.9 1 .4-.6 1.1-1 1.9-1 1.1 0 2.1.9 2.1 2.2 0 2.5-4 5.1-4 5.1z" fill="currentColor"/>',
    /* shelter or holding centre: a tent */
    tent: '<path d="M16 8.2l9.8 16H6.2z" fill="#fff"/><path d="M16 15.4l3.6 8.8h-7.2z" fill="currentColor"/>',
    /* community outreach: three people */
    people: '<circle cx="16" cy="11.4" r="2.6" fill="#fff"/><path d="M11.6 22.2c0-3.3 2-5.4 4.4-5.4s4.4 2.1 4.4 5.4z" fill="#fff"/>' +
            '<circle cx="9.6" cy="14" r="2" fill="#fff"/><path d="M6.2 22.2c0-2.6 1.5-4.2 3.4-4.2 1 0 1.8.4 2.4 1.1-.6.9-1 2-1.1 3.1z" fill="#fff"/>' +
            '<circle cx="22.4" cy="14" r="2" fill="#fff"/><path d="M25.8 22.2c0-2.6-1.5-4.2-3.4-4.2-1 0-1.8.4-2.4 1.1.6.9 1 2 1.1 3.1z" fill="#fff"/>',
    /* other government office (palika, ward): a building with columns */
    columns: '<path d="M16 7.8l9.4 4.6v1.6H6.6v-1.6z" fill="#fff"/><path d="M8.4 15.4h2.4v6.4H8.4zM12.4 15.4h2.4v6.4h-2.4zM17.2 15.4h2.4v6.4h-2.4zM21.2 15.4h2.4v6.4h-2.4z" fill="#fff"/>' +
             '<path d="M6.6 22.8h18.8v2H6.6z" fill="#fff"/>',
    /* telephone or helpline (key and list only) */
    phone: '<path d="M11.2 8.4l3 3.6-1.8 2.2c.9 2 2.6 3.7 4.6 4.6l2.2-1.8 3.6 3-1.6 3.2c-6.2.2-12.5-6.1-12.3-12.3z" fill="#fff"/>',
    /* other */
    dot: '<circle cx="16" cy="16.5" r="4.6" fill="#fff"/>'
  };

  var KINDS = [
    { k: "FAC-HF",  key: "health",   en: "Health facility (hospital, health post)",                     color: "#004969", glyph: "cross" },
    { k: "SCH",     key: "school",   en: "School (School Health Nurse)",                                color: "#8a5a00", glyph: "book" },
    { k: "ORG",     key: "org",      en: "Organisation's own centre (e.g. CMC-Nepal, TPO Nepal)",       color: "#5b3f8c", glyph: "house" },
    { k: "HC",      key: "shelter",  en: "Shelter or holding centre",                                   color: "#b3471d", glyph: "tent" },
    { k: "COM",     key: "outreach", en: "Community outreach (team visits the community)",              color: "#2d6a3e", glyph: "people" },
    { k: "FAC-GOV", key: "gov",      en: "Other government office (palika, ward)",                      color: "#3d4f5c", glyph: "columns" },
    { k: "TEL",     key: "phone",    en: "Telephone or helpline (no place on the map)",                 color: "#1d5fa8", glyph: "phone", noPin: true },
    { k: "OTH",     key: "other",    en: "Other place",                                                 color: "#6b6b69", glyph: "dot" }
  ];
  var BY = {};
  KINDS.forEach(function (x) { BY[x.k] = x; });

  /* the pin itself: same outline as the hospital pin, white keyline */
  /* provisional: a place that has not yet confirmed itself. Same outline,
     hollow and dashed, and GREY (3 December 2026): a school pin stays grey
     until the school confirms, then takes the school colour, solid. */
  var GREY = "#7b868c";
  function pin(code, size, provisional) {
    var x = BY[code] || BY.OTH, w = size || 32, h = Math.round(w * 42 / 32);
    var body = provisional
      ? '<path d="M16 41c-1.2-5.6-12-14.6-12-24a12 12 0 1 1 24 0c0 9.4-10.8 18.4-12 24z" fill="#fff" fill-opacity=".92" stroke="' + GREY + '" stroke-width="2.4" stroke-dasharray="3.2 2.2"/>' +
        GLYPH[x.glyph].replace(/fill="#fff"/g, 'fill="' + GREY + '"').replace(/fill="currentColor"/g, 'fill="#fff"')
      : '<path d="M16 41c-1.2-5.6-12-14.6-12-24a12 12 0 1 1 24 0c0 9.4-10.8 18.4-12 24z" fill="' + x.color + '" stroke="#fff" stroke-width="2"/>' + GLYPH[x.glyph];
    return '<svg viewBox="0 0 32 42" width="' + w + '" height="' + h + '" style="color:' + x.color + '" role="img" aria-label="' + x.en + '">' + body + '</svg>';
  }
  /* a round chip for the key and the list, where no tip is needed */
  function chip(code, size, provisional) {
    var x = BY[code] || BY.OTH, s = size || 22;
    var body = provisional
      ? '<circle cx="16" cy="16.5" r="11" fill="#fff" stroke="' + GREY + '" stroke-width="2" stroke-dasharray="3 2"/>' +
        GLYPH[x.glyph].replace(/fill="#fff"/g, 'fill="' + GREY + '"').replace(/fill="currentColor"/g, 'fill="#fff"')
      : '<circle cx="16" cy="16.5" r="12" fill="' + x.color + '"/>' + GLYPH[x.glyph];
    return '<svg viewBox="4 4.5 24 24" width="' + s + '" height="' + s + '" style="color:' + x.color + '" aria-hidden="true">' + body + '</svg>';
  }

  window.REFDIR_ICONS = { kinds: KINDS, byCode: BY, pin: pin, chip: chip, grey: GREY };
})();
