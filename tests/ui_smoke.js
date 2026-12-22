/* Arrival Atlas — My trips UI smoke test (optional; needs jsdom).
   Run:  node tests/ui_smoke.js     (skips cleanly when jsdom is not installed)
   Loads the BUILT homepage in a real DOM, runs checker.js + mytrips.js,
   then drives the genuine flow: pick Malaysia + 10 Dec 2027 arrival ->
   checker shows the corrected 8 Dec window-open day -> Save -> trip renders
   with its checklist -> tick a step (persists) -> remove (persists). */
"use strict";
let JSDOM;
try { JSDOM = require("jsdom").JSDOM; }
catch (e) { console.log("SKIP ui_smoke: jsdom not installed (npm i --no-save jsdom to run)"); process.exit(0); }
const fs = require("fs");
const path = require("path");
const assert = require("assert");
const ROOT = path.join(__dirname, "..");
const html = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
const dom = new JSDOM(html, { url: "https://arrival-atlas.pages.dev/", runScripts: "outside-only", pretendToBeVisual: true });
const w = dom.window;
w.HTMLElement.prototype.scrollIntoView = function () {};
w.eval(html.match(/window\.FORMS=\[.*?\];<\/script>/s)[0].replace(/<\/script>$/, ""));
for (const f of ["assets/js/checker.js", "assets/js/mytrips.js"]) {
  w.eval(fs.readFileSync(path.join(ROOT, f), "utf8"));
}
const sel = w.document.getElementById("ck-form");
const date = w.document.getElementById("ck-date");
assert.strictEqual(sel.options.length, 20, "checker populated with 20 forms");
sel.value = "malaysia-mdac"; sel.dispatchEvent(new w.Event("change"));
date.value = "2027-12-10"; date.dispatchEvent(new w.Event("change"));
w.document.getElementById("ck-form-el").dispatchEvent(new w.Event("submit", { bubbles: true, cancelable: true }));
const res = w.document.getElementById("ck-result").textContent;
assert(res.includes("8 Dec 2027"), "checker shows corrected MDAC open day (8 Dec)");
w.document.getElementById("ck-save").click();
const KEY = "arrival-atlas-my-trips-v1";
const stored = JSON.parse(w.localStorage.getItem(KEY));
assert.strictEqual(stored.length, 1); assert.strictEqual(stored[0].slug, "malaysia-mdac");
const list = w.document.getElementById("mt-list");
assert(list.textContent.includes("Malaysia — MDAC"), "trip rendered");
assert(list.textContent.includes("imigresen-online.imi.gov.my"), "official address in checklist");
assert(list.textContent.includes("8 Dec 2027"), "window open day in checklist");
assert.strictEqual(w.document.getElementById("mt-empty").style.display, "none", "empty note hidden");
const box = list.querySelector(".mt-tick input");
box.checked = true; box.dispatchEvent(new w.Event("change"));
assert.strictEqual(JSON.parse(w.localStorage.getItem(KEY))[0].ticks[0], true, "tick persisted");
list.querySelector(".mt-remove").click();
assert.strictEqual(JSON.parse(w.localStorage.getItem(KEY)).length, 0, "remove persisted");
console.log("UI SMOKE PASS: save -> render -> tick -> remove all work in a real DOM.");
