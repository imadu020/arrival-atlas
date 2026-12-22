/* Arrival Atlas — Wave C tests (Node, no dependencies).
   Run AFTER `python3 build.py`:  node tests/test_trippack.js
   Verifies, against the REAL window.FORMS data embedded in the built pages:
   1. .ics dates equal the pinned window maths (MDAC 10 Dec 2026 arrival ->
      DTSTART 20261208; SGAC 30 Jun 2026 -> 20260628), the event text carries
      the form's own verbatim window_text, no-window forms land on the
      arrival day, and citizen-exempt trips produce no calendar file.
   2. The trip pack for a saved trip contains EXACTLY the checklist items
      the on-screen My Trips checklist shows for the same trip (same
      checklistFor output, item for item), plus the trip's window dates.
   3. The service worker precache list includes the pack route + the shell
      assets the pack needs, and the built pack page wires the pack scripts. */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const assert = require("assert");

const ROOT = path.join(__dirname, "..");
const html = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
const m = html.match(/window\.FORMS=(\[.*?\]);<\/script>/s);
assert(m, "window.FORMS data not found in built index.html — run python3 build.py first");
const FORMS = JSON.parse(m[1]);
const bySlug = (s) => FORMS.find((f) => f.slug === s);

function makeStore() {
  const data = {};
  return {
    getItem: (k) => (k in data ? data[k] : null),
    setItem: (k, v) => { data[k] = String(v); },
    removeItem: (k) => { delete data[k]; },
    _data: data,
  };
}
function loadModules(store) {
  const sandbox = { console };
  sandbox.window = sandbox;
  sandbox.localStorage = store;
  sandbox.FORMS = FORMS;
  vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(path.join(ROOT, "assets/js/mytrips.js"), "utf8"), sandbox);
  vm.runInContext(fs.readFileSync(path.join(ROOT, "assets/js/trippack.js"), "utf8"), sandbox);
  assert(sandbox.ArrivalTrips, "ArrivalTrips API not exposed");
  assert(sandbox.TripPack, "TripPack API not exposed");
  return sandbox;
}

let passed = 0;
const eqJson = (a, b) => assert.strictEqual(JSON.stringify(a), JSON.stringify(b));
function ok(name, fn) { fn(); passed++; console.log("  PASS " + name); }

const S = loadModules(makeStore());
const T = S.ArrivalTrips, P = S.TripPack;
const NOW = new Date(2026, 11, 1, 9, 0, 0);

/* ---------- 1. .ics dates = pinned window maths ---------- */
const ICS_CASES = [
  { slug: "malaysia-mdac", arrival: "2026-12-10", start: "20261208", end: "20261211" }, // Dec correction
  { slug: "singapore-sgac", arrival: "2026-06-30", start: "20260628", end: "20260701" }, // Dec correction
  { slug: "thailand-tdac", arrival: "2026-12-20", start: "20261218", end: "20261221" },
  { slug: "new-zealand-nztd", arrival: "2026-12-20", start: "20261219", end: "20261221" },
];
for (const c of ICS_CASES) {
  ok(".ics for " + c.slug + " opens on the pinned window-open day", () => {
    const f = bySlug(c.slug);
    const ics = P.icsForTrip(f, c.arrival, false, NOW);
    assert(typeof ics === "string" && ics.startsWith("BEGIN:VCALENDAR"), "valid VCALENDAR");
    assert(ics.includes("DTSTART;VALUE=DATE:" + c.start), "DTSTART must be the window-open day " + c.start);
    assert(ics.includes("DTEND;VALUE=DATE:" + c.end), "DTEND (exclusive) must cover the arrival day");
    assert(ics.includes(f.window_text.replace(/,/g, "\\,")), "event text carries the verbatim window rule");
    assert(ics.includes(f.official), "event text carries the official address");
    assert(ics.endsWith("\r\n") && !/[^\r]\n/.test(ics.replace(/\r\n/g, "")), "CRLF line endings throughout");
    // The .ics start must be exactly the checklist's own window-open day:
    const open = T.windowOpenFor(f, T.parseDate(c.arrival));
    assert.strictEqual(P.icsDate(open), c.start, "ics start == windowOpenFor result");
  });
}

ok("no-fixed-window form (Japan) gets an arrival-day deadline event, honestly worded", () => {
  const f = bySlug("japan-visit-japan-web");
  const ics = P.icsForTrip(f, "2026-12-20", false, NOW);
  assert(ics.includes("DTSTART;VALUE=DATE:20261220"));
  assert(ics.includes("No fixed filing window"));
  assert(ics.includes(f.window_text.replace(/,/g, "\\,")));
});

ok("citizen-exempt and invalid trips produce no calendar file", () => {
  assert.strictEqual(P.icsForTrip(bySlug("malaysia-mdac"), "2026-12-10", true, NOW), null);
  assert.strictEqual(P.icsForTrip(bySlug("malaysia-mdac"), "junk", false, NOW), null);
  assert.strictEqual(P.icsForTrip(null, "2026-12-10", false, NOW), null);
});

/* ---------- 2. Trip pack == on-screen checklist, item for item ---------- */
const PACK_CASES = [
  { slug: "malaysia-mdac", date: "2026-12-10", citizen: false, openISO: "2026-12-08" },
  { slug: "singapore-sgac", date: "2026-06-30", citizen: false, openISO: "2026-06-28" },
  { slug: "thailand-tdac", date: "2026-12-20", citizen: false, openISO: "2026-12-18" },
  { slug: "japan-visit-japan-web", date: "2026-12-20", citizen: false, openISO: null },
  { slug: "thailand-tdac", date: "2026-12-20", citizen: true, openISO: "2026-12-18" },
];
for (const c of PACK_CASES) {
  ok("trip pack for " + c.slug + " (" + c.date + ") matches the on-screen checklist exactly", () => {
    const f = bySlug(c.slug);
    const trip = { slug: c.slug, date: c.date, citizen: c.citizen, ticks: [] };
    const pack = P.packForTrip(f, trip);
    assert(pack, "pack built");
    eqJson(pack.items, T.checklistFor(f, c.date, c.citizen)); // EXACTLY the same items
    assert.strictEqual(pack.arrivalISO, c.date);
    assert.strictEqual(pack.openISO, c.openISO, "pack window-open date = pinned maths");
    assert.strictEqual(pack.country, f.country);
    assert.strictEqual(pack.window_text, f.window_text);
    assert.strictEqual(pack.official, f.official);
  });
}

ok("trip pack refuses unknown trips", () => {
  assert.strictEqual(P.packForTrip(null, { slug: "x", date: "2026-12-10" }), null);
  assert.strictEqual(P.packForTrip(bySlug("malaysia-mdac"), { slug: "malaysia-mdac", date: "junk" }), null);
});

/* ---------- 3. Offline wallet: SW cache list + pack page wiring ---------- */
ok("service worker precaches the pack route and every asset the pack needs", () => {
  const sw = fs.readFileSync(path.join(ROOT, "sw.js"), "utf8");
  for (const need of ["/pack/", "/", "/assets/css/style.css?v=figma23dec-feat1", "/assets/js/mytrips.js?v=figma23dec-feat1",
                      "/assets/js/trippack.js?v=figma23dec-feat1", "/assets/js/checker.js?v=figma23dec-feat1", "/site.webmanifest"]) {
    assert(sw.includes('"' + need + '"'), "SW SHELL must include " + need);
  }
  assert(sw.includes("addEventListener(\"fetch\""), "SW handles fetches");
  assert(sw.includes("addEventListener(\"install\""), "SW installs a precache");
  assert(sw.includes("skipWaiting"), "SW skips waiting on install");
  assert(sw.includes("clients.claim"), "SW claims clients on activate");
  assert(sw.includes("arrival-atlas-v7-figma23dec-feat1"), "SW version bumped for feature pass");
});

ok("built pack page exists, wires the pack scripts and prints one pack per trip", () => {
  const pack = fs.readFileSync(path.join(ROOT, "pack/index.html"), "utf8");
  assert(pack.includes('id="pack-list"'), "pack list container present");
  assert(pack.includes("/assets/js/mytrips.js"), "pack page loads the trips store");
  assert(pack.includes("/assets/js/trippack.js"), "pack page loads the pack renderer");
  assert(pack.includes("window.FORMS="), "pack page carries the published FORMS facts");
});

ok("form pages with a window carry the .ics block; no-window pages do not", () => {
  const mdac = fs.readFileSync(path.join(ROOT, "forms/malaysia-mdac/index.html"), "utf8");
  assert(mdac.includes('fp-ics') && mdac.includes('data-form-slug="malaysia-mdac"'));
  assert(mdac.includes(bySlug("malaysia-mdac").window_text), "block quotes the verbatim rule");
  assert(mdac.includes("/assets/js/trippack.js"));
  assert(mdac.includes("/assets/js/mytrips.js"), "form page loads the shared window-maths module");
  const japan = fs.readFileSync(path.join(ROOT, "forms/japan-visit-japan-web/index.html"), "utf8");
  assert(!japan.includes("fp-ics"), "no-window form page gets no .ics block");
  assert(!japan.includes("trippack.js"), "no-window form page loads no extra script");
});

ok("homepage wires My Trips pack + .ics buttons and the pack script", () => {
  assert(html.includes("/assets/js/trippack.js"), "homepage loads trippack.js");
  const mt = fs.readFileSync(path.join(ROOT, "assets/js/mytrips.js"), "utf8");
  assert(mt.includes("/pack/?t="), "each saved trip links its printable pack");
  assert(mt.includes("mt-ics"), "each saved trip gets a calendar download button");
});

console.log("\nAll " + passed + " Wave C tests passed.");
