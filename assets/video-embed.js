/* MHPSS Nepal -- videos that load only when played (1 Dec 2026)
   ---------------------------------------------------------------------
   Each video on videos.html is a button holding a thumbnail kept in this
   repository (assets/videos/<id>.jpg). Nothing is fetched from YouTube
   while the page is read. Pressing the button swaps it for YouTube's
   privacy-enhanced player (youtube-nocookie.com), which starts playing.
   The player's title is the card's own caption, in the page language. */
(function () {
  "use strict";
  function play(btn) {
    var id = btn.getAttribute("data-yt");
    if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
    var fig = btn.closest("figure");
    var cap = fig && fig.querySelector("figcaption b");
    var f = document.createElement("iframe");
    f.src = "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0";
    f.title = cap ? cap.textContent : "Video";
    f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    f.setAttribute("allowfullscreen", "");
    f.setAttribute("referrerpolicy", "strict-origin-when-cross-origin");
    f.className = "vframe";
    btn.replaceWith(f);
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("button.vplay");
    if (b) { e.preventDefault(); play(b); }
  });
})();
