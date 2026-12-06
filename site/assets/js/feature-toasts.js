// FR-12 — "Achievement unlocked" toasts.
// The first time an element with data-achievement scrolls into view, a toast with its name
// appears in the live region (aria-live="polite") for 3 s. Each achievement is shown once per
// visit (remembered in sessionStorage of this tab only — no cookies, nothing leaves the browser).
// Disabled when the visitor prefers reduced motion (AC-15).
(() => {
  const region = document.querySelector('[data-toast-region]');
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!region || reduceMotion || !('IntersectionObserver' in window)) return;

  const STORAGE_KEY = 'achievements-seen';
  const SHOW_MS = 3000;
  const MAX_QUEUE = 3;
  let seen = [];
  try { seen = JSON.parse(sessionStorage.getItem(STORAGE_KEY)) || []; } catch (e) { seen = []; }

  const queue = [];
  let busy = false;

  const showNext = () => {
    if (busy || queue.length === 0) return;
    busy = true;
    const toast = document.createElement('p');
    toast.className = 'toast';
    toast.textContent = `${region.dataset.prefix} ${queue.shift()}`; // textContent: never parsed as HTML
    region.appendChild(toast);
    setTimeout(() => {
      toast.remove();
      busy = false;
      showNext();
    }, SHOW_MS);
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      observer.unobserve(entry.target);
      const name = entry.target.dataset.achievement;
      const id = `${location.pathname}#${name}`;
      if (seen.includes(id) || queue.length >= MAX_QUEUE) return;   // full queue: not marked seen (R-14)
      seen.push(id);
      try { sessionStorage.setItem(STORAGE_KEY, JSON.stringify(seen)); } catch (e) { /* storage off: fine */ }
      queue.push(name);
      showNext();
    });
  }, { rootMargin: '0px 0px -25% 0px' });

  document.querySelectorAll('[data-achievement]').forEach((el) => {
    if (!el.hidden) observer.observe(el);
  });
})();
