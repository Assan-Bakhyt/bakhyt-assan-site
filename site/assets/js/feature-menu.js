// FR-17 — Menu drawer ("pause menu"): the six screens, the language switcher and the theme
// switch live in a side panel opened by one MENU button. Without JS this script does not run,
// <html> has no "js" class, and the same links stay visible in the header.
(function () {
  var drawer = document.querySelector('[data-menu]');
  var openBtn = document.querySelector('[data-menu-open]');
  var closeBtn = document.querySelector('[data-menu-close]');
  var backdrop = document.querySelector('[data-menu-backdrop]');
  if (!drawer || !openBtn) return;

  // While the drawer is open, the rest of the page is inert: no clicks, no Tab stops,
  // hidden from screen readers. That keeps keyboard focus inside the menu.
  var outside = document.querySelectorAll('.skip-link, .hud__bar, main, footer');

  function setOpen(open) {
    drawer.classList.toggle('is-open', open);
    openBtn.setAttribute('aria-expanded', String(open));
    backdrop.hidden = !open;
    outside.forEach(function (el) { el.inert = open; });
    if (open) {
      var current = drawer.querySelector('[aria-current="page"]') || drawer.querySelector('a, button');
      current.focus();
    } else {
      openBtn.focus();
    }
  }

  drawer.setAttribute('role', 'dialog');
  drawer.setAttribute('aria-modal', 'true');
  drawer.setAttribute('aria-labelledby', 'menu-title');
  openBtn.hidden = false;
  closeBtn.hidden = false;
  openBtn.addEventListener('click', function () { setOpen(true); });
  closeBtn.addEventListener('click', function () { setOpen(false); });
  backdrop.addEventListener('click', function () { setOpen(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && drawer.classList.contains('is-open')) setOpen(false);
  });
})();
