/* Arrival Atlas — offline trip wallet service worker (Wave C, 7 Dec 2026).
   Scope: the whole origin (this file is served from /). It precaches the app
   shell plus the trip-pack route (/pack/) and the scripts the pack needs, so
   after ONE online visit a traveller can open their saved trip pack and
   checklist with no connection — the trips themselves live in localStorage
   on the same origin and are read locally by the pack page.
   Strategy: navigations are network-first (facts stay fresh when online)
   with the cache as the offline fallback; static assets are cache-first
   and runtime-cached on first successful fetch (so a form guide visited
   once is also readable offline). Bump VERSION to invalidate. */
var VERSION = "arrival-atlas-v6-figma23dec-fix1";
var SHELL = [
  "/",
  "/pack/",
  "/assets/css/style.css?v=figma23dec-fix1",
  "/assets/js/checker.js",
  "/assets/js/mytrips.js",
  "/assets/js/trippack.js",
  "/assets/js/ads.js",
  "/assets/js/tools.js",
  "/assets/js/when.js",
  "/assets/js/menu.js",
  "/assets/js/search.js",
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
  if (req.mode === "navigate") {
    ev.respondWith(
      fetch(req).then(function (res) {
        var copy = res.clone();
        caches.open(VERSION).then(function (cache) { cache.put(req, copy); });
        return res;
      }).catch(function () {
        return caches.match(req, { ignoreSearch: true }).then(function (hit) {
          return hit || caches.match("/pack/") || caches.match("/");
        });
      })
    );
    return;
  }
  ev.respondWith(
    caches.match(req, { ignoreSearch: true }).then(function (hit) {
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
