# Arrival Atlas — Enhancement + SEO/Query Pass (11 Dec 2026)

Live: https://arrival-atlas.pages.dev (verified HTTP 200 before starting) ·
Identity: royal blue #0066FF, unchanged · Ads: `assets/js/ads.js` byte-untouched,
settled slots only (728 top / results 300 / bottom 300+Native), no Popunder,
no Social Bar, no new keys, downloads stay clean (no Smartlink invented).
All completions agent-claimed, awaiting Imad's rendered-eye verdict.

**Live GSC/Bing query data: PARKED** (websites-account login unavailable).
This pass used keyword/competitor research instead — stated honestly, no
query volumes invented.

## Deep review (before building)
- Inventory: 37 sitemap pages + 404, 20 forms; baseline tests 11/11 + 16/16.
- Own-result baseline PASS (pinned MDAC 10 Dec → opens 8 Dec; SGAC 30 Jun →
  28 Jun). No release-blocking logic defect found.
- SEO defects found: form meta descriptions 198–389 chars (all 20 over
  ~165), home 183, trip pages 200–241; titles carried no search intent
  ("Window, Cost & Official Site" — nobody searches that); no HowTo/ItemList/
  WebApplication schema; no og:image:alt; form guides had no quick-answer
  block and no worked weekday example (the two things ranking competitors
  lead with); .ics block gave no on-screen preview of the dates it downloads.
- Competitors checked (search, 11 Dec): thaiholidayguide / thai-travel-guide
  TDAC guides, Wego/ExpatDen MDAC + SGAC guides, nomadpoint / earrival /
  entrycardguide country lists. They win on: "how to fill free" titles,
  quick-answer boxes, landing-weekday → filing-weekday tables, "is it a
  visa / how many days before" answers. Atlas already wins on: exact window
  calculator + .ics, scam checker, My Trips/offline pack, no account/no
  passport data. Gaps closed below are ideas only — no competitor text copied,
  no clutter added. Coverage expansion (69-country rival) remains deferred:
  each new form needs official-source verification, not bulk addition.

## Queries targeted (real intent, no volumes claimed)
- "how to fill TDAC / MDAC / SG Arrival Card free", "TDAC official site"
  → all 20 form titles/descriptions rewritten query-led.
- "how many days before arrival can I submit…", "when to file arrival card",
  "arrival card filing window calculator" → new /tools/when-to-file/.
- "is TDAC a visa", "arrival card vs visa", "arrival card vs ETA"
  → new /arrival-card-vs-visa/.
- "digital arrival cards by country", "official arrival card sites free"
  → /forms/ + /official-links/ titles, ItemList schema.
- "if I land on Monday when do I file" → weekday table on every windowed
  guide (17), honest no-window text on Japan/China/Dominican Republic.

## Changes shipped
1. **New tool: /tools/when-to-file/** — pick form + landing date (+citizen
   toggle): exact window-open day, too-early/open/past status with day
   count, copyable filing summary, .ics calendar reminder. Deep-linkable
   (`?form=thailand-tdac`) from every guide's quick-answer box. All-forms
   "how early it opens" table + FAQ. WebApplication + FAQPage schema.
2. **New guide: /arrival-card-vs-visa/** — side-by-side table (job, clock,
   cost, frequency, examples), order-to-sort steps, FAQ schema. Generic
   definitions only; no new foreign-government claims.
3. **All 20 form guides**: white quick-answer card in the first screen
   (free? / when? / who? / where? + calculator link + disclaimer),
   landing-weekday → earliest-filing-weekday table counted from the
   verified `open_days` (hour-based rules flagged), query-led H2s
   ("How to fill the X — step by step"), HowTo schema from the existing
   verified steps, internal links to calculator/scam-checker/checklist/
   vs-visa, visible "general information only" line.
4. **SEO fixes sitewide**: every title ≤62 chars, every indexable meta
   description 110–165 chars (was up to 389), og/twitter image alt,
   ItemList on /forms/ + /compare/, WebApplication on tool pages,
   sitemap regenerated exact (38 URLs, /pack/ still excluded+noindex),
   robots unchanged and correct, canonical/OG already present verified,
   zero broken internal links, one H1 per page, JSON-LD parses everywhere.
5. **Own-result upgrade**: form-page .ics block now shows a live preview
   ("Your filing window: Fri 18 Dec 2026 → Sun 20 Dec 2026. Opens in N
   days.") computed by the same `windowOpenFor` maths the download uses —
   preview and file cannot disagree. Calculator, copy summary and .ics
   likewise share one compute path.
6. Internal linking: home tool grid + tools index (now honestly "three
   tools"), footer links to both new pages. Service worker cache v2 +
   when.js precached. Mobile: quick-answer grid collapses to 2 cols,
   ≥44px targets and 16px inputs preserved, tables scroll in wrappers.
   Halal scan clean (one pre-existing customs-declaration mention of
   alcohol on the NZTD guide — a declaration fact, not promotion).

## Verification evidence
- `node tests/test_when.js` (new, 5 groups): pinned windows MDAC/SGAC/
  TDAC/Taiwan; all six states; calculator = copy summary = .ics DTSTART
  for all 20 forms × 3 dates; weekday tables (TDAC Mon→Sat, Taiwan
  Mon→Tue); sitemap/titles/descs/H1/JSON-LD/canonical sitewide. PASS.
- Existing suites still PASS: test_mytrips 11/11, test_trippack 16/16.
  ui_smoke SKIP (jsdom not installed in VM) — rendered-device pass owed.
- Build: 39 pages + 404. Ads diff: 0 lines.

## Top how-to queries for the tutorial-video lane
1. How to fill the Thailand TDAC free on the official site (and when)
2. How to submit the Malaysia MDAC free — the 3-day window explained
3. How to submit the SG Arrival Card free before flying to Singapore
4. How many days before arrival can you file an arrival card? (calculator)
5. Is the TDAC a visa? Arrival card vs visa vs ETA explained
6. How to spot a fake arrival-card site that charges for a free form

## Deferrals (honest, ranked)
1. Coverage expansion beyond 20 forms — needs per-form official-source
   verification programme (unchanged from 8 Dec).
2. Live GSC/Bing query data — parked on websites login; re-run targeting
   with real queries when available.
3. Rendered-device mobile pass + Imad's rendered-eye verdict.
4. Per-form og:images (one shared honest og-image now); multilingual guides.

## Commit / live / IndexNow
- Commit: 7f2762c99734be3af7f62caa7a9f0ab1eacc1b22 (main, pushed, ls-remote verified; this record updated in a follow-up docs commit)
- Live URLs: https://arrival-atlas.pages.dev/tools/when-to-file/ ·
  https://arrival-atlas.pages.dev/arrival-card-vs-visa/ · all 20 guides.
- IndexNow: 38 sitemap URLs submitted 11 Dec — api.indexnow.org HTTP 200, bing.com/indexnow HTTP 200 (first attempt dropped, retry succeeded). Live-verified 200 with new content: /, /tools/when-to-file/, /arrival-card-vs-visa/, TDAC + MDAC guides, /tools/, sitemap (38 URLs), when.js.
