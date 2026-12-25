/* Project brief: three steps, saved answers, validation, duplicate and spam protection.
   It tells analytics.js only which step was reached and that a brief was sent, never any answers. */
(function () {
  var form = document.getElementById('brief');
  if (!form) return;
  var fi = form.dataset.lang === 'fi';
  var M = fi ? {
    desc: 'Kirjoita lause tai kaksi siitä, mitä tarvitset.',
    name: 'Kirjoita nimesi.',
    email: 'Kirjoita sähköpostiosoite muodossa nimi@yritys.fi.',
    consent: 'Vahvista valitsemalla ruutu, että olet lukenut tietosuojaselosteen.',
    summary: 'Tarkista merkityt kentät:',
    sending: 'Lähetetään…',
    failed: 'Viestiä ei voitu lähettää. Yritä uudelleen hetken kuluttua tai lähetä sähköpostia osoitteeseen ',
    subject: 'Uusi projektikuvaus'
  } : {
    desc: 'Add a sentence or two about what you need.',
    name: 'Enter your name.',
    email: 'Enter an email address like name@company.fi.',
    consent: 'Tick the box to confirm you have read the privacy notice.',
    summary: 'Check the highlighted fields:',
    sending: 'Sending…',
    failed: 'The enquiry could not be sent. Try again in a moment, or email me at ',
    subject: 'New project enquiry'
  };
  var KEY = 'np-brief-draft', SENT = 'np-brief-sent';
  var store = {
    get: function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} },
    del: function (k) { try { localStorage.removeItem(k); } catch (e) {} }
  };
  var steps = [].slice.call(form.querySelectorAll('[data-step]'));
  var names = form.dataset.stepNames.split('|');
  var stepText = document.getElementById('step-text');
  var bars = form.querySelectorAll('.progress__bars span');
  var errorsBox = document.getElementById('errors'); errorsBox.tabIndex = -1;
  var sendBtn = document.getElementById('send');
  var done = document.getElementById('done');
  var current = 1, sending = false;
  var emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  [].forEach.call(form.querySelectorAll('[data-js-only]'), function (el) { el.hidden = false; });
  form.querySelector('[name=_subject]').value = M.subject;

  // Restore saved answers (kept only in this browser until the enquiry is sent)
  var draft = store.get(KEY);
  if (draft) {
    [].forEach.call(form.elements, function (el) {
      if (!el.name || el.name.charAt(0) === '_' || el.name === 'consent' || el.name === 'reference' || !(el.name in draft)) return;
      if (el.type === 'checkbox') el.checked = draft[el.name].indexOf(el.value) >= 0;
      else if (el.type === 'radio') el.checked = draft[el.name] === el.value;
      else el.value = draft[el.name];
    });
  }
  // Arriving from "Request an assessment" or "Discuss ongoing support": preselect the matching options
  var start = (window.URLSearchParams && new URLSearchParams(location.search).get('start')) || '';
  var PRESET = {
    assessment: { en: ['Architecture assessment', 'Architecture assessment'], fi: ['Arkkitehtuuriarviointi', 'Arkkitehtuuriarviointi'] },
    ongoing: { en: ['Technical leadership', 'Monthly retainer'], fi: ['Tekninen johtaminen', 'Kuukausisopimus'] }
  };
  if (!draft && PRESET[start]) {
    var pr = PRESET[start][fi ? 'fi' : 'en'];
    [].forEach.call(form.querySelectorAll('[name=expertise]'), function (el) { el.checked = el.value === pr[0]; });
    var sel = form.elements.engagement;
    if (sel) [].forEach.call(sel.options, function (o) { if (o.text === pr[1]) sel.value = o.value || o.text; });
  }
  function save() {
    var d = {};
    [].forEach.call(form.elements, function (el) {
      if (!el.name || el.name.charAt(0) === '_' || el.name === 'consent' || el.name === 'reference') return;
      if (el.type === 'checkbox') { d[el.name] = d[el.name] || []; if (el.checked) d[el.name].push(el.value); }
      else if (el.type === 'radio') { if (el.checked) d[el.name] = el.value; }
      else d[el.name] = el.value;
    });
    store.set(KEY, d);
  }
  form.addEventListener('input', save);
  form.addEventListener('change', save);

  function show(n) {
    current = n;
    steps.forEach(function (s) { s.hidden = Number(s.dataset.step) !== n; });
    stepText.textContent = form.dataset.stepText.replace('{n}', n).replace('{name}', names[n - 1]);
    [].forEach.call(bars, function (b, i) { b.className = i < n ? 'on' : ''; });
    clearErrors();
  }
  function setError(field, id, msg) {
    var el = form.elements[field], span = document.getElementById(id);
    if (el) el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    if (span) { span.textContent = msg || ''; span.hidden = !msg; }
  }
  function clearErrors() {
    errorsBox.hidden = true; errorsBox.innerHTML = '';
    ['description', 'name', 'email', 'consent'].forEach(function (f) { setError(f, { description: 'desc-err', name: 'name-err', email: 'email-err', consent: 'consent-err' }[f], ''); });
  }
  function validate(n) {
    var errs = [];
    if (n === 2 && form.elements.description.value.trim().length < 10) errs.push(['description', 'desc-err', M.desc]);
    if (n === 3) {
      if (!form.elements.name.value.trim()) errs.push(['name', 'name-err', M.name]);
      if (!emailRe.test(form.elements.email.value.trim())) errs.push(['email', 'email-err', M.email]);
      if (!form.elements.consent.checked) errs.push(['consent', 'consent-err', M.consent]);
    }
    clearErrors();
    if (!errs.length) return true;
    errs.forEach(function (e) { setError(e[0], e[1], e[2]); });
    errorsBox.innerHTML = '<p style="margin:0 0 6px">' + M.summary + '</p><ul style="margin:0;padding-left:20px">' +
      errs.map(function (e) { return '<li><a href="#' + e[1] + '">' + e[2] + '</a></li>'; }).join('') + '</ul>';
    errorsBox.hidden = false;
    var first = form.elements[errs[0][0]];
    if (first && first.focus) first.focus();
    return false;
  }
  form.addEventListener('click', function (e) {
    var t = e.target.closest('[data-next],[data-prev]');
    if (!t) return;
    if (t.hasAttribute('data-next')) { if (validate(current)) { show(current + 1); focusStep(); signal('enquiry_step', { step: current }); } }
    else { show(current - 1); focusStep(); }
  });
  function focusStep() {
    var s = steps[current - 1], f = s.querySelector('legend, textarea, input:not([type=hidden])');
    form.scrollIntoView({ block: 'start', behavior: 'smooth' });
    if (f && f.focus) { if (f.tagName === 'LEGEND') { f.tabIndex = -1; } f.focus({ preventScroll: true }); }
  }

  function makeRef() {
    var d = new Date(), a = new Uint8Array(3), chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', r = '';
    (window.crypto || window.msCrypto).getRandomValues(a);
    for (var i = 0; i < 4; i++) r += chars[(a[i % 3] + i * 7) % chars.length];
    return 'NP-' + d.getFullYear() + String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0') + '-' + r;
  }
  // A one-way code of the email and message, so the duplicate guard never stores the details themselves
  function fingerprint() {
    var t = form.elements.email.value.trim().toLowerCase() + '|' + form.elements.description.value.trim(), h = 2166136261;
    for (var i = 0; i < t.length; i++) { h ^= t.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
    return h.toString(36);
  }
  (function () { var p = store.get(SENT); if (p && !(Date.now() - p.at < 30 * 60 * 1000)) store.del(SENT); })(); // expire the guard after 30 minutes
  function signal(name, params) { try { document.dispatchEvent(new CustomEvent('np:track', { detail: { name: name, params: params || {} } })); } catch (e) {} }
  function finish(ref) {
    form.hidden = true;
    document.getElementById('ref').textContent = ref;
    done.hidden = false; done.focus();
    store.del(KEY);
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (sending) return;
    if (!validate(3)) return;
    if (form.elements._honey.value) { finish(makeRef()); return; } // likely a bot: do not send
    var prev = store.get(SENT);
    if (prev && prev.fp === fingerprint() && Date.now() - prev.at < 30 * 60 * 1000) { finish(prev.ref); return; } // already sent
    var ref = makeRef();
    form.elements.reference.value = ref;
    var data = {}, multi = {};
    [].forEach.call(form.elements, function (el) {
      if (!el.name || el.name === '_honey') return;
      if (el.name === 'consent') { data.consent = el.checked ? 'yes' : 'no'; return; }
      if (el.type === 'checkbox') { multi[el.name] = multi[el.name] || []; if (el.checked) multi[el.name].push(el.value); return; }
      if (el.type === 'radio') { if (el.checked) data[el.name] = el.value; return; }
      data[el.name] = el.value;
    });
    Object.keys(multi).forEach(function (k) { data[k] = multi[k].join(', '); });
    data._subject = M.subject + ' ' + ref;
    data._replyto = form.elements.email.value.trim();
    data.language = fi ? 'Finnish' : 'English';
    sending = true; sendBtn.disabled = true; var label = sendBtn.textContent; sendBtn.textContent = M.sending;
    var req;
    if (form.dataset.provider === 'forminit') {
      // Forminit (EU-hosted): send the brief as one readable message
      var lines = Object.keys(data).filter(function (k) { return k.charAt(0) !== '_' && data[k]; })
        .map(function (k) { return k.replace(/_/g, ' ') + ': ' + data[k]; });
      var fd = new FormData();
      fd.append('fi-sender-fullName', data.name || '');
      fd.append('fi-sender-email', data.email || '');
      fd.append('fi-text-message', data._subject + '\n\n' + lines.join('\n'));
      req = fetch(form.dataset.endpoint, { method: 'POST', headers: { 'Accept': 'application/json' }, body: fd })
        .then(function (r) { if (!r.ok) throw new Error('failed'); });
    } else {
      req = fetch(form.dataset.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok || String(j.success) === 'false') throw new Error(j.message || 'failed'); }); });
    }
    req
      .then(function () { store.set(SENT, { fp: fingerprint(), at: Date.now(), ref: ref }); finish(ref); signal('generate_lead', { form: 'project_enquiry' }); })
      .catch(function () {
        var mail = form.dataset.mail;
        errorsBox.innerHTML = M.failed + '<a href="mailto:' + mail + '">' + mail + '</a>.';
        errorsBox.hidden = false; errorsBox.focus && errorsBox.focus();
      })
      .then(function () { sending = false; sendBtn.disabled = false; sendBtn.textContent = label; });
  });
  document.getElementById('again').addEventListener('click', function () {
    form.reset(); store.del(KEY); done.hidden = true; form.hidden = false; show(1); focusStep();
  });
  show(1);
})();
