/* Arrival Atlas — when-to-file calculator (/tools/when-to-file/).
   Same FORMS data and same window maths as the homepage checker:
   window opens `wd` days before the landing day, closes on arrival.
   Pure compute() is exported for node tests; DOM wiring only in browser. */
(function (root) {
  "use strict";
  function parseDate(v) {
    var p = (v || "").split("-");
    if (p.length !== 3) return null;
    var y = +p[0], m = +p[1], dd = +p[2];
    if (!isFinite(y) || !isFinite(m) || !isFinite(dd)) return null;
    var d = new Date(y, m - 1, dd);
    if (isNaN(d.getTime())) return null;
    if (d.getFullYear() !== y || d.getMonth() !== m - 1 || d.getDate() !== dd) return null;
    return d;
  }
  function addDays(d, n) { var x = new Date(d.getTime()); x.setDate(x.getDate() + n); return x; }
  function iso(d) {
    var m = String(d.getMonth() + 1).padStart(2, "0"), dd = String(d.getDate()).padStart(2, "0");
    return d.getFullYear() + "-" + m + "-" + dd;
  }
  function fmt(d) {
    return d.toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short", year: "numeric" });
  }
  function dayDiff(a, b) { return Math.round((a - b) / 86400000); }

  /* Returns a plain result object the page renders verbatim, and the copy
     summary is built from the same object — screen, clipboard and .ics
     (via TripPack, same wd maths) can never disagree. */
  function compute(f, dateISO, citizen, todayISO) {
    if (!f) return { state: "no-form" };
    var arrival = parseDate(dateISO);
    if (!arrival) return { state: "no-date", form: f };
    var today = parseDate(todayISO) || new Date();
    today.setHours(0, 0, 0, 0);
    if (citizen && f.citizen === "exempt") {
      return { state: "citizen-exempt", form: f, arrival: arrival, arrivalText: fmt(arrival) };
    }
    if (f.wd === null || f.wd === undefined) {
      return { state: "no-window", form: f, arrival: arrival, arrivalText: fmt(arrival),
               citizenFiles: !!(citizen && f.citizen === "files") };
    }
    var open = addDays(arrival, -f.wd);
    var daysToOpen = dayDiff(open, today);
    var daysToArr = dayDiff(arrival, today);
    var state = daysToArr < 0 ? "past" : (daysToOpen > 0 ? "too-early" : "open");
    return { state: state, form: f, arrival: arrival, open: open,
             arrivalText: fmt(arrival), openText: fmt(open),
             daysToOpen: daysToOpen, daysToArr: daysToArr,
             citizenFiles: !!(citizen && f.citizen === "files") };
  }
  function summary(r) {
    if (!r || !r.form) return "";
    var f = r.form, lines = [f.country + " — " + f.name + " (arrival card)"];
    if (r.state === "citizen-exempt") {
      lines.push("Citizens of " + f.country + " do not file this form.");
    } else if (r.state === "no-window") {
      lines.push("No fixed filing window. Rule: " + f.window_text + ".");
      lines.push("Landing: " + r.arrivalText + " — file before you travel.");
    } else if (r.openText) {
      lines.push("Landing: " + r.arrivalText);
      lines.push("Filing window: " + r.openText + " to " + r.arrivalText);
      lines.push("Rule: " + f.window_text + ".");
    }
    lines.push("Official cost: " + f.cost + ".");
    lines.push("File only on the official site: " + f.official);
    lines.push("Guide: https://arrival-atlas.pages.dev/forms/" + f.slug + "/");
    return lines.join("\n");
  }
  root.WhenToFile = { compute: compute, summary: summary, parseDate: parseDate, iso: iso, fmt: fmt };

  if (typeof document === "undefined") return;
  var sel = document.getElementById("wf-form");
  var dateIn = document.getElementById("wf-date");
  var cit = document.getElementById("wf-citizen");
  var citLabel = document.getElementById("wf-citizen-label");
  var out = document.getElementById("wf-result");
  var msg = document.getElementById("wf-msg");
  if (!sel || !dateIn || !out || !root.FORMS) return;
  function esc(s) {
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  /* Drop one trailing full stop so composed sentences never double it. */
  function sentence(s) { return String(s == null ? "" : s).replace(/\.\s*$/, ""); }
  root.FORMS.forEach(function (f) {
    var o = document.createElement("option");
    o.value = f.slug; o.textContent = f.country + " — " + f.name;
    sel.appendChild(o);
  });
  var want = /[?&]form=([a-z0-9-]+)/.exec(location.search || "");
  if (want && root.FORMS.some(function (f) { return f.slug === want[1]; })) sel.value = want[1];
  else if (root.FORMS.some(function (f) { return f.slug === "thailand-tdac"; })) sel.value = "thailand-tdac";
  var today = new Date(); today.setHours(0, 0, 0, 0);
  /* Default landing date: tomorrow (Figma), unless ?date= says otherwise;
     reset on pageshow so restored form state never resurrects an old date. */
  function defaultDate() {
    var param = null;
    try { param = new URLSearchParams(window.location.search).get("date"); } catch (e) {}
    dateIn.value = (param && parseDate(param)) ? param : iso(addDays(today, 1));
  }
  defaultDate();
  window.addEventListener("pageshow", function () { defaultDate(); render(); });

  function current() {
    var f = null;
    root.FORMS.forEach(function (x) { if (x.slug === sel.value) f = x; });
    return compute(f, dateIn.value, cit && cit.checked, iso(today));
  }
  /* Figma verdict card — same markup/text as the homepage checker.
     Buttons are guide + official here; the calendar reminder is the
     page's own #wf-ics button below, so it is not duplicated in-card. */
  function guideBtn(f) {
    return '<a class="btn btn-secondary" href="/forms/' + esc(f.slug) + '/">Read guide</a>';
  }
  function officialBtn(f) {
    var free = f.slug !== "aruba-ed-card" && /free/i.test(f.cost || "");
    return '<a class="btn btn-primary" href="' + esc(f.official) +
      '" target="_blank" rel="noopener">Go to Official Site' + (free ? " · FREE" : "") + "</a>";
  }
  function verdict(modifier, badgeKind, badgeText, title, text, actions) {
    return '<div class="verdict verdict-' + modifier + '" role="status">' +
      '<span class="badge badge-' + badgeKind + '">' + esc(badgeText) + "</span>" +
      '<strong class="verdict-title">' + esc(title) + "</strong>" +
      '<p class="verdict-text">' + esc(text) + "</p>" +
      (actions ? '<div class="verdict-actions">' + actions + "</div>" : "") +
      "</div>";
  }
  function reqLabel(f) { return f.req === "required" ? "Required" : f.req === "pilot" ? "Pilot — rolling out" : "Optional — faster"; }
  function render() {
    var r = current(), f = r.form;
    if (!f) { out.innerHTML = ""; return; }
    if (citLabel) citLabel.textContent = "I am a citizen of " + f.country;
    var citizenFiles = r.citizenFiles
      ? " Citizens of " + f.country + " file this too." : "";
    if (r.state === "no-date") {
      out.innerHTML = verdict("none", "neutral", "Pick a date",
        "Pick your landing date",
        "Pick the day you land in " + f.country + ".",
        guideBtn(f));
      return;
    }
    if (r.state === "citizen-exempt") {
      out.innerHTML = verdict("none", "official", reqLabel(f) + " · Nothing needed",
        "No " + f.name + " for " + f.country + " citizens",
        "This form is for foreign arrivals. Citizens of " + f.country + " do not file it. Official site: " + f.official_label + ".",
        officialBtn(f) + guideBtn(f));
      return;
    }
    if (r.state === "no-window") {
      out.innerHTML = verdict("none", "neutral", reqLabel(f) + " · No fixed window",
        sentence(f.window_text).replace(/^No fixed window\s*[—-]\s*/i, "").replace(/^./, function (c) { return c.toUpperCase(); }),
        "File once your flights are confirmed on " + f.official_label + ". Official cost: " + sentence(f.cost) + "." + citizenFiles,
        officialBtn(f) + guideBtn(f));
      return;
    }
    if (r.state === "past") {
      out.innerHTML = verdict("past", "neutral", reqLabel(f) + " · Past",
        "Landed " + r.arrivalText,
        "Check the official site (" + f.official_label + ") for your next step." + citizenFiles,
        officialBtn(f) + guideBtn(f));
      return;
    }
    if (r.state === "too-early") {
      out.innerHTML = verdict("early", "early", reqLabel(f) + " · Too early",
        "Opens " + r.openText + " — in " + r.daysToOpen + " day(s)",
        "File by " + r.arrivalText + ". Official site: " + f.official_label + ". Window: " + r.openText + " → " + r.arrivalText +
          ". Rule: " + sentence(f.window_text) + ". Official cost: " + sentence(f.cost) + "." + citizenFiles,
        officialBtn(f) + guideBtn(f));
      return;
    }
    out.innerHTML = verdict("open", "official", reqLabel(f) + " · Open now",
      "File by " + r.arrivalText,
      "Window opened " + r.openText + ". Rule: " + sentence(f.window_text) +
        ". Official cost: " + sentence(f.cost) + ". File only on " + f.official_label + "." + citizenFiles,
      officialBtn(f) + guideBtn(f));
  }
  sel.addEventListener("change", render);
  dateIn.addEventListener("change", render);
  dateIn.addEventListener("input", render);
  if (cit) cit.addEventListener("change", render);
  render();

  var icsBtn = document.getElementById("wf-ics");
  if (icsBtn) icsBtn.addEventListener("click", function () {
    var r = current();
    if (r.state === "no-date" || r.state === "citizen-exempt" || !root.TripPack) {
      if (msg) msg.textContent = r.state === "citizen-exempt"
        ? "Nothing to remind you about — citizens do not file this form."
        : "Pick your landing date first.";
      return;
    }
    var ok = root.TripPack.downloadICS(r.form, dateIn.value, cit && cit.checked);
    if (msg) msg.textContent = ok
      ? "Calendar file downloaded — it covers the day your window opens through your landing day."
      : "Nothing to download for those details.";
  });
  var copyBtn = document.getElementById("wf-copy");
  if (copyBtn) copyBtn.addEventListener("click", function () {
    var text = summary(current());
    function done() { if (msg) msg.textContent = "Filing summary copied — paste it into your notes or calendar."; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    } else fallback();
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select();
      try { document.execCommand("copy"); done(); }
      catch (e) { if (msg) msg.textContent = "Copy failed in this browser — the summary is on screen above."; }
      ta.remove();
    }
  });
})(typeof window !== "undefined" ? window : this);
