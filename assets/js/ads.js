/* Arrival Atlas — ad loader. Adsterra wired 4 Dec 2026 (site 6251706).
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner
   (below content) · results = the same 300x250 unit on results screens
   (after the checker verdict / generated checklist / scam verdict — the
   screens visitors actually stay on; Wave 3, 7 Dec 2026).
   NO popunder, NO social bar. Every slot is labelled "Advertisement",
   never covers content, and removes itself if no ad renders. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'c95371712e8bb4c6573da533873ae3c5','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c95371712e8bb4c6573da533873ae3c5/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'f638ecf03613842e563c3398869af80b','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/f638ecf03613842e563c3398869af80b/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/8c75e5c34670ad0c9f41c5d7357c1f46/invoke.js\"></script><div id=\"container-8c75e5c34670ad0c9f41c5d7357c1f46\"></div>",
    "results": "<script>atOptions={'key':'f638ecf03613842e563c3398869af80b','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/f638ecf03613842e563c3398869af80b/invoke.js\"></script>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    /* If the network returns nothing, never leave a labelled empty box:
       after a grace period, a slot with no rendered iframe/image removes itself. */
    setTimeout(function () {
      if (slot.isConnected && !box.querySelector("iframe, img")) slot.remove();
    }, 7000);
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
