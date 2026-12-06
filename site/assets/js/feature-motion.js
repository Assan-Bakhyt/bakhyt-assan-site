// FR-16 — Pause / play for the always-moving background (WCAG 2.2.2 Pause, Stop, Hide).
// Loaded in <head> without defer so a visitor who paused the motion never sees it start.
// <html data-motion="paused"> stops every CSS animation (see base.css). The choice is kept
// only in this browser (localStorage). "Reduce motion" in the system settings stops all
// motion anyway, without this button.
(function () {
  var KEY = 'motion';
  var root = document.documentElement;
  try {
    if (localStorage.getItem(KEY) === 'paused') root.dataset.motion = 'paused';
  } catch (e) { /* storage blocked: motion stays on, the button still works for this page */ }

  document.addEventListener('DOMContentLoaded', function () {
    var btn = document.querySelector('[data-motion-toggle]');
    if (!btn) return;

    function label() {
      var paused = root.dataset.motion === 'paused';
      btn.setAttribute('aria-label', paused ? btn.dataset.play : btn.dataset.pause);
      btn.title = btn.getAttribute('aria-label');
    }

    btn.hidden = false;
    label();
    btn.addEventListener('click', function () {
      var paused = root.dataset.motion !== 'paused';
      if (paused) root.dataset.motion = 'paused';
      else delete root.dataset.motion;
      try { localStorage.setItem(KEY, paused ? 'paused' : 'on'); } catch (e) { /* not saved */ }
      label();
    });
  });
})();
