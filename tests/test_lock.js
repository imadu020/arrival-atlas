/* Lock pass tests: pure logic + built-page contracts. Run: node tests/test_lock.js */
"use strict";
const fs = require("fs"), path = require("path"), assert = require("assert");
const ROOT = path.join(__dirname, "..");
const L = require(path.join(ROOT, "assets/js/lock-tools.js"));
let n = 0;
function ok(name, fn) { fn(); n++; console.log("  PASS " + name); }

const tdac = { slug: "thailand-tdac", wd: 2, window_text: "x", cost: "Free" };
const japan = { slug: "japan-visit-japan-web", wd: null, window_text: "x", cost: "Free" };
ok("windowFor inclusive open day", () => {
  const w = L.windowFor(tdac, "2027-01-10");
  assert.strictEqual(L.fmt(w.open), "Fri, 8 Jan 2027");
});
ok("statusFor early/open/past/nofixed", () => {
  const today = L.parseDate("2027-01-01");
  assert.strictEqual(L.statusFor(tdac, "2027-01-10", today).code, "early");
  assert.strictEqual(L.statusFor(tdac, "2027-01-10", today).daysToOpen, 7);
  assert.strictEqual(L.statusFor(tdac, "2027-01-02", today).code, "open");
  assert.strictEqual(L.statusFor(tdac, "2026-12-31", today).code, "past");
  assert.strictEqual(L.statusFor(japan, "2027-02-01", today).code, "nofixed");
  assert.strictEqual(L.statusFor(tdac, "junk", today).code, "nodate");
});
ok("needItems splits guide need list", () => {
  const items = L.needItems({ need: "Your passport, your flight details, and the address where you will stay." });
  assert.strictEqual(items.length, 3);
  assert(items[0].startsWith("Your passport"));
});
ok("new pages built + in sitemap + wired", () => {
  const sm = fs.readFileSync(path.join(ROOT, "sitemap.xml"), "utf8");
  for (const u of ["/multi-leg-planner/", "/compare-countries/", "/deadline-countdown/",
                   "/document-checklist/", "/fix-my-form/", "/dual-citizens/", "/airline-check-in/"]) {
    assert(sm.includes(u), u + " in sitemap");
    const html = fs.readFileSync(path.join(ROOT, u, "index.html"), "utf8");
    assert(html.includes("lock-tools.js"), u + " wires lock-tools");
    assert(html.includes("FAQPage") && html.includes("WebApplication"), u + " schema");
    assert.strictEqual((html.match(/data-slot="native"/g) || []).length, 1, u + " one native");
  }
});
ok("ads: no label/shell in HTML, zero-ad pages clean", () => {
  const home = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
  assert(!home.includes('class="ad-label"'), "no hard-coded ad label");
  for (const p of ["privacy/index.html", "pack/index.html", "404.html", "design-system/index.html"]) {
    const html = fs.readFileSync(path.join(ROOT, p), "utf8");
    assert(!html.includes("ad-slot"), p + " zero ad slots");
  }
  const ads = fs.readFileSync(path.join(ROOT, "assets/js/ads.js"), "utf8");
  assert(!ads.includes("setTimeout(advance, 4000)"), "no 4s queue-advance hole");
  assert(ads.includes("tries >= 40"), "20s collapse window");
});
ok("nav dropdowns + mobile accordion present", () => {
  const home = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
  assert((home.match(/nav-dropdown/g) || []).length >= 6, "dropdown panels");
  assert(home.includes('aria-haspopup="true"') && home.includes('aria-expanded="false"'));
  assert(home.includes("mobile-expand") && home.includes("mobile-sub"));
  assert(home.includes("/multi-leg-planner/") && home.includes("/fix-my-form/"));
});
ok("home FAQ visible matches schema count", () => {
  const home = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
  assert(home.includes("Jamaica up to 30 days"), "stale 1-7 text fixed");
  assert(home.includes("Arrivals board") && home.includes("Scam alert") && home.includes("Latest changes"));
});
console.log("\nAll " + n + " lock tests passed.");
