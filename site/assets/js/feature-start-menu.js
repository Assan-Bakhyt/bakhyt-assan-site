// FR-01 — Start-menu language select (site/index.html).
// Without JS the menu is three plain links. With JS, ↑/↓ move the focus (and the ▶ cursor)
// between them; Enter follows the focused link natively.
(() => {
  const menu = document.querySelector('[data-start-menu]');
  if (!menu) return;
  const links = Array.from(menu.querySelectorAll('a'));

  document.addEventListener('keydown', (event) => {
    if (event.key !== 'ArrowDown' && event.key !== 'ArrowUp') return;
    event.preventDefault();
    const current = links.indexOf(document.activeElement);
    const step = event.key === 'ArrowDown' ? 1 : -1;
    // Nothing focused yet: ↓ selects the first item, ↑ the last one.
    const next = current === -1
      ? (step === 1 ? 0 : links.length - 1)
      : (current + step + links.length) % links.length;
    links[next].focus();
  });
})();
