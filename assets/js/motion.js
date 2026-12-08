/* Arrival Atlas — scroll reveal. One motion system: .reveal elements fade/rise
   once when they enter the viewport (transform/opacity only, --ease token in CSS).
   Content is visible by default; it is only pre-hidden when the inline head
   script has added the 'js' class AND this observer is running. Reduced-motion
   users get everything immediately (CSS also forces .reveal visible). */
(function () {
  var els = document.querySelectorAll('.reveal');
  if (!els.length) return;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce || !('IntersectionObserver' in window)) {
    els.forEach(function (el) { el.classList.add('in'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.12 });
  els.forEach(function (el) { io.observe(el); });
})();
