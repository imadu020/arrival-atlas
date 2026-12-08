/* Arrival Atlas — My trips tests (Node, no dependencies).
   Run AFTER `python3 build.py`:  node tests/test_mytrips.js
   Verifies, against the REAL window.FORMS data embedded in the built
   homepage:
   1. A saved trip's checklist assembles ONLY that destination's existing
      published facts (window rule text, official address, official cost)
      for at least 3 destinations — and contains no other destination's facts.
   2. Window-open maths matches the site's verified data, including the
      December-corrected MDAC/SGAC examples (10 Dec arrival files from 8 Dec;
      30 Jun arrival files from 28 Jun).
   3. Saved trips persist through localStorage (save -> reload round-trip),
      ticks persist, duplicates replace, removal works, corrupt data is safe. */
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
assert.strictEqual(FORMS.length, 20, "expected 20 forms in site data");
const bySlug = (s) => FORMS.find((f) => f.slug === s);

/* Load mytrips.js in a sandbox with a fake localStorage, no document. */
function makeStore() {
  const data = {};
  return {
    getItem: (k) => (k in data ? data[k] : null),
    setItem: (k, v) => { data[k] = String(v); },
    removeItem: (k) => { delete data[k]; },
    _data: data,
  };
}
function loadModule(store) {
  const sandbox = { console };
  sandbox.window = sandbox;
  sandbox.localStorage = store;
  sandbox.FORMS = FORMS;
  vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(path.join(ROOT, "assets/js/mytrips.js"), "utf8"), sandbox);
  assert(sandbox.ArrivalTrips, "ArrivalTrips API not exposed");
  return sandbox.ArrivalTrips;
}

let passed = 0;
const eqJson = (a, b) => assert.strictEqual(JSON.stringify(a), JSON.stringify(b)); // vm-realm safe
function ok(name, fn) { fn(); passed++; console.log("  PASS " + name); }

/* ---------- 1. Checklist assembles only existing facts (>=3 destinations) ---------- */
const T = loadModule(makeStore());
const CASES = [
  { slug: "thailand-tdac", arrival: "2026-12-20", openISO: "2026-12-18" },
  { slug: "malaysia-mdac", arrival: "2026-12-10", openISO: "2026-12-08" },   // official example, Dec correction
  { slug: "singapore-sgac", arrival: "2026-06-30", openISO: "2026-06-28" },  // official example, Dec correction
  { slug: "new-zealand-nztd", arrival: "2026-12-20", openISO: "2026-12-19" },
];
for (const c of CASES) {
  ok("checklist for " + c.slug + " uses only its own published facts", () => {
    const f = bySlug(c.slug);
    const items = T.checklistFor(f, c.arrival, false);
    assert(items.length >= 3, "checklist should have at least 3 steps");
    const text = items.map((i) => i.title + " " + i.body).join("\n");
    // Every fact-bearing string comes verbatim from this form's own data:
    assert(text.includes(f.window_text), "window rule text must appear verbatim");
    assert(text.includes(f.official), "official URL must appear");
    assert(text.includes(f.official_label), "official label must appear");
    assert(text.includes(f.cost), "official cost must appear");
    assert(text.includes(f.name), "form name must appear");
    // No other destination's facts leak in:
    for (const other of FORMS) {
      if (other.slug === f.slug) continue;
      assert(!text.includes(other.official), "leaked official URL of " + other.slug);
      // Some destinations genuinely share the identical rule wording in the
      // site's data (e.g. Thailand & Singapore) — only a *different* text leaks.
      if (other.window_text !== f.window_text) {
        assert(!text.includes(other.window_text), "leaked window text of " + other.slug);
      }
    }
    // Window-open day matches the site's verified window data:
    const open = T.windowOpenFor(f, T.parseDate(c.arrival));
    assert.strictEqual(T.iso(open), c.openISO, "window open day for " + c.slug);
    assert(text.includes(T.fmt(open)), "checklist states the computed open day");
  });
}

ok("no-fixed-window destination (Japan) gets an honest no-window checklist", () => {
  const f = bySlug("japan-visit-japan-web");
  assert.strictEqual(T.windowOpenFor(f, T.parseDate("2026-12-20")), null);
  const text = T.checklistFor(f, "2026-12-20", false).map((i) => i.title + " " + i.body).join("\n");
  assert(text.includes("No fixed filing window"));
  assert(text.includes(f.window_text));
});

ok("citizen-exempt destination produces the no-form checklist only", () => {
  const f = bySlug("thailand-tdac");
  const items = T.checklistFor(f, "2026-12-20", true);
  assert.strictEqual(items.length, 1);
  assert(items[0].title.includes("No TDAC needed"));
});

ok("invalid input produces no checklist", () => {
  eqJson(T.checklistFor(bySlug("thailand-tdac"), "not-a-date", false), []);
  eqJson(T.checklistFor(null, "2026-12-20", false), []);
});

/* ---------- 2. Persistence ---------- */
ok("saved trips persist through a localStorage round-trip", () => {
  const store = makeStore();
  const A = loadModule(store);
  let trips = A.loadTrips();
  eqJson(trips, []);
  trips = A.addTrip(trips, { slug: "malaysia-mdac", date: "2026-12-10", citizen: false });
  trips = A.addTrip(trips, { slug: "thailand-tdac", date: "2026-12-20", citizen: false });
  trips[0].ticks = [true, false, true, false];
  assert.strictEqual(A.saveTrips(trips), true);
  // Simulate a fresh page load: new module instance, same storage.
  const B = loadModule(store);
  const back = B.loadTrips();
  assert.strictEqual(back.length, 2);
  assert.strictEqual(back[0].slug, "malaysia-mdac", "trips sorted by arrival date");
  assert.strictEqual(back[0].date, "2026-12-10");
  eqJson(back[0].ticks, [true, false, true, false]); // ticks persist
  // Checklist still assembles from the reloaded trip:
  const items = B.checklistFor(bySlug(back[0].slug), back[0].date, back[0].citizen);
  assert(items.length >= 3 && items.map((i) => i.body).join(" ").includes(bySlug("malaysia-mdac").official));
});

ok("re-saving the same destination + date replaces, not duplicates", () => {
  const A = loadModule(makeStore());
  let trips = A.addTrip([], { slug: "singapore-sgac", date: "2026-06-30", citizen: false });
  trips = A.addTrip(trips, { slug: "singapore-sgac", date: "2026-06-30", citizen: true });
  assert.strictEqual(trips.length, 1);
  assert.strictEqual(trips[0].citizen, true);
});

ok("removing a trip works and persists", () => {
  const store = makeStore();
  const A = loadModule(store);
  let trips = A.addTrip([], { slug: "thailand-tdac", date: "2026-12-20", citizen: false });
  trips = A.removeTrip(trips, "thailand-tdac", "2026-12-20");
  A.saveTrips(trips);
  eqJson(loadModule(store).loadTrips(), []);
});

ok("corrupt or blocked storage degrades safely", () => {
  const store = makeStore();
  store.setItem("arrival-atlas-my-trips-v1", "{not json");
  eqJson(loadModule(store).loadTrips(), []);
  store.setItem("arrival-atlas-my-trips-v1", JSON.stringify([{ slug: 42 }, { slug: "thailand-tdac", date: "junk" }]));
  eqJson(loadModule(store).loadTrips(), []); // malformed entries are dropped
});

console.log("\nAll " + passed + " My trips tests passed.");
