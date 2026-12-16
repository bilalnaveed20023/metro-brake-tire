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
    const q2 = new URLSearchParams();
    if (form.dataset.pane === 'size') { q2.set('w', d.get('w')); q2.set('r', d.get('r')); q2.set('d', d.get('d')); }
    else { q2.set('vt', d.get('vt')); const v = [d.get('y'), d.get('m'), d.get('mo')].filter(Boolean).join(' '); if (v) q2.set('v', v); }
    location.href = 'tires.html?' + q2.toString() + '#lineup';
  }));
});

// Tire lineup: filter, search, show more
(() => {
  const grid = document.getElementById('prods'); if (!grid) return;
  const cards = [...grid.querySelectorAll('.prod')]; const chips = document.querySelectorAll('[data-f]');
  const q = document.getElementById('tsearch'); const more = document.getElementById('pmore'); const count = document.getElementById('pcount');
  const STEP = 24; let f = 'all', shown = STEP;
  const P = new URLSearchParams(location.search);
  const size = P.get('w') && P.get('r') && P.get('d') ? [P.get('w'), P.get('r'), P.get('d')].join('.') : '';
  const vt = P.get('vt') || ''; const vtext = P.get('v') || '';
  const VT = { car: (c) => c.includes('car') || c.includes('performance'), suv: (c) => c.includes('truck') || c.includes('all-season'), truck: (c) => c.includes('truck') };
  const results = document.getElementById('results'); const rtext = document.getElementById('resultsText');
  function render() {
    const term = (q.value || '').trim().toLowerCase();
    const match = cards.filter((c) => (f === 'all' || c.dataset.cats.split(' ').includes(f)) && (!term || c.dataset.name.includes(term))
      && (!size || c.dataset.sizes.includes(' ' + size + ' ')) && (!vt || !VT[vt] || VT[vt](c.dataset.cats.split(' '))));
    cards.forEach((c) => { c.hidden = true; });
    match.slice(0, shown).forEach((c) => { c.hidden = false; });
    more.hidden = match.length <= shown;
    count.textContent = match.length ? 'Showing ' + Math.min(shown, match.length) + ' of ' + match.length + ' tires' : 'No tires match. Call us, we can probably still get it.';
  }
  chips.forEach((c) => c.addEventListener('click', () => { f = c.dataset.f; shown = STEP; chips.forEach((x) => x.classList.toggle('is-on', x === c)); render(); }));
  q.addEventListener('input', () => { shown = STEP; render(); });
  more.addEventListener('click', () => { shown += STEP; render(); });
  if (size || vt) {
    results.hidden = false;
    rtext.textContent = size ? 'Showing tires available in ' + P.get('w') + '/' + P.get('r') + 'R' + P.get('d') + '. Continental, Yokohama and General sizes are confirmed by phone, so call us if you want those too.' : 'Showing tires for a ' + ({ car: 'car or sedan', suv: 'crossover or SUV', truck: 'pickup truck' }[vt] || 'vehicle') + (vtext ? ' (' + vtext + ')' : '') + '. We will confirm the exact size for your vehicle.';
    cards.forEach((c) => { const a = c.querySelector('a.card__more'); const u = new URL(a.href, location.href); if (size) u.searchParams.set('size', P.get('w') + '/' + P.get('r') + 'R' + P.get('d')); if (vtext) u.searchParams.set('vehicle', vtext); a.href = u.pathname.split('/').pop() + u.search + u.hash; });
  }
  render();
})();
