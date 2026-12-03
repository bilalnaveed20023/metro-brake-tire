(function () {
  const form = document.getElementById('quote');
  if (!form) return;
  const cfg = window.GA_FORM || {};
  const note = document.getElementById('formNote');
  const btn = document.getElementById('formBtn');
  const ok = document.getElementById('formOk');
  const fields = document.getElementById('formFields');
  const input = document.getElementById('photos');
  const list = document.getElementById('photoList');
  const svc = document.getElementById('svc');
  const MAX = 3, MAXMB = 5;
  let files = [];

  // Preselect service from ?service=
  const want = new URLSearchParams(location.search).get('service');
  if (want && [...svc.options].some((o) => o.value === want)) svc.value = want;

  const qs = new URLSearchParams(location.search);
  if (qs.get('size') && form.message) form.message.value = 'Looking for tires, size ' + qs.get('size') + '.';
  if (qs.get('vehicle') && form.vehicle) form.vehicle.value = qs.get('vehicle');
  if (qs.get('type') && form.message && !form.message.value) form.message.value = 'Interested in ' + qs.get('type').replace(/-/g, ' ') + ' tires.';

  if (qs.get('model') && form.message) form.message.value = 'Interested in ' + qs.get('model') + ' tires' + (qs.get('size') ? ', size ' + qs.get('size') + '.' : '. Vehicle and tire size: ');

  const say = (t, err) => { note.textContent = t; note.classList.toggle('is-err', !!err); };

  function renderFiles() {
    list.innerHTML = '';
    files.forEach((f, i) => {
      const li = document.createElement('li');
      const span = document.createElement('span');
      span.textContent = f.name;
      const x = document.createElement('button');
      x.type = 'button'; x.textContent = '×'; x.setAttribute('aria-label', 'Remove ' + f.name);
      x.onclick = () => { files.splice(i, 1); renderFiles(); };
      li.append(span, x); list.append(li);
    });
  }
  input.addEventListener('change', () => {
    for (const f of input.files) {
      if (files.length >= MAX) { say('You can add up to ' + MAX + ' photos.', true); break; }
      if (f.size > MAXMB * 1024 * 1024) { say(f.name + ' is over ' + MAXMB + 'MB.', true); continue; }
      files.push(f);
    }
    input.value = ''; renderFiles();
  });

  function mailto(d) {
    const body = ['Name: ' + d.name, 'Phone: ' + d.phone, 'Email: ' + d.email, 'Contact by: ' + d.contact,
      'Vehicle: ' + d.vehicle, 'Service: ' + d.serviceLabel, '', d.message].join('\n');
    location.href = 'mailto:' + (cfg.toEmail || '') + '?subject=' + encodeURIComponent('Quote request: ' + d.serviceLabel) + '&body=' + encodeURIComponent(body);
  }

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fd = new FormData(form);
    if (fd.get('botcheck')) return; // honeypot
    const d = {
      name: (fd.get('name') || '').trim(), phone: (fd.get('phone') || '').trim(), email: (fd.get('email') || '').trim(),
      contact: fd.get('contact'), vehicle: (fd.get('vehicle') || '').trim(), message: (fd.get('message') || '').trim(),
      serviceLabel: svc.options[svc.selectedIndex].text
    };
    if (!d.name) { say('Please add your name.', true); form.name.focus(); return; }
    if (d.phone.replace(/\D/g, '').length < 10) { say('Please add a phone number we can reach you on.', true); form.phone.focus(); return; }
    if (d.email && !/^\S+@\S+\.\S+$/.test(d.email)) { say('That email address does not look right.', true); form.email.focus(); return; }

    if (!cfg.endpoint && !cfg.toEmail) { say('Demo only: this form is not connected yet. Please call ' + (cfg.phone || '') + '.', true); return; }
    if (!cfg.endpoint) { say('Opening your email app…', false); mailto(d); return; }

    const out = new FormData();
    if (cfg.accessKey) out.append('access_key', cfg.accessKey);
    out.append('subject', 'New quote request: ' + d.serviceLabel + ' (' + d.name + ')');
    out.append('from_name', "Green's Auto website");
    out.append('Name', d.name); out.append('Phone', d.phone); out.append('Email', d.email || 'not given');
    out.append('Best way to reach', d.contact); out.append('Vehicle', d.vehicle || 'not given');
    out.append('Service', d.serviceLabel); out.append('Details', d.message || 'none');
    if (d.email) out.append('email', d.email);
    files.forEach((f, i) => out.append('attachment' + (i ? i + 1 : ''), f, f.name));

    btn.disabled = true; btn.textContent = 'Sending…'; say('Sending your request…', false);
    try {
      const r = await fetch(cfg.endpoint, { method: 'POST', body: out, headers: { Accept: 'application/json' } });
      let j = {}; try { j = await r.json(); } catch (_) {}
      if (r.ok && j.success !== false) {
        fields.hidden = true; ok.hidden = false; ok.focus();
      } else { throw new Error(j.message || 'failed'); }
    } catch (err) {
      btn.disabled = false; btn.textContent = 'Send request';
      say('Something went wrong sending that. Please call ' + (cfg.phone || '') + ' or try again.', true);
    }
  });
})();
