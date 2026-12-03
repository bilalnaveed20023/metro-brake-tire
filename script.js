// Sticky nav background
const nav = document.getElementById('nav');
const onScroll = () => nav.classList.toggle('is-solid', window.scrollY > 24);
onScroll();
addEventListener('scroll', onScroll, { passive: true });

// Reveal on scroll
const io = new IntersectionObserver((entries) => {
  entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
}, { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

// Photos: use real files from assets/photos/ if present, else keep the styled placeholder
document.querySelectorAll('[data-photo]').forEach((el) => {
  const src = 'assets/photos/' + el.dataset.photo;
  const img = new Image();
  img.onload = () => { el.style.backgroundImage = `url(${src})`; el.classList.add('has-photo'); };
  img.src = src;
});

// Open-now indicator (Mon-Fri 8am-6pm, Sat 8am-3pm per listings; confirm with the shop)
(function () {
  const el = document.getElementById('openNow');
  if (!el) return;
  const d = new Date(new Date().toLocaleString('en-US', { timeZone: 'America/Detroit' }));
  const day = d.getDay(), h = d.getHours() + d.getMinutes() / 60;
  let open = false, until = '';
  if (day >= 1 && day <= 5) { open = h >= 8 && h < 18; until = '6pm'; }
  else if (day === 6) { open = h >= 8 && h < 15; until = '3pm'; }
  el.textContent = open ? 'Open now \u00b7 until ' + until + ' \u00b7 Westland, MI' : 'Westland, MI \u00b7 Walk-ins welcome';
})();

const yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();

// Land on hash targets reliably (layout shifts from fonts/images can push them off after load)
if (location.hash.length > 1) {
  const go = () => { const t = document.querySelector(location.hash); if (t) t.scrollIntoView({ behavior: 'instant', block: 'start' }); };
  addEventListener('load', () => { go(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(go); setTimeout(go, 400); });
}

// Floating call button: show after the first screen, hide while the quote form is on screen
(function () {
  const bar = document.querySelector('.callbar');
  if (!bar) return;
  let nearForm = false;
  const update = () => bar.classList.toggle('is-on', scrollY > 420 && !nearForm);
  const form = document.getElementById('visit');
  if (form && 'IntersectionObserver' in window) {
    new IntersectionObserver((e) => { nearForm = e[0].isIntersecting; update(); }, { rootMargin: '0px 0px -30% 0px' }).observe(form);
  }
  addEventListener('scroll', update, { passive: true });
  update();
})();

// Tire finder: hand the size/vehicle to the quote form
document.querySelectorAll('[data-finder]').forEach((f) => {
  f.querySelectorAll('[data-tab]').forEach((t) => t.addEventListener('click', () => {
    f.querySelectorAll('[data-tab]').forEach((x) => x.classList.toggle('is-on', x === t));
    f.querySelectorAll('[data-pane]').forEach((p) => { p.hidden = p.dataset.pane !== t.dataset.tab; });
  }));
  f.querySelectorAll('form').forEach((form) => form.addEventListener('submit', (e) => {
    e.preventDefault();
    const d = new FormData(form);
    const q = new URLSearchParams({ service: 'tires' });
    if (form.dataset.pane === 'size') q.set('size', d.get('w') + '/' + d.get('r') + 'R' + d.get('d'));
    else q.set('vehicle', [d.get('y'), d.get('m'), d.get('mo')].join(' '));
    location.href = 'index.html?' + q.toString() + '#quote';
  }));
});

// Tire lineup: filter, search, show more
(() => {
  const grid = document.getElementById('prods'); if (!grid) return;
  const cards = [...grid.querySelectorAll('.prod')]; const chips = document.querySelectorAll('[data-f]');
  const q = document.getElementById('tsearch'); const more = document.getElementById('pmore'); const count = document.getElementById('pcount');
  const STEP = 24; let f = 'all', shown = STEP;
  function render() {
    const term = (q.value || '').trim().toLowerCase();
    const match = cards.filter((c) => (f === 'all' || c.dataset.cats.split(' ').includes(f)) && (!term || c.dataset.name.includes(term)));
    cards.forEach((c) => { c.hidden = true; });
    match.slice(0, shown).forEach((c) => { c.hidden = false; });
    more.hidden = match.length <= shown;
    count.textContent = match.length ? 'Showing ' + Math.min(shown, match.length) + ' of ' + match.length + ' tires' : 'No tires match. Call us, we can probably still get it.';
  }
  chips.forEach((c) => c.addEventListener('click', () => { f = c.dataset.f; shown = STEP; chips.forEach((x) => x.classList.toggle('is-on', x === c)); render(); }));
  q.addEventListener('input', () => { shown = STEP; render(); });
  more.addEventListener('click', () => { shown += STEP; render(); });
  render();
})();
