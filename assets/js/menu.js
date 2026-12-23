// Header: mobile menu + accordion, desktop dropdown aria/Esc (Figma header).
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('mobile-nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.hasAttribute('hidden');
      if (open) { nav.removeAttribute('hidden'); } else { nav.setAttribute('hidden', ''); }
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
  }
  document.querySelectorAll('.mobile-expand').forEach(function (exp) {
    exp.addEventListener('click', function () {
      var sub = exp.closest('.mobile-item').querySelector('.mobile-sub');
      var open = sub.hasAttribute('hidden');
      document.querySelectorAll('.mobile-sub').forEach(function (o) { o.setAttribute('hidden', ''); });
      document.querySelectorAll('.mobile-expand').forEach(function (o) { o.setAttribute('aria-expanded', 'false'); });
      if (open) { sub.removeAttribute('hidden'); }
      exp.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.querySelectorAll('.nav-item').forEach(function (item) {
    var link = item.querySelector('[aria-haspopup="true"]');
    if (!link) return;
    function set(open) { link.setAttribute('aria-expanded', open ? 'true' : 'false'); }
    item.addEventListener('mouseenter', function () {
      item.classList.remove('nav-closed'); set(true);
      var h = document.querySelector('.site-header'); if (h) h.classList.add('nav-hovering');
    });
    item.addEventListener('mouseleave', function () {
      set(false);
      var h = document.querySelector('.site-header'); if (h) h.classList.remove('nav-hovering');
    });
    item.addEventListener('focusin', function () { item.classList.remove('nav-closed'); set(true); });
    item.addEventListener('focusout', function (e) {
      if (!item.contains(e.relatedTarget)) set(false);
    });
    item.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        item.classList.add('nav-closed'); set(false); link.focus();
      }
    });
  });
})();

// Returning visitor self-heal: new SW takes over -> one reload, no hard refresh.
if ('serviceWorker' in navigator) {
  var hadController = !!navigator.serviceWorker.controller;
  navigator.serviceWorker.addEventListener('controllerchange', function () {
    if (!hadController) return;
    try {
      if (sessionStorage.getItem('aa-sw-reloaded')) return;
      sessionStorage.setItem('aa-sw-reloaded', '1');
    } catch (e) {}
    location.reload();
  });
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('/sw.js', { updateViaCache: 'none' })
      .then(function (reg) { if (reg && reg.update) reg.update(); })
      .catch(function () {});
  });
}
