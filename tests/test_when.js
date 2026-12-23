/* Arrival Atlas — 11 Dec 2026 enhancement tests (Node, no dependencies).
   Run AFTER `python3 build.py`:  node tests/test_when.js
   Own-result: the when-to-file calculator, the copy summary and the .ics
   must all agree with the pinned window maths; weekday tables, titles,
   meta descriptions, JSON-LD and sitemap are checked on the built pages. */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const assert = require("assert");
const ROOT = path.join(__dirname, "..");
const html = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
const m = html.match(/window\.FORMS=(\[.*?\]);<\/script>/s);
assert(m, "window.FORMS not found — run python3 build.py first");
const FORMS = JSON.parse(m[1]);
const bySlug = (s) => FORMS.find((f) => f.slug === s);

const sandbox = { console };
sandbox.window = sandbox;
sandbox.FORMS = FORMS;
sandbox.localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
vm.createContext(sandbox);
for (const f of ["mytrips.js", "trippack.js", "when.js"]) {
  vm.runInContext(fs.readFileSync(path.join(ROOT, "assets/js", f), "utf8"), sandbox, { filename: f });
}
const W = sandbox.WhenToFile, T = sandbox.ArrivalTrips, P = sandbox.TripPack;
let n = 0;
function ok(name, fn) { fn(); n++; console.log("  PASS " + name); }

ok("pinned windows: MDAC 10 Dec -> 8 Dec, SGAC 30 Jun -> 28 Jun, TDAC/Taiwan inclusive", () => {
  assert.strictEqual(W.iso(W.compute(bySlug("malaysia-mdac"), "2026-12-10", false, "2026-12-01").open), "2026-12-08");
  assert.strictEqual(W.iso(W.compute(bySlug("singapore-sgac"), "2026-06-30", false, "2026-06-01").open), "2026-06-28");
  assert.strictEqual(W.iso(W.compute(bySlug("thailand-tdac"), "2026-12-20", false, "2026-12-01").open), "2026-12-18");
  assert.strictEqual(W.iso(W.compute(bySlug("taiwan-twac"), "2026-10-07", false, "2026-09-01").open), "2026-10-01");
});
ok("states: too-early / open / past / citizen-exempt / no-window / invalid date", () => {
  const mdac = bySlug("malaysia-mdac");
  assert.strictEqual(W.compute(mdac, "2026-12-20", false, "2026-12-11").state, "too-early");
  assert.strictEqual(W.compute(mdac, "2026-12-12", false, "2026-12-11").state, "open");
  assert.strictEqual(W.compute(mdac, "2026-12-01", false, "2026-12-11").state, "past");
  assert.strictEqual(W.compute(mdac, "2026-12-20", true, "2026-12-11").state, "citizen-exempt");
  assert.strictEqual(W.compute(bySlug("japan-visit-japan-web"), "2026-12-20", false, "2026-12-11").state, "no-window");
  assert.strictEqual(W.compute(mdac, "2026-02-30", false, "2026-12-11").state, "no-date");
  assert.strictEqual(W.compute(bySlug("singapore-sgac"), "2026-12-20", true, "2026-12-11").citizenFiles, true);
});
ok("calculator, copy summary and .ics agree for every form x 3 dates", () => {
  for (const f of FORMS) for (const d of ["2026-12-20", "2027-01-03", "2027-02-28"]) {
    const r = W.compute(f, d, false, "2026-12-11");
    const ics = P.icsForTrip(f, d, false, new Date("2026-12-11T00:00:00Z"));
    assert(ics, f.slug + " ics");
    const dt = ics.match(/DTSTART;VALUE=DATE:(\d{8})/)[1];
    const expect = (r.open ? W.iso(r.open) : d).replace(/-/g, "");
    assert.strictEqual(dt, expect, f.slug + " " + d);
    const sum = W.summary(r);
    assert(sum.includes(f.official) && sum.includes(f.cost), f.slug + " summary facts");
    if (r.openText) assert(sum.includes(r.openText) && sum.includes(r.arrivalText), f.slug + " summary dates");
    const viaTrips = T.windowOpenFor(f, T.parseDate(d));
    assert.strictEqual(viaTrips ? T.iso(viaTrips) : null, r.open ? W.iso(r.open) : null, f.slug + " maths");
  }
});
ok("weekday tables on built guides match open_days (TDAC Mon->Sat, Taiwan Mon->Tue)", () => {
  const tdac = fs.readFileSync(path.join(ROOT, "forms/thailand-tdac/index.html"), "utf8");
  assert(tdac.includes("<tr><td>Monday</td><td>Saturday</td>"), "TDAC weekday row");
  assert(tdac.includes("Quick answer — TDAC") && tdac.includes("Free?"), "TDAC quick answer");
  const tw = fs.readFileSync(path.join(ROOT, "forms/taiwan-twac/index.html"), "utf8");
  assert(tw.includes("<tr><td>Monday</td><td>Tuesday</td>"), "Taiwan weekday row");
  const jp = fs.readFileSync(path.join(ROOT, "forms/japan-visit-japan-web/index.html"), "utf8");
  assert(jp.includes("no fixed filing window to count back from"), "Japan honest no-window");
});
ok("new pages built, in sitemap, wired; titles/descs in bounds; JSON-LD parses sitewide", () => {
  const sm = fs.readFileSync(path.join(ROOT, "sitemap.xml"), "utf8");
  for (const u of ["/tools/when-to-file/", "/arrival-card-vs-visa/"]) assert(sm.includes(u), u + " in sitemap");
  const when = fs.readFileSync(path.join(ROOT, "tools/when-to-file/index.html"), "utf8");
  assert(when.includes('id="wf-form"') && when.includes("when.js") && when.includes("WebApplication"));
  const vs = fs.readFileSync(path.join(ROOT, "arrival-card-vs-visa/index.html"), "utf8");
  assert(vs.includes("Arrival card vs visa vs ETA") && vs.includes("FAQPage"));
  const pages = [];
  (function walk(d) { for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (e.name === ".git" || e.name === "tests") continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p); else if (e.name.endsWith(".html")) pages.push(p);
  } })(ROOT);
  assert(pages.length >= 40, "page count " + pages.length);
  for (const p of pages) {
    const s = fs.readFileSync(p, "utf8");
    const unesc = (x) => x.replace(/&amp;/g, "&").replace(/&#x27;/g, "'").replace(/&quot;/g, '"');
    const t = unesc(s.match(/<title>(.*?)<\/title>/s)[1]);
    const d = unesc(s.match(/name="description" content="(.*?)"/s)[1]);
    assert(t.length <= 62, p + " title " + t.length);
    if (!p.endsWith("404.html")) assert(d.length >= 110 && d.length <= 165, p + " desc " + d.length);
    assert.strictEqual((s.match(/<h1[ >]/g) || []).length, 1, p + " one h1");
    for (const j of s.matchAll(/application\/ld\+json">(.*?)<\/script>/gs)) JSON.parse(j[1]);
    if (!p.endsWith("404.html") && !p.includes("/pack/")) assert(s.includes('rel="canonical"'), p + " canonical");
  }
});
console.log("\nAll " + n + " when-to-file / SEO tests passed.");
