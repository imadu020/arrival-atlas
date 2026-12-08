# Arrival Atlas — Deep Review + Masterpiece Build (8 Dec 2026)

Programme #25. Live: https://arrival-atlas.pages.dev · Identity: royal blue #0066FF.
Method: Phase 1 deep review (4 parallel workers: inventory/counts, stranger walk +
own-result probes, official-source fact verification, competitors/SEO/ads) →
Phase 2 six-axis build. Facts live only in `build.py` (FORMS data); all pages are
generated — every fix below was made in `build.py` / `assets/` and regenerated.

## Phase 1 — Deep review

**Inventory (verified):** 38 HTML files = 37 sitemap pages + 404; sitemap set ==
repo set; all 37 URLs live HTTP 200. 20 forms (SE Asia 8, East Asia 4, South Asia 2,
Oceania 1, Caribbean 5); required 16 / optional 3 / pilot 1; 19 free + Aruba's fee.
Headline counts (20 forms, 20 official addresses, trip counts) all TRUE.

**Own-result test — PASS, no release-blocking logic defect.** Independent probes
(24 logic + 23 DOM checks): filing-window maths matched both pinned official
examples (MDAC 10 Dec → from 8 Dec; SGAC 30 Jun → from 28 Jun), month/leap
boundaries, arrival=today/past states; Trip Pack items exactly equal the on-screen
My Trips checklist (titles, order); .ics dates match the checker; scam-checker
verdicts correct incl. subdomain-lookalike attack → Not official; TDAC $69.99 →
"Pure markup". Baseline tests: mytrips 11/11, trippack 16/16, ui_smoke PASS (jsdom).

**Fact verification (official government sources only) — 9 corrections needed:**
Maldives departure declaration (discontinued 15 Aug 2024, site required it);
Taiwan window 3d→7d (NIA widened 15 Jul 2026); Singapore who-files sentence
(residents-by-air wrongly told automated lanes replace the card); South Korea
K-ETA "exempts completely" (visa-entry holders must still file); Vietnam PAI
pilot airports 1→5; Japan filing service is vjw.digital.go.jp (site called every
other address a copy); Curaçao invented 24h general deadline; Aruba repeat-fee
rule stale; Cambodia who-files scope. No fee invented anywhere; all 20 official
URLs are the genuine government domains. Unverifiable (kept honest, not counted
wrong): Cuba window (official sources conflict 48h/72h/7d — site's 72h is the
safe middle), India OCI change date, Cambodia GDI's own wording (JS-only portal).

**False claims on the site itself:** homepage stat "US$0 — official cost of every
form" (contradicts the site's own Aruba exception); compare lede "twenty different
clocks" (five window regimes); Caribbean "two departure-form countries" tip;
NZTD "More forms in Oceania" heading over 19 non-Oceania forms; "a dozen more
countries" (actually 16).

**Stranger-walk defects:** D1 NO country search existed anywhere (only a
20-option select); D2 sub-44px touch targets (tick boxes 20px, nav ~37px);
D3 invalid dates rolled over silently (2026-02-30 → 2 Mar) in 3 files; D4
price-checker wiring nested inside the scam-checker check; D5 scam-checker
edge messages (official parent domains, garbage input).

**Competitors** (ArrivalCardFinder 69 countries, iVisa, Sherpa, VisaHQ, Timatic,
Visamundi): Atlas wins on free/no-account/no-passport-data, exact window
calculator + .ics, My Trips + offline Trip Pack, scam checker (unique). Loses on
coverage, guide depth, nationality dimension, reminders, languages, distribution.

**SEO defects:** 404 indexable with self-canonical; meta descriptions truncated
mid-word with "…" on home + all 20 guides + region pages; titles 68–86 chars;
Twitter tags card-only; sitemap lastmod stale; /pack/ indexable in sitemap;
homepage FAQPage schema duplicating /faq/; stray closing tags on homepage.
**Ads:** Adsterra 3 slots (page-top 728×90, page-bottom 300×250 + Native in the
same slot, results 300×250) + footer Sponsored direct link; NO popunder/social
bar (settled — untouched); zero CLS reserves; ads.js loaded on pack/404 with no
slots; GA4 undisclosed on the privacy page.

## Phase 2 — Six-axis build

1. **Interface:** the hero now carries a real **country/form search** (the working
   product, first screen) alongside the filing-window checker: type a country,
   form name or acronym ("MDAC", "malaysia digital arrival card", "curacao" —
   accent-folded, ranked, keyboard-navigable, honest empty state) → the traveller's
   own destination guide. Same search on /forms/. Arrivals-board identity and
   #0066FF unchanged.
2. **Animation:** one motion system — single `--ease: cubic-bezier(.2,.7,.2,1)`
   token routes all transitions (transform/opacity only; zero layout-property
   transitions, zero keyframes); scroll-reveal (.reveal, IntersectionObserver,
   JS-fail-safe: content visible without JS) on the homepage bands;
   `prefers-reduced-motion` disables everything.
3. **Working:** all 9 fact corrections applied at source (incl. checker data:
   Taiwan `window_days` 7; Singapore/Cambodia citizen status corrected to "files"
   so the checker agrees with the corrected pages); **coordinator catch — two
   inclusive-window off-by-ones**: Taiwan (official FAQ example: arrive 7 Oct →
   submit from 1 Oct) and Thailand TDAC (official manual: "within 3 days …
   including the date of arrival") now carry `open_days` 6 and 2, so checker,
   board, My Trips and .ics all open on the true day; the two repo test
   expectations that encoded the old TDAC day were corrected with them. CHANGES
   log gained the Taiwan widening (15 Jul 2026) and Maldives discontinuation
   (15 Aug 2024) entries; corrected forms carry "Checked on 8 December 2026",
   others keep their true earlier dates. D3 date validation, D4 wiring, D5
   messages fixed; search.js matcher sanity-checked 27/27 (incl. all Worker-B
   scam verdicts unchanged).
4. **Mobile (release-blocking):** every target ≥44px hit area (tick labels 44×44,
   citizen row ≥44px, nav ≈47px, remove buttons ≥44px, board rows ≥44px, form-page
   date input 48px/16px); all inputs/selects ≥44px at 16px (no iOS zoom); 728×90
   slot capped to viewport width with `overflow-x:clip` guard; all 27 data tables
   already scroll inside wrappers — verified by CSS arithmetic at 360/390/412
   (no layout engine in this VM; rendered-device pass remains owner-browser-owed).
5. **SEO:** 404 → noindex + canonical removed; full untruncated descriptions
   everywhere; titles ≤62 chars sitewide; full Twitter title/description/image;
   sitemap lastmod = build date; /pack/ noindex + out of sitemap (36 URLs);
   homepage FAQPage duplication removed (teaser links to /faq/); stray tags fixed
   (parser pass: zero errors); `dateModified` added to WebPage schema. Coordinator
   probe: 22/22 (search markup live in output, JSON-LD parses on every page,
   Taiwan/Maldives content, sitemap, 404/pack hygiene).
6. **Ads (best places, settled formats/keys untouched):** CLS reserves on the
   slot elements (top 110px, results 270px, bottom 390px incl. bounded native
   reserve; reserves collapse with the existing unfilled-slot removal); tool
   pages' top slot moved below the tool; homepage results slot moved directly
   under the checker verdict; pack/404 no longer load ads.js and the 404 lost
   the Sponsored footer link; privacy page now discloses GA4 + Adsterra. The
   footer Sponsored link and .ics downloads are exactly as settled (downloads
   were verified clean — no Smartlink wired to them, none invented).

**Tests after build:** test_mytrips.js 11/11 · test_trippack.js 16/16 ·
ui_smoke.js PASS · build clean (37 pages + 404).

## Honest deferrals (ranked)
1. **Coverage expansion** (69-country rival): Jamaica C5, Brunei, Sri Lanka,
   Colombia Check-MIG etc. — each new form needs the same official-source
   verification as this pass; a programme of its own, not bulk-added unverified.
2. Guide depth (step-by-step per form, family/group rules, common mistakes) —
   content programme per form.
3. Nationality-aware checking beyond the citizen toggle; window-open email
   reminders (needs a backend/opt-in the static site deliberately lacks);
   multilingual top guides; per-form og:images (one shared honest og-image now).
4. Cuba window and Cambodia who-files remain as official sources leave them —
   contested/unverifiable, flagged on the record, nothing invented.
5. Rendered-device mobile pass + owner's rendered-eye verdict still owed
   (sandbox has no layout engine).
