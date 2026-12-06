// FR-11 — Floating resume. The sprite is a link to the Inventory page (works without JS).
// With JS, click / Enter / Space opens a native <dialog> with a short CV instead.
// <dialog>.showModal() keeps focus inside and closes on Esc; we return focus to the sprite.
(() => {
  const opener = document.querySelector('[data-resume-open]');
  const dialog = document.getElementById('resume-dialog');
  if (!opener || !dialog || typeof dialog.showModal !== 'function') return;

  const open = (event) => {
    event.preventDefault();
    dialog.showModal();
  };

  // Only now does the link really open a popup, so announce it (review R-13).
  opener.setAttribute('aria-haspopup', 'dialog');
  opener.title = opener.dataset.openLabel;

  opener.addEventListener('click', open);               // mouse, touch and Enter on a link
  opener.addEventListener('keydown', (event) => {       // links do not react to Space by default
    if (event.key === ' ') open(event);
  });

  dialog.querySelector('[data-resume-close]').addEventListener('click', () => dialog.close());
  // A click on the dark backdrop (outside the inner panel) also closes the dialog.
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener('close', () => opener.focus());
})();
