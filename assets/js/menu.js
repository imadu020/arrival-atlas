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
      if (open) { sub.removeAttribute('hidden'); } else { sub.setAttribute('hidden', ''); }
      exp.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.querySelectorAll('.nav-item').forEach(function (item) {
    var link = item.querySelector('[aria-haspopup="true"]');
    if (!link) return;
    function set(open) { link.setAttribute('aria-expanded', open ? 'true' : 'false'); }
    item.addEventListener('mouseenter', function () { item.classList.remove('nav-closed'); set(true); });
    item.addEventListener('mouseleave', function () { set(false); });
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
