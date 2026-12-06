// FR-13 — Bug hunt (QA easter egg) on the title screen.
// The QA zone is hidden in the HTML and only shown when this script runs, so visitors without
// JS never see a game they cannot play. Bugs are real <button>s: click, tap or Tab + Enter.
(() => {
  const zone = document.querySelector('[data-bug-hunt]');
  if (!zone) return;

  const field = zone.querySelector('[data-bug-field]');
  const status = zone.querySelector('[data-bug-status]');
  const heading = zone.querySelector('h2');
  const TOTAL = 5;
  let caught = 0;

  const render = () => {
    if (caught === TOTAL) {
      status.textContent = zone.dataset.done;
      zone.classList.add('is-cleared');
    } else {
      status.textContent = zone.dataset.counter.replace('{n}', caught).replace('{total}', TOTAL);
    }
  };

  const catchBug = (bug) => {
    const next = bug.nextElementSibling || bug.previousElementSibling;
    bug.remove();
    caught += 1;
    render();
    // Keep keyboard users in place: focus the next bug, or the heading when all are caught.
    (next || heading).focus();
  };

  for (let i = 1; i <= TOTAL; i += 1) {
    const bug = document.createElement('button');
    bug.type = 'button';
    bug.className = 'bug';
    bug.setAttribute('aria-label', zone.dataset.bug.replace('{n}', i));
    // Spread the bugs across the field and start each one at a different point of its path.
    bug.style.setProperty('--x', `${(i - 1) * 15 + 2}%`);
    bug.style.setProperty('--delay', `${i * -1.4}s`);
    const img = document.createElement('img');
    img.src = zone.dataset.sprite;
    img.alt = '';
    img.width = 48;
    img.height = 48;
    bug.appendChild(img);
    bug.addEventListener('click', () => catchBug(bug));
    field.appendChild(bug);
  }

  zone.hidden = false;
  render();
})();
