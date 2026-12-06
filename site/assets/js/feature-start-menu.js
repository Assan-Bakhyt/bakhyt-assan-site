// FR-01 — Start-menu language select (site/index.html).
// Without JS the menu is three plain links. With JS, ↑/↓ move the focus (and the ▶ cursor)
// between them, and Enter follows the focused link natively. Before anything is focused
// the ▶ cursor sits on the first item, so Enter then opens that item (review R-12).
(() => {
  const menu = document.querySelector('[data-start-menu]');
  if (!menu) return;
  const links = Array.from(menu.querySelectorAll('a'));

  document.addEventListener('keydown', (event) => {
    const active = document.activeElement;
    const nothingFocused = !active || active === document.body;
    const inMenu = links.includes(active);
    if (!nothingFocused && !inMenu) return;   // leave other keys and controls alone

    if (event.key === 'Enter' && nothingFocused) {
      links[0].click();
      return;
    }
    if (event.key !== 'ArrowDown' && event.key !== 'ArrowUp') return;
    event.preventDefault();
    const step = event.key === 'ArrowDown' ? 1 : -1;
    // Nothing focused yet: ↓ selects the first item, ↑ the last one.
    const next = inMenu
      ? (links.indexOf(active) + step + links.length) % links.length
      : (step === 1 ? 0 : links.length - 1);
    links[next].focus();
  });
})();
