/* Google Analytics 4, loaded only after the visitor agrees.
   Settings come from src/content/site.json through <body data-ga4="..." data-ga4-hosts="...">.
   No measurement ID, a host that is not production (localhost, previews), or no consent: nothing loads, nothing is sent.
   Events carry no names, email addresses, phone numbers or form contents. */
(function () {
  var body = document.body;
  var id = (body.getAttribute('data-ga4') || '').trim();
  var hosts = (body.getAttribute('data-ga4-hosts') || '').split(',').map(function (h) { return h.trim().toLowerCase(); }).filter(Boolean);
  var banner = document.getElementById('consent');
  var reopen = [].slice.call(document.querySelectorAll('[data-consent-open]'));
  if (!/^G-[A-Z0-9]{4,}$/.test(id) || hosts.indexOf(location.hostname.toLowerCase()) === -1) return; // disabled or not production

  var KEY = 'np-analytics-consent', DAYS = 180;
  function read() {
    try { var v = JSON.parse(localStorage.getItem(KEY)); return v && Date.now() - v.at < DAYS * 864e5 ? v.choice : null; } catch (e) { return null; }
  }
  function write(choice) { try { localStorage.setItem(KEY, JSON.stringify({ choice: choice, at: Date.now() })); } catch (e) {} }

  var loaded = false, queue = [];
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  function load() {
    if (loaded) return;
    loaded = true;
    gtag('consent', 'default', { analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
    gtag('js', new Date());
    gtag('config', id, { allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id);
    document.head.appendChild(s);
    queue.splice(0).forEach(function (e) { gtag('event', e[0], e[1]); });
  }
  function removeCookies() { // when consent is withdrawn
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (/^_ga/.test(name)) {
        var parts = location.hostname.split('.');
        for (var i = 0; i < parts.length - 1; i++) {
          document.cookie = name + '=; Max-Age=0; path=/; domain=.' + parts.slice(i).join('.');
        }
        document.cookie = name + '=; Max-Age=0; path=/';
      }
    });
  }
  function track(name, params) {
    if (read() !== 'granted') return;
    if (loaded) gtag('event', name, params || {}); else queue.push([name, params || {}]);
  }

  // Consent banner
  function openBanner() { banner.hidden = false; var b = banner.querySelector('button'); if (b) b.focus({ preventScroll: true }); }
  function choose(choice) {
    var was = read();
    write(choice);
    banner.hidden = true;
    if (choice === 'granted') load();
    else if (was === 'granted') { removeCookies(); location.reload(); }
  }
  if (banner) {
    banner.querySelector('[data-consent=accept]').addEventListener('click', function () { choose('granted'); });
    banner.querySelector('[data-consent=reject]').addEventListener('click', function () { choose('denied'); });
    reopen.forEach(function (el) { el.hidden = false; el.addEventListener('click', function (e) { e.preventDefault(); openBanner(); }); });
    var c = read();
    if (c === 'granted') load(); else if (c === null) banner.hidden = false;
  }

  // Click events: the kind of link only, never the address of an email or phone link
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var href = a.getAttribute('href'), where = a.closest('header') ? 'header' : a.closest('footer') ? 'footer' : 'page';
    var label = a.getAttribute('data-track') || '';
    if (/^mailto:/i.test(href)) track('email_click', { link_location: where });
    else if (/^tel:/i.test(href)) track('phone_click', { link_location: where });
    else if (/calendar\.google\.com/.test(href)) track('booking_click', { link_location: where });
    else if (/\/contact\/?(index\.html)?(\?|#|$)/.test(href)) track('contact_cta_click', { link_location: where, cta: label || 'contact' });
    else if (/case-studies\//.test(href)) track('case_study_click', { case_study: href.replace(/^.*case-studies\/([^/?#]+).*$/, '$1') });
    else if (/\.pdf(\?|#|$)/i.test(href)) track('file_download', { file_name: href.split('/').pop().split(/[?#]/)[0] });
    else if (/linkedin\.com/.test(href)) track('linkedin_click', { link_location: where });
  });

  // Section views on the homepage (services, case studies, AI-first, about, contact)
  if ('IntersectionObserver' in window) {
    var seen = {};
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var s = en.target.getAttribute('data-section');
        if (en.isIntersecting && !seen[s]) { seen[s] = true; track('section_view', { section: s }); io.unobserve(en.target); }
      });
    }, { threshold: 0.35 });
    [].forEach.call(document.querySelectorAll('[data-section]'), function (el) { io.observe(el); });
  }

  // Events from the project brief (contact.js): step reached and successful submission, without any answers
  document.addEventListener('np:track', function (e) { if (e.detail && e.detail.name) track(e.detail.name, e.detail.params); });
})();
