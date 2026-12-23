/* Arrival Atlas — offline trip wallet service worker (Wave C, 7 Dec 2026).
   Scope: the whole origin (this file is served from /). It precaches the app
   shell plus the trip-pack route (/pack/) and the scripts the pack needs, so
   after ONE online visit a traveller can open their saved trip pack and
   checklist with no connection — the trips themselves live in localStorage
   on the same origin and are read locally by the pack page.
   Strategy: navigations and JS/CSS are network-first (a deploy shows on
   the next load; cache is only the offline fallback, matched exactly so
   ?v= cache-busting works). Images are cache-first. install calls
   skipWaiting and activate calls clients.claim. Bump VERSION per deploy. */
var VERSION = "arrival-atlas-v8-lock23dec-v1";
var SHELL = [
  "/",
  "/pack/",
  "/assets/css/style.css?v=lock23dec-v1",
  "/assets/js/checker.js?v=lock23dec-v1",
  "/assets/js/mytrips.js?v=lock23dec-v1",
  "/assets/js/trippack.js?v=lock23dec-v1",
  "/assets/js/ads.js?v=lock23dec-v1",
  "/assets/js/tools.js?v=lock23dec-v1",
  "/assets/js/when.js?v=lock23dec-v1",
  "/assets/js/menu.js?v=lock23dec-v1",
  "/assets/js/search.js?v=lock23dec-v1",
  "/assets/js/lock-tools.js?v=lock23dec-v1",
  "/site.webmanifest",
  "/favicon.svg",
  "/favicon-32.png",
  "/apple-touch-icon.png",
  "/icon-192.png",
  "/icon-512.png"
];

self.addEventListener("install", function (ev) {
  ev.waitUntil(
    caches.open(VERSION).then(function (cache) { return cache.addAll(SHELL); })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (ev) {
  ev.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.map(function (k) {
        return k === VERSION ? null : caches.delete(k);
      }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener("fetch", function (ev) {
  var req = ev.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return; // ads/fonts/analytics: untouched
  var isCode = /\.(?:js|css)$/.test(url.pathname);
  if (req.mode === "navigate" || isCode) {
    /* Network-first for HTML and code: a deploy is visible on the next
       load, never masked by a stale cache (old-home defect). Cache is
       only the offline fallback, matched exactly (query included). */
    ev.respondWith(
      fetch(req).then(function (res) {
        if (res && res.ok) {
          var copy = res.clone();
          caches.open(VERSION).then(function (cache) { cache.put(req, copy); });
        }
        return res;
      }).catch(function () {
        return caches.match(req).then(function (hit) {
          if (hit) return hit;
          if (req.mode === "navigate") {
            return caches.match(req, { ignoreSearch: true }).then(function (h2) {
              return h2 || caches.match("/pack/") || caches.match("/");
            });
          }
          return caches.match(url.pathname);
        });
      })
    );
    return;
  }
  ev.respondWith(
    caches.match(req).then(function (hit) {
      if (hit) return hit;
      return fetch(req).then(function (res) {
        if (res && res.ok) {
          var copy = res.clone();
          caches.open(VERSION).then(function (cache) { cache.put(req, copy); });
        }
        return res;
      });
    })
  );
});
