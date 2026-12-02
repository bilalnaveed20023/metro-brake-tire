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
