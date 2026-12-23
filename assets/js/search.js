/* Arrival Atlas — site search (homepage + /forms/ index).
   Powers the fixed markup contract added by the page templates:
     <input id="site-search">  and  <div id="search-results"></div>
   Filters the slim window.FORMS data already embedded on those pages
   (slug, name, country, wd, req, cost, citizen, window_text, official)
   by country name, form name, and full form name. The slim data carries
   only the short name (e.g. "MDAC"), so the full names / common variants
   live in the ALIASES map below — derived from the `full` field of each
   form in build.py's FORMS (the same source window.FORMS is built from).
   100% in-browser; nothing typed here is stored or sent. Degrades
   silently: no window.FORMS or no search markup -> this file does nothing. */
(function (root) {
  "use strict";

  /* Full names + common acronym/spelling variants, keyed by slug.
     Source: build.py FORMS `full` values (checked 8 Dec 2026), plus the
     plain-ASCII spelling where the real name carries accents. */
  var ALIASES = {
    "thailand-tdac": ["Thailand Digital Arrival Card", "tailand","thailnd","tm6"],
    "malaysia-mdac": ["Malaysia Digital Arrival Card", "malasia","malayasia"],
    "singapore-sgac": ["SG Arrival Card with Electronic Health Declaration", "SGAC", "Singapore Arrival Card", "singapor","singpore"],
    "indonesia-all-indonesia": ["All Indonesia Arrival Card", "Indonesia Arrival Card", "indoneisa","bali"],
    "philippines-etravel": ["Philippines eTravel", "philipines","phillippines"],
    "cambodia-e-arrival": ["Cambodia e-Arrival (CeA)", "CeA", "Cambodia e-Arrival Card", "cambodai"],
    "taiwan-twac": ["Taiwan Online Arrival Card (TWAC)", "Taiwan Online Arrival Card", "taiwn"],
    "south-korea-e-arrival": ["South Korea e-Arrival Card", "Korea e-Arrival Card", "corea"],
    "japan-visit-japan-web": ["Visit Japan Web", "japn","vjw"],
    "china-arrival-card": ["China Online Arrival Card Filling", "China Online Arrival Card", "China Arrival Card", "chian"],
    "india-e-arrival": ["India e-Arrival Card", "India Arrival Card", "indai","oci"],
    "vietnam-pai": ["Vietnam Pre-Arrival Information (PAI)", "PAI", "Vietnam Pre-Arrival Information", "vietanm","viet nam"],
    "maldives-imuga": ["IMUGA Traveller Declaration", "Maldives Traveller Declaration", "maldivs"],
    "laos-ldif": ["Lao Digital Immigration Form", "Laos Digital Immigration Form", "lao"],
    "new-zealand-nztd": ["New Zealand Traveller Declaration", "New Zealand Traveler Declaration", "NZ Traveller Declaration", "new zealnd","nzealand"],
    "cuba-dviajeros": ["D'Viajeros Online Form", "DViajeros", "havana"],
    "dominican-republic-eticket": ["Dominican Republic e-Ticket", "Dominican Republic eTicket", "punta cana"],
    "aruba-ed-card": ["TRIP Aruba", "Aruba ED Card", "Aruba Online Embarkation & Disembarkation Card", "edcard"],
    "curacao-di-card": ["Curaçao Digital Immigration Card", "Curacao Digital Immigration Card", "curasao"],
    "barbados-travel-form": ["Barbados Online Immigration & Customs Form", "Barbados Immigration and Customs Form", "Barbados Travel Form", "barbadoes"],
    "jamaica-c5": ["Jamaica Online Immigration/Customs C5 Form", "Jamaica C5", "C5 Form", "Electronic C5", "jamacia","enterjamaica"],
    "papua-new-guinea-pngdac": ["Papua New Guinea Digital Arrival Card (PNGDAC)", "PNGDAC", "PNG Digital Arrival Card", "png"]
  };

  /* Lowercase + strip accents, so "curacao" matches "Curaçao". */
  function normalize(s) {
    var t = String(s == null ? "" : s).toLowerCase();
    if (t.normalize) t = t.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    return t.replace(/\s+/g, " ").trim();
  }

  function haystacks(f) {
    var list = [f.country, f.name].concat(ALIASES[f.slug] || []);
    return list.map(normalize);
  }

  /* Pure matcher (unit-testable without a DOM): substring match,
     case-insensitive, against country OR form name OR any alias; as a
     fallback, a multi-word query also matches when every word appears
     somewhere in the combined country/name/alias text. Returns matches
     ranked exact > prefix > substring > word-set, stable in FORMS order. */
  function matchForms(forms, query) {
    var q = normalize(query);
    if (!q || !Array.isArray(forms)) return [];
    var words = q.split(" ").filter(function (w) { return w.length > 0; });
    var scored = [];
    forms.forEach(function (f, idx) {
      if (!f || !f.slug) return;
      var hs = haystacks(f);
      var score = -1;
      for (var i = 0; i < hs.length; i++) {
        if (hs[i] === q) { score = 0; break; }
        if (hs[i].indexOf(q) === 0 && score === -1) score = 1;
        else if (hs[i].indexOf(q) !== -1 && (score === -1 || score > 2)) score = 2;
      }
      if (score === -1 && words.length > 1) {
        var joined = hs.join(" ");
        var all = words.every(function (w) { return joined.indexOf(w) !== -1; });
        if (all) score = 3;
      }
      if (score !== -1) scored.push({ f: f, score: score, idx: idx });
    });
    scored.sort(function (a, b) { return a.score - b.score || a.idx - b.idx; });
    return scored.map(function (s) { return s.f; });
  }

  root.ArrivalSearch = { ALIASES: ALIASES, normalize: normalize, matchForms: matchForms };

  /* ---------- browser UI ---------- */
  if (typeof document === "undefined" || !root.FORMS) return;
  var input = document.getElementById("site-search");
  var box = document.getElementById("search-results");
  if (!input || !box) return;

  var MAX_HITS = 8;
  var active = -1;

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function chipText(f) {
    var win = (f.wd === null || f.wd === undefined) ? "No fixed window" : f.window_text;
    return win + " · " + f.cost;
  }
  function hits() { return box.querySelectorAll("a.search-hit"); }

  function setActive(n) {
    var links = hits();
    if (!links.length) { active = -1; input.removeAttribute("aria-activedescendant"); return; }
    active = ((n % links.length) + links.length) % links.length;
    Array.prototype.forEach.call(links, function (a, i) {
      var on = i === active;
      a.classList.toggle("search-hit-active", on);
      a.setAttribute("aria-selected", on ? "true" : "false");
    });
    input.setAttribute("aria-activedescendant", links[active].id);
  }

  function clear() {
    box.innerHTML = "";
    active = -1;
    input.setAttribute("aria-expanded", "false");
    input.removeAttribute("aria-activedescendant");
  }

  function render() {
    var q = input.value;
    if (!normalize(q)) { clear(); return; }
    var matches = matchForms(root.FORMS, q);
    active = -1;
    input.removeAttribute("aria-activedescendant");
    if (!matches.length) {
      box.innerHTML = normalize(q).indexOf("brazil") !== -1
        ? '<p class="search-empty">Brazil has no official digital arrival card portal that we found (checked 20 December 2026) — do not pay a site selling a Brazil arrival card. <a href="/official-links/">See official sites by country</a></p>'
        : '<p class="search-empty">' + esc(q.trim()) + ' is not in our checked list. That does not prove no form is needed — check the official immigration site for that country before you travel. <a href="/which-countries-require-arrival-card/">See checked countries</a> · <a href="/forms/">All ' + root.FORMS.length + ' forms</a></p>';
      input.setAttribute("aria-expanded", "true");
      return;
    }
    var html = matches.slice(0, MAX_HITS).map(function (f, i) {
      return '<a class="search-hit" role="option" aria-selected="false" id="search-hit-' + i +
        '" href="/forms/' + esc(f.slug) + '/">' +
        (f.flag ? '<span class="search-hit-flag" aria-hidden="true">' + esc(f.flag) + "</span> " : "") +
        '<span class="search-hit-country">' + esc(f.country) + "</span> " +
        '<span class="search-hit-name">' + esc(f.name) + "</span> " +
        '<span class="chip search-hit-chip">' + esc(chipText(f)) + "</span></a>";
    }).join("");
    if (matches.length > MAX_HITS) {
      html += '<a class="search-more" href="/forms/">See all forms (' + matches.length + ' match' +
        (matches.length === 1 ? "" : "es") + ") →</a>";
    }
    box.innerHTML = html;
    input.setAttribute("aria-expanded", "true");
  }

  input.setAttribute("role", "combobox");
  input.setAttribute("aria-autocomplete", "list");
  input.setAttribute("aria-expanded", "false");
  input.setAttribute("aria-controls", "search-results");
  box.setAttribute("role", "listbox");

  input.addEventListener("input", render);
  input.addEventListener("focus", render);
  input.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { input.value = ""; clear(); return; }
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      var links = hits();
      if (!links.length) return;
      e.preventDefault();
      setActive(active + (e.key === "ArrowDown" ? 1 : -1));
      return;
    }
    if (e.key === "Enter") {
      var links2 = hits();
      if (active >= 0 && links2[active]) {
        e.preventDefault();
        root.location.href = links2[active].getAttribute("href");
      }
    }
  });
})(typeof window !== "undefined" ? window : this);
