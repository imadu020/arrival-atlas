/* Arrival Atlas - ad loader (Adsterra, existing keys only).
   Placements fixed 16 Dec 2026 (batch B, same fix as ImageTools):
   page-top = 728x90 leaderboard below hero (desktop only).
   native = Native banner near result/tool, before FAQ.
   results = 300x250 at the results screen.
   page-bottom = 300x250 at page end.
   One Native per page, label only on confirmed fill, no popunder,
   no social bar, no sticky. Empty slots render nothing. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'c95371712e8bb4c6573da533873ae3c5','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c95371712e8bb4c6573da533873ae3c5/invoke.js\"></script>",
    "native": "<script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/8c75e5c34670ad0c9f41c5d7357c1f46/invoke.js\"></script><div id=\"container-8c75e5c34670ad0c9f41c5d7357c1f46\"></div>",
    "results": "<script>atOptions={'key':'f638ecf03613842e563c3398869af80b','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/f638ecf03613842e563c3398869af80b/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'f638ecf03613842e563c3398869af80b','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/f638ecf03613842e563c3398869af80b/invoke.js\"></script>"
  }
};

/* Loader (lock 23 Dec 2026):
   - No label/shell in HTML; CSS hides slots until this loader runs
     (no-JS = no shell). "Advertisement" label added ONLY on confirmed fill.
   - Sequential loading: banner units share global atOptions, so the queue
     waits for each external script load/error before the next slot.
     No timed queue-advance: a late script would read the next slot's
     config. Stall guard (60s) abandons the queue and collapses the rest
     rather than overwriting a pending config.
   - Collapse clock starts AFTER the slot's scripts have run; generous
     20s window. An iframe with real dimensions counts as filled
     regardless of src; a blank/tiny iframe collapses after the window.
   - A slot hidden at this width (728 on phones) is removed, never loaded. */
(function () {
  var cfg = window.ADS_CONFIG;
  if (!cfg || !cfg.slots) return;
  function run() {
    var queue = Array.prototype.slice.call(document.querySelectorAll(".ad-slot"));
    function filled(el) {
      var ok = false;
      el.querySelectorAll("iframe").forEach(function (f) {
        if (f.offsetWidth >= 50 && f.offsetHeight >= 50) ok = true;
      });
      if (!ok) el.querySelectorAll("img, ins, video").forEach(function (m) {
        if (m.offsetWidth >= 50 && m.offsetHeight >= 50) ok = true;
      });
      if (!ok) el.querySelectorAll("[id^='container-']").forEach(function (c) {
        if (c.childElementCount > 0 && c.offsetHeight >= 50) ok = true;
      });
      return ok;
    }
    function addLabel(el) {
      var labels = el.querySelectorAll(".ad-label");
      for (var i = 1; i < labels.length; i++) labels[i].remove();
      if (!labels.length) {
        var label = document.createElement("div");
        label.className = "ad-label";
        label.textContent = "Advertisement";
        el.insertBefore(label, el.firstChild);
      }
    }
    function rowOf(el) { return el.closest ? el.closest(".ad-row") : null; }
    function removeSlot(el) {
      var row = rowOf(el);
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
          clearInterval(t);
          addLabel(el);
          el.classList.remove("ad-loading");
          el.classList.add("filled");
          var row = rowOf(el);
          if (row) row.style.visibility = "";
        } else if (tries >= 40) { /* 20s after scripts ran */
          clearInterval(t);
          removeSlot(el);
        }
      }, 500);
    }
    function loadNext() {
      var el = queue.shift();
      if (!el) return;
      var code = cfg.slots[el.getAttribute("data-slot")];
      var hiddenHere = el.getAttribute("data-slot") === "page-top" &&
        window.matchMedia && window.matchMedia("(max-width: 767px)").matches;
      if (!code || hiddenHere) { removeSlot(el); loadNext(); return; }
      el.classList.add("ad-loading");
      var row = rowOf(el);
      if (row) row.style.visibility = "hidden"; /* keep dimensions so fill detection works */
      var body = document.createElement("div");
      body.className = "ad-body";
      body.innerHTML = code;
      el.appendChild(body);
      var scripts = Array.prototype.slice.call(body.querySelectorAll("script"));
      (function runScript() {
        var old = scripts.shift();
        if (!old) { watch(el); loadNext(); return; }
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
          setTimeout(function () {
            if (!advanced) {
              advanced = true;
              removeSlot(el);
              queue.forEach(removeSlot);
              queue = [];
            }
          }, 60000);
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
