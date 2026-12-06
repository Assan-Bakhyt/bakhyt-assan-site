// FR-13 — Timeline on the title screen: the < and > buttons scroll the track by one event.
// Without JS the track is a normal horizontally scrollable list (buttons stay hidden).
(function () {
  var box = document.querySelector('[data-timeline]');
  if (!box) return;
  var track = box.querySelector('[data-timeline-track]');
  var prev = box.querySelector('[data-timeline-prev]');
  var next = box.querySelector('[data-timeline-next]');

  function step() {
    var item = track.querySelector('li');
    return item ? item.getBoundingClientRect().width : track.clientWidth;
  }

  // Disable an arrow at the matching end, so keyboard users know there is nothing more.
  function update() {
    var max = track.scrollWidth - track.clientWidth - 1;
    prev.disabled = track.scrollLeft <= 0;
    next.disabled = track.scrollLeft >= max;
  }

  function move(dir) {
    var smooth = !matchMedia('(prefers-reduced-motion: reduce)').matches;
    track.scrollBy({ left: dir * step(), behavior: smooth ? 'smooth' : 'auto' });
  }

  box.dataset.js = 'on';               // CSS hides the native scrollbar: the arrows do its job
  prev.hidden = false;
  next.hidden = false;
  prev.addEventListener('click', function () { move(-1); });
  next.addEventListener('click', function () { move(1); });
  track.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  update();
})();
