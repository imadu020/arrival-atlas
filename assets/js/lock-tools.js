/* Arrival Atlas lock tools — multi-leg, compare-countries, countdown,
   document checklist, fix-my-form, dual citizens, airline check-in.
   Pure logic exported for tests; DOM wiring guarded. Browser-only,
   no passport data, nothing sent anywhere. */
(function (root) {
  "use strict";
  function parseDate(v) {
    var p = String(v || "").split("-");
    if (p.length !== 3) return null;
    var d = new Date(+p[0], +p[1] - 1, +p[2]);
    if (isNaN(d.getTime()) || d.getFullYear() !== +p[0] ||
        d.getMonth() !== +p[1] - 1 || d.getDate() !== +p[2]) return null;
    return d;
  }
  function addDays(d, n) { var x = new Date(d.getTime()); x.setDate(x.getDate() + n); return x; }
  function dayDiff(a, b) { return Math.round((a - b) / 86400000); }
  function fmt(d) {
    return d.toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short", year: "numeric" });
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  /* Window open/close for a form + landing date. wd = open_days ?? window_days. */
  function windowFor(f, dateISO) {
    var arrival = parseDate(dateISO);
    if (!f || !arrival) return null;
    if (f.wd === null || f.wd === undefined) {
      return { fixed: false, open: null, close: arrival, arrival: arrival };
    }
    return { fixed: true, open: addDays(arrival, -f.wd), close: arrival, arrival: arrival };
  }
  function statusFor(f, dateISO, today) {
    var w = windowFor(f, dateISO);
    if (!w) return { code: "nodate", label: "Pick a landing date" };
    var t = today ? new Date(today.getTime()) : new Date();
    t.setHours(0, 0, 0, 0);
    if (dayDiff(w.arrival, t) < 0) return { code: "past", label: "Landing date has passed", window: w };
    if (!w.fixed) return { code: "nofixed", label: "No fixed window — file once flights are confirmed", window: w };
    if (dayDiff(w.open, t) > 0) {
      return { code: "early", label: "Too early — opens in " + dayDiff(w.open, t) + " day(s)", window: w, daysToOpen: dayDiff(w.open, t) };
    }
    return { code: "open", label: "Open now — file by " + fmt(w.close), window: w, daysLeft: dayDiff(w.close, t) };
  }
  function needItems(f) {
    if (!f || !f.need) return [];
    var text = String(f.need).replace(/\.$/, "");
    return text.split(/,\s+(?:and\s+)?|;\s+/).map(function (x) {
      return x.replace(/^and\s+/i, "").trim();
    }).filter(Boolean).map(function (x) {
      return x.charAt(0).toUpperCase() + x.slice(1);
    });
  }
  var api = { parseDate: parseDate, addDays: addDays, dayDiff: dayDiff, fmt: fmt,
              windowFor: windowFor, statusFor: statusFor, needItems: needItems };
  root.ArrivalLock = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  if (typeof document === "undefined" || !root.FORMS) return;

  function bySlug(slug) {
    for (var i = 0; i < root.FORMS.length; i++) if (root.FORMS[i].slug === slug) return root.FORMS[i];
    return root.FORMS[0];
  }
  function optionsHTML(selected) {
    return root.FORMS.map(function (f) {
      return '<option value="' + esc(f.slug) + '"' + (f.slug === selected ? " selected" : "") + ">" +
        esc(f.flag || "") + " " + esc(f.country) + " — " + esc(f.name) + "</option>";
    }).join("");
  }
  function officialBtn(f) {
    return '<a class="btn btn-primary" href="' + esc(f.official) + '" target="_blank" rel="noopener">Go to Official Site' +
      (f.cost === "Free" ? " · FREE" : "") + "</a>";
  }
  function guideBtn(f) { return '<a class="btn btn-secondary" href="/forms/' + esc(f.slug) + '/">Read guide</a>'; }
  function verdictHTML(f, dateISO) {
    var st = statusFor(f, dateISO);
    var w = st.window;
    var dates = w && w.fixed
      ? "Window: " + fmt(w.open) + " → " + fmt(w.close) + ". "
      : (w ? "No fixed window. " : "");
    return '<div class="verdict verdict-open"><span class="badge badge-neutral">' + esc(f.country) + " · " + esc(f.name) +
      '</span><strong class="verdict-title">' + esc(st.label) + '</strong><p class="verdict-text">' +
      esc(dates + "Rule: " + f.window_text + ". Official cost: " + f.cost + ". Official site: " + f.official_label + ".") +
      '</p><div class="verdict-actions">' + officialBtn(f) + guideBtn(f) + "</div></div>";
  }

  /* ---------- multi-leg planner ---------- */
  var legsBox = document.getElementById("ml-legs");
  if (legsBox) {
    var MAX = 6;
    function legRow(slug) {
      var row = document.createElement("div");
      row.className = "cl-leg ml-leg";
      row.innerHTML = '<label class="field-label">Stop<select class="field ml-form">' + optionsHTML(slug) + "</select></label>" +
        '<label class="field-label">Landing date<input type="date" lang="en-GB" class="field ml-date"></label>' +
        '<button type="button" class="btn btn-secondary ml-remove">Remove</button>';
      row.querySelector(".ml-remove").addEventListener("click", function () {
        if (legsBox.children.length > 1) row.remove();
      });
      return row;
    }
    legsBox.appendChild(legRow("thailand-tdac"));
    legsBox.appendChild(legRow("malaysia-mdac"));
    var addBtn = document.getElementById("ml-add");
    if (addBtn) addBtn.addEventListener("click", function () {
      if (legsBox.children.length < MAX) legsBox.appendChild(legRow("singapore-sgac"));
      addBtn.disabled = legsBox.children.length >= MAX;
    });
    var buildBtn = document.getElementById("ml-build");
    var mlResult = document.getElementById("ml-result");
    var mlStops = [];
    if (buildBtn) buildBtn.addEventListener("click", function () {
      mlStops = [];
      var html = "";
      Array.prototype.forEach.call(legsBox.querySelectorAll(".ml-leg"), function (row) {
        var f = bySlug(row.querySelector(".ml-form").value);
        var date = row.querySelector(".ml-date").value;
        if (!parseDate(date)) {
          html += '<div class="verdict verdict-early"><strong class="verdict-title">' + esc(f.country) +
            '</strong><p class="verdict-text">Pick a landing date for this stop.</p></div>';
          return;
        }
        mlStops.push({ slug: f.slug, date: date });
        html += verdictHTML(f, date);
      });
      mlResult.innerHTML = html;
      var saveBtn = document.getElementById("ml-save");
      if (saveBtn) saveBtn.hidden = !mlStops.length;
    });
    var saveBtn2 = document.getElementById("ml-save");
    if (saveBtn2) saveBtn2.addEventListener("click", function () {
      var KEY = "arrival-atlas-my-trips-v1", trips = [];
      try { trips = JSON.parse(localStorage.getItem(KEY) || "[]"); } catch (e) { trips = []; }
      mlStops.forEach(function (stop) {
        trips = trips.filter(function (t) { return !(t.slug === stop.slug && t.date === stop.date); });
        trips.push({ slug: stop.slug, date: stop.date, citizen: false, ticks: [] });
      });
      trips.sort(function (a, b) { return a.date < b.date ? -1 : 1; });
      try { localStorage.setItem(KEY, JSON.stringify(trips)); } catch (e) {}
      var msg = document.getElementById("ml-save-msg");
      if (msg) msg.innerHTML = 'Saved. Open <a href="/pack/">your trip pack</a> or <a href="/#my-trips">My trips</a>.';
    });
  }

  /* ---------- compare countries ---------- */
  var ccBox = document.getElementById("cc-picks");
  if (ccBox) {
    var defaults = ["thailand-tdac", "malaysia-mdac", "singapore-sgac"];
    ccBox.innerHTML = defaults.map(function (slug, i) {
      return '<label class="field-label">Country ' + (i + 1) + (i === 2 ? " (optional)" : "") +
        '<select class="field cc-form" id="cc-form-' + i + '">' +
        (i === 2 ? '<option value="">— none —</option>' : "") + optionsHTML(slug) + "</select></label>";
    }).join("");
    function renderCompare() {
      var picks = [];
      ccBox.querySelectorAll(".cc-form").forEach(function (sel) {
        if (sel.value) picks.push(bySlug(sel.value));
      });
      var rowsDef = [
        ["Form", function (f) { return f.name + " (" + f.full + ")"; }],
        ["Status", function (f) { return f.status; }],
        ["Filing window", function (f) { return f.window_text; }],
        ["Official cost", function (f) { return f.cost; }],
        ["Citizens", function (f) { return f.citizen === "files" ? "Citizens file too" : "Citizens exempt"; }],
        ["Type · covers", function (f) { return f.type + " · " + (f.covers || []).join(", ") + " · " + f.direction; }],
        ["Since", function (f) { return f.since; }],
        ["Run by", function (f) { return f.operator; }],
        ["Official site", function (f) { return f.official_label; }]
      ];
      var html = '<div class="card table-card"><div class="table-scroll"><table class="data-table responsive"><thead><tr><th scope="col"></th>' +
        picks.map(function (f) { return '<th scope="col"><a href="/forms/' + esc(f.slug) + '/">' + esc(f.flag || "") + " " + esc(f.country) + "</a></th>"; }).join("") +
        "</tr></thead><tbody>" +
        rowsDef.map(function (r) {
          return '<tr><th scope="row">' + esc(r[0]) + "</th>" +
            picks.map(function (f) { return "<td>" + esc(r[1](f)) + "</td>"; }).join("") + "</tr>";
        }).join("") + "</tbody></table></div></div>";
      document.getElementById("cc-result").innerHTML = html;
    }
    ccBox.addEventListener("change", renderCompare);
    renderCompare();
  }

  /* ---------- deadline countdown ---------- */
  var dcForm = document.getElementById("dc-form");
  if (dcForm) {
    dcForm.innerHTML = optionsHTML("thailand-tdac");
    var dcDate = document.getElementById("dc-date");
    var dcResult = document.getElementById("dc-result");
    function renderCountdown() {
      var f = bySlug(dcForm.value);
      if (!parseDate(dcDate.value)) { dcResult.innerHTML = ""; return; }
      var st = statusFor(f, dcDate.value);
      var extra = st.code === "early"
        ? "Countdown: " + st.daysToOpen + " day(s) until your window opens."
        : st.code === "open"
          ? "Countdown: " + st.daysLeft + " day(s) left to file (landing day included)."
          : "";
      dcResult.innerHTML = verdictHTML(f, dcDate.value) +
        (extra ? '<p class="muted">' + esc(extra) + "</p>" : "");
    }
    dcForm.addEventListener("change", renderCountdown);
    dcDate.addEventListener("change", renderCountdown);
    var dcIcs = document.getElementById("dc-ics");
    if (dcIcs) dcIcs.addEventListener("click", function () {
      var f = bySlug(dcForm.value);
      var ok = !!(root.TripPack && root.TripPack.downloadICS && root.TripPack.downloadICS(f, dcDate.value, false));
      var msg = document.getElementById("dc-msg");
      if (msg) msg.textContent = ok ? "Open the downloaded calendar file to add the reminder."
        : "Pick a landing date first (fixed-window forms only).";
    });
  }

  /* ---------- document checklist ---------- */
  var docForm = document.getElementById("doc-form");
  if (docForm) {
    docForm.innerHTML = optionsHTML("thailand-tdac");
    var docResult = document.getElementById("doc-result");
    function renderDoc() {
      var f = bySlug(docForm.value);
      var items = needItems(f);
      docResult.innerHTML = '<div class="card official-box"><h2 class="section-title">' +
        esc(f.country) + " — " + esc(f.name) + ': have ready</h2><p class="muted">' + esc(f.need) + "</p>" +
        items.map(function (item, i) {
          return '<label class="citizen-line"><input type="checkbox" class="doc-tick" data-i="' + i + '"> <span>' + esc(item) + "</span></label>";
        }).join("") +
        '<p class="muted">Window: ' + esc(f.window_text) + ". Official cost: " + esc(f.cost) + ".</p>" +
        '<div class="verdict-actions">' + officialBtn(f) + guideBtn(f) + "</div></div>";
    }
    docForm.addEventListener("change", renderDoc);
    renderDoc();
    var docPrint = document.getElementById("doc-print");
    if (docPrint) docPrint.addEventListener("click", function () { window.print(); });
  }

  /* ---------- fix / dual / airline pickers ---------- */
  function picker(formId, resultId, render) {
    var sel = document.getElementById(formId);
    if (!sel) return;
    sel.innerHTML = optionsHTML("thailand-tdac");
    var out = document.getElementById(resultId);
    function go() { out.innerHTML = render(bySlug(sel.value)); }
    sel.addEventListener("change", go);
    go();
  }
  picker("fix-form", "fix-result", function (f) {
    return '<div class="verdict verdict-open"><span class="badge badge-neutral">' + esc(f.country) + " · " + esc(f.name) +
      '</span><strong class="verdict-title">Edit or correct it</strong><p class="verdict-text">' + esc(f.edit) +
      '</p><p class="verdict-text">If you forgot or were stopped: ' + esc(f.fallback) +
      '</p><div class="verdict-actions">' + officialBtn(f) + guideBtn(f) +
      '<a class="btn btn-secondary" href="/forgot-arrival-card/">Forgot your card?</a></div></div>';
  });
  picker("dual-form", "dual-result", function (f) {
    var line = f.citizen === "files"
      ? "Citizens of " + f.country + " file this too — holding that passport does not exempt you."
      : "Citizens of " + f.country + " do not file this form. Enter on that passport and this form is not yours to file.";
    return '<div class="verdict verdict-open"><span class="badge badge-neutral">' + esc(f.country) + " · " + esc(f.name) +
      '</span><strong class="verdict-title">' + esc(f.citizen === "files" ? "Citizens file too" : "Citizens exempt") +
      '</strong><p class="verdict-text">' + esc(line + " Who files: " + f.who) +
      '</p><div class="verdict-actions">' + officialBtn(f) + guideBtn(f) + "</div></div>";
  });
  picker("air-form", "air-result", function (f) {
    var required = f.req === "required";
    var line = required
      ? "This form is required. File inside its window and keep the confirmation/QR on your phone — airline staff may ask to see it at check-in, and some routes check it before boarding."
      : "This form is " + (f.req === "pilot" ? "a pilot rolling out" : "optional but faster") +
        ". Keep the confirmation if you file; paper/on-site fallback may exist — see the guide.";
    return '<div class="verdict verdict-open"><span class="badge badge-neutral">' + esc(f.country) + " · " + esc(f.name) +
      '</span><strong class="verdict-title">Show your confirmation</strong><p class="verdict-text">' +
      esc(line + " Window: " + f.window_text + ". Official cost: " + f.cost +
          ". Exact airline practice varies by route and is not stated for every airline — when in doubt, file in the window and screenshot the confirmation.") +
      '</p><div class="verdict-actions">' + officialBtn(f) + guideBtn(f) + "</div></div>";
  });
})(typeof window !== "undefined" ? window : this);
