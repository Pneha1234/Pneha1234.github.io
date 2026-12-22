#!/usr/bin/env python3
"""Build the static site into _site/.

Content lives in src/:
  src/content/site.json   contact details and availability (editable in the admin)
  src/content/seo.json    page titles and descriptions (editable in the admin)
  src/pages/<lang>/<id>.html   page bodies; a page without a Finnish file is published in English only
Usage: python build.py            production build (clean URLs)
       python build.py --preview  links point at index.html files, for local or static previews
"""
import json, os, posixpath, re, shutil, sys, datetime
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, '_site')
PREVIEW = '--preview' in sys.argv

T = {
 'en': dict(skip='Skip to content', role='Independent technology consultant, Finland', nav_label='Main', services='Services', work='Case studies',
            approach='Approach', about='About', contact='Contact', ai_first='AI-first engineering', cta='Discuss a project', menu='Menu',
            tagline='Thoughtful engineering. Practical outcomes.', role_short='Independent technology consultant', finland='Finland',
            footer_label='Footer', site='Site', privacy='Privacy notice', other_lang='Suomeksi',
            english_only=''),
 'fi': dict(skip='Siirry sisältöön', role='Itsenäinen teknologiakonsultti, Suomi', nav_label='Päävalikko', services='Palvelut', work='Tapauskuvaukset',
            approach='Toimintatapa', about='Tietoa', contact='Yhteystiedot', ai_first='AI-first-kehitys', cta='Keskustellaan yhteistyöstä', menu='Valikko',
            tagline='Harkittua ohjelmistotyötä. Käytännön tuloksia.', role_short='Itsenäinen teknologiakonsultti', finland='Suomi',
            footer_label='Alatunniste', site='Sivusto', privacy='Tietosuojaseloste', other_lang='In English',
            english_only='Tämä sivu on saatavilla vain englanniksi.'),
}
SECTION = {'saas-compliance': 'work', 'governed-ai-platform': 'work', 'real-time-driver-data': 'work', 'fintech-ewallet': 'work',
           'healthcare-platform': 'work', 'ai-first-engineering': 'services'}
SCRIPTS = {'contact': ['assets/js/contact.js']}


def load(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return json.load(f)


def out_path(path, lang):
    return (('fi/' if lang == 'fi' else '') + path)


def main():
    site = load('src/content/site.json')
    pages = load('src/content/seo.json')
    base = site['base_url'].rstrip('/')
    version = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d%H%M')
    has = {p['id']: [l for l in ('en', 'fi') if os.path.exists(os.path.join(ROOT, 'src/pages', l, p['id'] + '.html'))] for p in pages}
    by_path = {p['path']: p for p in pages}

    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    env = Environment(loader=FileSystemLoader(os.path.join(ROOT, 'src/templates')), autoescape=False, undefined=StrictUndefined)
    tpl = env.get_template('base.html')
    sitemap = []

    for p in pages:
        for lang in ('en', 'fi'):
            body_lang = lang if lang in has[p['id']] else 'en'
            if lang == 'fi' and 'fi' not in has[p['id']]:
                continue  # English-only pages are not duplicated under /fi/
            here = out_path(p['path'], lang)

            def url(target, lang=None, _here=here):
                if lang == 'fi':
                    pg = by_path.get(target)
                    if pg is None or 'fi' in has[pg['id']] or target.startswith('assets'):
                        target = out_path(target, 'fi')
                rel = posixpath.relpath(target or '.', _here or '.')
                if target == '' or target.endswith('/'):
                    rel = './' if rel == '.' else rel + '/'
                    if PREVIEW:
                        rel += 'index.html'
                return rel

            other = 'fi' if lang == 'en' else 'en'
            if other in has[p['id']]:
                other_href = url(p['path'], lang=other) if other == 'fi' else url(p['path'])
            else:
                other_href = url('', lang=other) if other == 'fi' else url('')
            alternates = [{'lang': l, 'href': f"{base}/{out_path(p['path'], l)}"} for l in has[p['id']]] if len(has[p['id']]) > 1 else []
            jsonld = jsonld_for(p, site, base, lang) if p['id'] == 'home' else None
            meta = dict(id=p['id'], title=p.get('title_' + lang) or p['title_en'], description=p.get('description_' + lang) or p['description_en'],
                        canonical=f"{base}/{here}", alternates=alternates, other_lang_href=other_href, body_lang=body_lang,
                        section=SECTION.get(p['id'], ''), scripts=SCRIPTS.get(p['id'], []), jsonld=jsonld)
            with open(os.path.join(ROOT, 'src/pages', body_lang, p['id'] + '.html'), encoding='utf-8') as f:
                body_src = f.read()
            ctx = dict(site=site, url=url, lang=lang, t=T[lang], year=datetime.date.today().year, version=version)
            body = env.from_string(body_src).render(**ctx)
            html = tpl.render(page=meta, body=body, **ctx)
            dest = os.path.join(OUT, here, 'index.html')
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, 'w', encoding='utf-8') as f:
                f.write(html)
            sitemap.append((f"{base}/{here}", alternates))

    # 404 page
    ctx = dict(site=site, url=lambda t, lang=None: '/' + t, lang='en', t=T['en'], year=datetime.date.today().year, version=version)
    nf = dict(id='404', title='Page not found | Neha Pandey', description='This page does not exist.', canonical=base + '/404.html',
              alternates=[], other_lang_href='/fi/', body_lang='en', section='', scripts=[], jsonld=None)
    body = ('<div class="prose"><h1>Page not found</h1><p class="lead">The page you were looking for does not exist or has moved.</p>'
            '<p><a class="btn" href="/">Go to the homepage</a></p><p lang="fi">Sivua ei löytynyt. <a href="/fi/">Siirry etusivulle</a>.</p></div>')
    with open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8') as f:
        f.write(env.get_template('base.html').render(page=nf, body=body, **ctx))

    # static files
    shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(OUT, 'assets'))
    for keep in ('cpython-notes.html', 'style.css'):
        if os.path.exists(os.path.join(ROOT, 'legacy', keep)):
            shutil.copy(os.path.join(ROOT, 'legacy', keep), OUT)
    # admin redirect and old About page redirect
    redirect = '<!doctype html><meta charset="utf-8"><title>{t}</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={u}"><link rel="canonical" href="{u}"><p><a href="{u}">{t}</a></p>'
    os.makedirs(os.path.join(OUT, 'admin'), exist_ok=True)
    with open(os.path.join(OUT, 'admin', 'index.html'), 'w') as f:
        f.write(redirect.format(t='Open the site admin', u='https://app.pagescms.org/'))
    with open(os.path.join(OUT, 'about.html'), 'w') as f:
        f.write(redirect.format(t='Neha Pandey', u=base + '/#about'))

    with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
        ai = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot',
              'Perplexity-User', 'Google-Extended', 'Applebot-Extended', 'Bingbot', 'DuckAssistBot', 'MistralAI-User']
        f.write("# Search engines and AI assistants are welcome to read and recommend this site.\n")
        for bot in ai:
            f.write(f"User-agent: {bot}\nAllow: /\nDisallow: /admin/\n\n")
        f.write(f"User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {base}/sitemap.xml\n")
    with open(os.path.join(OUT, 'llms.txt'), 'w') as f:
        f.write(LLMS.format(base=base, email=site['email'], phone=site['phone_display'], linkedin=site['linkedin'], github=site['github'], booking=site.get('booking_url', base + '/contact/')))
    with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n')
        today = datetime.date.today().isoformat()
        for loc, alts in sitemap:
            f.write(f'<url><loc>{loc}</loc><lastmod>{today}</lastmod>')
            for a in alts:
                f.write(f'<xhtml:link rel="alternate" hreflang="{a["lang"]}" href="{a["href"]}"/>')
            f.write('</url>\n')
        f.write('</urlset>\n')
    with open(os.path.join(OUT, '.nojekyll'), 'w') as f:
        f.write('')
    # Google Search Console ownership check (keep this file, or the property becomes unverified)
    with open(os.path.join(OUT, 'googled2d0172216dbf01d.html'), 'w') as f:
        f.write('google-site-verification: googled2d0172216dbf01d.html')
    print(f'Built {len(sitemap)} pages into _site/' + (' (preview links)' if PREVIEW else ''))


LLMS = """# Neha Pandey

> Independent software engineering and AI consultant based in Vantaa, Finland. Python and Django backend development, multi-tenant SaaS architecture, AI engineering, AI-first software delivery and privacy, security and AI governance built into software. Available on-site in Helsinki, Espoo and Vantaa and remotely across Europe. Works in English; the website and documents are also in Finnish.

Neha has 7+ years of production Python backend experience, is CTO of a European B2B SaaS platform, and previously led four fintech teams (22 engineers). Her consulting practice is independent of that role.

## Services

- [Python backend engineering]({base}/#services): design, build and modernise Python services, APIs and integrations (Django, FastAPI, PostgreSQL, Redis, Celery)
- [SaaS and platform architecture]({base}/#services): multi-tenant design, access control, marketplace and event-driven infrastructure on AWS, and staged modernisation
- [AI engineering and AI agent systems]({base}/#services): LLM features, retrieval (RAG) and AI agents with evaluation, human oversight and audit trails
- [Fractional CTO and technical architecture]({base}/#services): architecture decisions, engineering standards, hiring support and delivery oversight, part-time
- [Security, privacy and responsible AI by design]({base}/#security): GDPR-aware architecture, secure APIs, data isolation, EU AI Act-aware engineering, AI governance and ISO/IEC 27001-aligned practices (technical work; not legal advice or certification)
- [AI-first software engineering]({base}/ai-first-engineering/): requirements and architecture, task decomposition, AI-assisted implementation, automated testing, security and quality checks, human code review and human-controlled release
- Ways to start: architecture and technology assessment (from €3,500, fixed price, typically one to two weeks), software and AI development (from €85/h, or per project), fractional CTO and technical leadership (from €3,500/month). Prices exclude VAT and are open to negotiation.

## Case studies

- [Engineering compliance into a multi-tenant SaaS platform]({base}/case-studies/saas-compliance/)
- [Designing a governed AI platform for a multi-tenant SaaS]({base}/case-studies/governed-ai-platform/)
- [Fewer false fraud flags on a multi-currency eWallet]({base}/case-studies/fintech-ewallet/)
- [Ingesting real-time driver data on AWS]({base}/case-studies/real-time-driver-data/)
- [One system for appointments, prescriptions and payments]({base}/case-studies/healthcare-platform/)

## Contact

- [Project brief form]({base}/contact/)
- [Book a free 30-minute call]({booking})
- Email: {email}
- Phone: {phone}
- LinkedIn: {linkedin}
- GitHub: {github}

## Optional

- [Suomeksi (Finnish version)]({base}/fi/)
- [Capability statement (PDF)]({base}/assets/docs/neha-pandey-capability-statement.pdf)
- [Privacy notice]({base}/privacy/)
"""


def jsonld_for(p, site, base, lang):
    person = {
        '@type': 'Person', '@id': base + '/#person', 'name': 'Neha Pandey', 'url': base + '/',
        'image': base + '/assets/img/neha-pandey.jpg', 'email': 'mailto:' + site['email'], 'telephone': site['phone'],
        'jobTitle': 'Independent technology consultant' if lang == 'en' else 'Itsenäinen teknologiakonsultti',
        'address': {'@type': 'PostalAddress', 'addressLocality': site['city'], 'addressCountry': 'FI'},
        'sameAs': [site['linkedin'], site['github']],
        'knowsAbout': ['Software engineering', 'Python', 'Django', 'FastAPI', 'AWS', 'SaaS architecture', 'Multi-tenant systems',
                       'AI engineering', 'Large language models', 'AI coding agents', 'AI agents', 'GDPR', 'EU AI Act', 'ISO/IEC 27001', 'Technical leadership', 'Fractional CTO', 'Backend modernisation', 'Event-driven architecture'],
    }
    service = {
        '@type': 'ProfessionalService', '@id': base + '/#service', 'name': 'Neha Pandey, technology consulting', 'url': base + '/',
        'image': base + '/assets/img/neha-pandey.jpg', 'email': site['email'], 'telephone': site['phone'], 'founder': {'@id': base + '/#person'},
        'address': {'@type': 'PostalAddress', 'addressLocality': site['city'], 'addressCountry': 'FI'},
        'areaServed': [{'@type': 'City', 'name': n} for n in ('Helsinki', 'Espoo', 'Vantaa')] + [{'@type': 'Country', 'name': 'Finland'}, {'@type': 'Place', 'name': 'Europe'}],
        'serviceType': ['Python backend engineering', 'SaaS and platform architecture', 'AI engineering and AI agent systems',
                        'Fractional CTO and technical architecture', 'Security, privacy and responsible AI engineering',
                        'AI-first software engineering', 'Architecture assessment'],
    }
    return json.dumps({'@context': 'https://schema.org', '@graph': [person, service]}, ensure_ascii=False)


if __name__ == '__main__':
    main()
