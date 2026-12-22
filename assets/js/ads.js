/* Arrival Atlas - ad loader (Adsterra, existing keys only).
   Placements fixed 16 Dec 2026 (batch B, same fix as ImageTools):
   page-top = 728x90 leaderboard below hero (desktop only).
   native = Native banner near result/tool, before FAQ.
   results = 300x250 at the results screen.
   page-bottom = 300x250 at page end.
   One Native per page, every slot labelled from the start, no popunder,
   no social bar, no sticky. Empty slots render nothing. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'c95371712e8bb4c6573da533873ae3c5','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c95371712e8bb4c6573da533873ae3c5/invoke.js\"></script>",
    "native": "<script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/8c75e5c34670ad0c9f41c5d7357c1f46/invoke.js\"></script><div id=\"container-8c75e5c34670ad0c9f41c5d7357c1f46\"></div>",
    "results": "<script>atOptions={'key':'f638ecf03613842e563c3398869af80b','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/f638ecf03613842e563c3398869af80b/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'f638ecf03613842e563c3398869af80b','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/f638ecf03613842e563c3398869af80b/invoke.js\"></script>"
  }
};

/* Loader (16 Dec fix, same as ImageTools): fills any .ad-slot whose
   data-slot has a code.
   - Slots load ONE AT A TIME. The banner units share the global
     `atOptions`; injecting them together let the last unit's config
     overwrite the others before their scripts ran, so at most one
     banner format could show. Sequential loading keeps each config
     with its script.
   - The "Advertisement" label is in the HTML from the start, dashed
     Figma-style border, reserved height per format.
   - A slot with no visible ad content collapses at 9s; a blank iframe
     counts as empty. Exactly one Advertisement label per slot.
   - A slot hidden by CSS at this width (728px leaderboard on phones)
     is not loaded at all - no invisible impressions. */
(function () {
  var cfg = window.ADS_CONFIG;
  if (!cfg || !cfg.slots) return;
  function run() {
    var queue = Array.prototype.slice.call(document.querySelectorAll(".ad-slot"));
    function filled(el) {
      /* Visible content only: a blank iframe (no src, about:blank, or a
         collapsed/tiny frame) is an empty slot, not a fill. */
      var ok = false;
      el.querySelectorAll("iframe").forEach(function (f) {
        var src = (f.getAttribute("src") || "").trim();
        if (src && src !== "about:blank" && f.offsetWidth >= 50 && f.offsetHeight >= 50) ok = true;
      });
      if (!ok) {
        el.querySelectorAll("img, ins, video").forEach(function (m) {
          if (m.offsetWidth >= 50 && m.offsetHeight >= 50) ok = true;
        });
      }
      if (!ok) {
        el.querySelectorAll("[id^='container-']").forEach(function (c) {
          if (c.childElementCount > 0 && c.offsetHeight >= 50) ok = true;
        });
      }
      return ok;
    }
    function oneLabel(el) {
      /* Exactly one Advertisement label per slot, even if a stale cached
         loader or the ad network added another. */
      var labels = el.querySelectorAll(".ad-label");
      for (var i = 1; i < labels.length; i++) labels[i].remove();
      if (!labels.length) {
        var label = document.createElement("div");
        label.className = "ad-label";
        label.textContent = "Advertisement";
        el.insertBefore(label, el.firstChild);
      }
    }
    function removeSlot(el) {
      var row = el.closest ? el.closest(".ad-row") : null;
      var end = el.closest ? el.closest(".ad-end") : null;
      el.remove();
      if (row) row.remove();
      if (end && !end.querySelector(".ad-slot")) end.remove();
    }
    function watch(el) {
      var tries = 0;
      var t = setInterval(function () {
        tries++;
        if (filled(el)) {
          oneLabel(el);
          el.classList.add("filled");
          clearInterval(t);
        } else if (tries >= 18) {
          /* 9s with no visible ad content (blank iframe counts empty):
             collapse the slot so no empty dashed box is left behind. */
          clearInterval(t);
          removeSlot(el);
        }
      }, 500);
    }
    function loadNext() {
      var el = queue.shift();
      if (!el) return;
      var code = cfg.slots[el.getAttribute("data-slot")];
      if (!code || getComputedStyle(el).display === "none") {
        if (!code) removeSlot(el);
        loadNext();
        return;
      }
      oneLabel(el);
      var body = document.createElement("div");
      body.className = "ad-body";
      body.innerHTML = code;
      el.appendChild(body);
      watch(el);
      // Re-run scripts in order; wait for each external script to execute
      // before touching the next slot, so `atOptions` is never clobbered.
      var scripts = Array.prototype.slice.call(body.querySelectorAll("script"));
      (function runScript() {
        var old = scripts.shift();
        if (!old) { loadNext(); return; }
        var s = document.createElement("script");
        for (var i = 0; i < old.attributes.length; i++) {
          s.setAttribute(old.attributes[i].name, old.attributes[i].value);
        }
        if (old.textContent) s.textContent = old.textContent;
        var advanced = false;
        function advance() { if (!advanced) { advanced = true; runScript(); } }
        if (s.src) {
          s.onload = advance;
          s.onerror = advance;
          setTimeout(advance, 4000); /* never stall the queue */
        }
        old.replaceWith(s);
        if (!s.src) advance();
      })();
    }
    loadNext();
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
