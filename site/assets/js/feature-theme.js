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

  // The button exists only after the HTML is parsed.
  document.addEventListener('DOMContentLoaded', function () {
    var btn = document.querySelector('[data-theme-toggle]');
    if (!btn) return;                 // start menu and 404 have no switch

    function label() {
      var light = root.dataset.theme === 'light';
      btn.setAttribute('aria-label', light ? btn.dataset.toDark : btn.dataset.toLight);
      btn.title = btn.getAttribute('aria-label');
    }

    btn.hidden = false;
    label();
    btn.addEventListener('click', function () {
      root.dataset.theme = root.dataset.theme === 'light' ? 'dark' : 'light';
      try { localStorage.setItem(KEY, root.dataset.theme); } catch (e) { /* not saved, still switched */ }
      label();
    });
  });
})();
