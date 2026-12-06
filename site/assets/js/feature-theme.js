// FR-15 — Light / dark theme.
// This file is loaded in <head> WITHOUT defer, so the theme is set before the first paint
// (no flash of the wrong theme). Order: the visitor's saved choice → the system setting → dark.
// The choice is stored only in this browser (localStorage), never sent anywhere (privacy statement).
(function () {
  var KEY = 'theme';
  var root = document.documentElement;

  function saved() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }  // storage may be blocked
  }

  var start = saved();
  if (start !== 'light' && start !== 'dark') {
    start = window.matchMedia && matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
  }
  root.dataset.theme = start;
  root.classList.add('js');           // CSS: with JS the header menu becomes a side drawer (FR-17)

  // The button exists only after the HTML is parsed.
  document.addEventListener('DOMContentLoaded', function () {
    var btn = document.querySelector('[data-theme-toggle]');
    if (!btn) return;                 // start menu and 404 have no switch

    function label() {
      var light = root.dataset.theme === 'light';
      btn.setAttribute('aria-label', light ? btn.dataset.toDark : btn.dataset.toLight);
      btn.title = btn.getAttribute('aria-label');
    }

    function apply(next) {
      root.dataset.theme = next;
      try { localStorage.setItem(KEY, next); } catch (e) { /* not saved, still switched */ }
      label();
    }

    btn.hidden = false;
    var cap = document.querySelector('.drawer__label--theme');
    if (cap) cap.hidden = false;
    label();
    btn.addEventListener('click', function () {
      var next = root.dataset.theme === 'light' ? 'dark' : 'light';
      var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
      // Browsers without the View Transitions API (or visitors who asked for less motion)
      // just switch at once.
      if (!document.startViewTransition || still) { apply(next); return; }

      // The new theme grows out of the button as a circle, in hard 12 steps (pixel feel),
      // until it covers the farthest corner of the window.
      var r = btn.getBoundingClientRect();
      var x = r.left + r.width / 2;
      var y = r.top + r.height / 2;
      var end = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
      root.classList.add('is-theme-switch');           // base.css: turns off the page-change fade
      var t = document.startViewTransition(function () { apply(next); });
      t.ready.then(function () {
        root.animate(
          { clipPath: ['circle(0px at ' + x + 'px ' + y + 'px)', 'circle(' + end + 'px at ' + x + 'px ' + y + 'px)'] },
          { duration: 700, easing: 'steps(12, end)', pseudoElement: '::view-transition-new(root)' });
      });
      t.finished.finally(function () { root.classList.remove('is-theme-switch'); });
    });
  });
})();
