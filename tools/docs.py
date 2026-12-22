"""Source text for the two PDFs (capability statement EN/FI and CV). Run tools/make_pdfs.js after editing."""
CSS = """
@font-face{font-family:Inter;src:url(../assets/fonts/inter-latin-wght-normal.woff2) format('woff2');font-weight:100 900}
@font-face{font-family:Inter;src:url(../assets/fonts/inter-latin-ext-wght-normal.woff2) format('woff2');font-weight:100 900;unicode-range:U+0100-02BA,U+1E00-1E9F}
@font-face{font-family:Manrope;src:url(../assets/fonts/manrope-latin-wght-normal.woff2) format('woff2');font-weight:200 800}
@page{size:A4;margin:16mm 16mm 14mm}
body{font-family:Inter,sans-serif;color:#202A31;font-size:9.6pt;line-height:1.45;margin:0}
h1{font-family:Manrope,sans-serif;font-weight:800;letter-spacing:.06em;font-size:20pt;margin:0}
.role{color:#4E5A61;margin:2px 0 8px;font-size:9.5pt}
.contact{font-size:8.8pt;color:#202A31;border-top:3px solid #202A31;border-bottom:1px solid #D8D2C7;padding:6px 0;margin-bottom:12px;display:flex;flex-wrap:wrap;gap:4px 18px}
.contact a{color:#244B40;text-decoration:none}
h2{font-family:Manrope,sans-serif;font-weight:700;font-size:11.5pt;color:#244B40;margin:14px 0 6px;padding-bottom:3px;border-bottom:1px solid #D8D2C7;break-after:avoid}
h3{font-size:10pt;margin:8px 0 1px;break-after:avoid}
.meta{color:#4E5A61;font-size:8.8pt;margin:0 0 3px}
p{margin:0 0 6px}ul{margin:2px 0 6px;padding-left:15px}li{margin:0 0 2px}
table{width:100%;border-collapse:collapse;font-size:9pt}td,th{text-align:left;vertical-align:top;padding:4px 8px 4px 0;border-bottom:1px solid #EAE5DC}th{font-weight:600;width:28%}
td.s{color:#4E5A61;width:20%}
.two{display:flex;gap:18px}.two>div{flex:1}
.note{font-size:8.3pt;color:#4E5A61;margin-top:10px}
.lead{font-size:10.3pt}
section{break-inside:avoid}
"""
def page(title, lang, body):
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>'

VERSION = {'en': 'Version 1.1, December 2026', 'fi': 'Versio 1.1, joulukuu 2026'}

def web(site):
    return site['base_url'].split('://',1)[-1].rstrip('/')

CONTACT = ('<div class="contact"><span>{email}</span><span>{phone}</span><span>{web}</span>'
           '<span>linkedin.com/in/neha-pandey-dev</span><span>github.com/Pneha1234</span><span>{city}</span></div>')

CAP2 = {
 'en': dict(title='Neha Pandey, capability statement', lang='en',
  role='Independent software engineering and AI consultant', place='Vantaa, Finland',
  tagline='Thoughtful engineering. Practical outcomes.',
  lead='I help companies build, modernise and scale backend systems, SaaS platforms and AI features, and I build privacy, security and AI governance into the software itself rather than bolting them on later.',
  glance='At a glance', stats=[('7+ years','Python backend engineering in production'),('22 engineers','across four fintech teams I led'),('Multi-tenant SaaS','a large platform I architected'),('Finland + EU','on-site in the Helsinki region, remote across Europe')],
  h_help='What I help with', help=[('Software engineering','Build and modernise production backends: APIs, integrations and data models that are tested and documented.'),
   ('SaaS architecture','Scale a SaaS platform securely, with a clear tenant and access model and a staged modernisation plan.'),
   ('AI engineering','Put AI to work in real business workflows, with evaluation, human oversight and an audit trail.'),
   ('Security and governance','Make software privacy-aware and ready for GDPR, the EU AI Act and security reviews.'),
   ('AI-first software engineering','Deliver more without lowering quality, using AI coding agents inside written rules, automated checks and human review.')],
  h_ways='Ways to work with me', price_note='Prices exclude VAT and are open to negotiation depending on scope and length.', ways=[('Architecture and technology assessment','From €3,500, fixed price, one to two weeks','Your current system reviewed, risks identified and a prioritised technical roadmap.'),
   ('Software and AI development','From €85/h, or per project','New features, backend modernisation and AI integration, delivered ready for production.'),
   ('Fractional CTO and technical leadership','From €3,500/month','Architecture decisions, engineering processes, team leadership and delivery oversight.')],
  h_how='How I work', how=['A short discovery call, then a written proposal with scope, deliverables, price and how changes are handled.','Work happens in your repository and through your review and release process.','AI speeds up the work, but I stay responsible for it. AI-generated code is untrusted until it is reviewed and verified, and I review and merge every change myself.','You keep control of your code, data, credentials, AI providers and release approvals.'],
  h_exp='Selected experience', exp=[('Multi-tenant B2B SaaS, Europe','Architecture and engineering leadership; a multi-level tenant model, privacy engineering, audit trails and responsible AI built into the product.'),
   ('Fintech payments platform','Led four teams (22 engineers); fraud rules cut false-positive flags per 1,000 transactions by about 20%.'),
   ('Real-time data on AWS','Serverless ingestion with API Gateway, Lambda, Kinesis and SQS, feeding services on ECS and Aurora PostgreSQL.'),
   ('Healthcare platform','Core workflows and data model for appointments, prescriptions and payments.')],
  h_tech='Technology', tech=['Python, Django, FastAPI, Flask','PostgreSQL, Redis, Celery, RabbitMQ','AWS: ECS, Lambda, API Gateway, SQS, Kinesis, Aurora','Docker, CI/CD, OAuth2 and JWT','LLMs, RAG, AI agents, MCP, evaluation'],
  h_cred='Recognition', cred=['Verisk Way To Go Award, 2022 (twice)','Speaker, Google DevFest 2021','Open-source contributor, Canonical cloud-init','AI Agents Intensive, Google and Kaggle, 2025'],
  h_contact='Contact', cta='Start with a short call. Send a brief at {web}/contact or email me.'),
 'fi': dict(title='Neha Pandey, osaamiskuvaus', lang='fi',
  role='Itsenäinen ohjelmistokehityksen ja tekoälyn konsultti', place='Vantaa',
  tagline='Harkittua ohjelmistotyötä. Käytännön tuloksia.',
  lead='Autan yrityksiä rakentamaan, uudistamaan ja skaalaamaan backend-järjestelmiä, SaaS-alustoja ja tekoälyominaisuuksia. Rakennan tietosuojan, tietoturvan ja tekoälyn hallinnan osaksi itse ohjelmistoa sen sijaan, että ne lisättäisiin jälkikäteen.',
  glance='Lyhyesti', stats=[('7+ vuotta','Python-backend-kehitystä tuotannossa'),('22 kehittäjää','johtamissani neljässä fintech-tiimissä'),('Monivuokralainen SaaS','suunnittelemani laaja alusta'),('Suomi + EU','paikan päällä pääkaupunkiseudulla, etänä koko Euroopassa')],
  h_help='Missä autan', help=[('Ohjelmistokehitys','Tuotannon backendit rakennettuina ja uudistettuina: testatut ja dokumentoidut rajapinnat, integraatiot ja tietomallit.'),
   ('SaaS-arkkitehtuuri','SaaS-alusta, joka kasvaa turvallisesti: selkeä vuokralais- ja käyttöoikeusmalli sekä vaiheistettu uudistussuunnitelma.'),
   ('Tekoälykehitys','Tekoäly osaksi oikeita liiketoiminnan prosesseja arvioinnin, ihmisen valvonnan ja kirjausketjun kanssa.'),
   ('Tietoturva ja hallinta','Tietosuojan huomioiva ohjelmisto, valmis GDPR:ään, EU:n tekoälysäädökseen ja tietoturva-arviointeihin.'),
   ('AI-first-ohjelmistokehitys','Enemmän valmista ilman laadun heikkenemistä: tekoälykoodausagentit kirjattujen sääntöjen, automaattisten tarkistusten ja ihmisen katselmoinnin sisällä.')],
  h_ways='Yhteistyön muodot', price_note='Hinnat ilman arvonlisäveroa, ja niistä voi neuvotella laajuuden ja keston mukaan.', ways=[('Arkkitehtuuri- ja teknologia-arviointi','Alkaen 3 500 €, kiinteä hinta, 1–2 viikkoa','Nykyinen järjestelmä arvioituna, riskit tunnistettuina ja priorisoitu tekninen tiekartta.'),
   ('Ohjelmisto- ja tekoälykehitys','Alkaen 85 €/h tai projektikohtainen','Uudet ominaisuudet, backendien uudistaminen ja tekoälyintegraatiot tuotantovalmiina.'),
   ('Osa-aikainen CTO ja tekninen johtaminen','Alkaen 3 500 €/kk','Arkkitehtuuripäätökset, kehitysprosessit, tiimin johtaminen ja toimituksen ohjaus.')],
  h_how='Miten työskentelen', how=['Lyhyt kartoituspuhelu ja sen jälkeen kirjallinen tarjous, jossa on laajuus, tuotokset, hinta ja muutosten käsittely.','Työ tehdään teidän repositoriossanne ja teidän katselmointi- ja julkaisuprosessinne kautta.','Tekoäly nopeuttaa työtä, mutta vastuu pysyy minulla. Tekoälyn tuottamaan koodiin ei luoteta ennen katselmointia ja varmennusta, ja katselmoin ja yhdistän jokaisen muutoksen itse.','Päätösvalta koodista, datasta, tunnuksista, tekoälypalveluista ja julkaisuista pysyy teillä.'],
  h_exp='Valittuja kokemuksia', exp=[('Monivuokralainen B2B SaaS, Eurooppa','Arkkitehtuuri ja teknisen työn johtaminen; monitasoinen vuokralaismalli, tietosuoja, audit-loki ja vastuullinen tekoäly rakennettuina tuotteeseen.'),
   ('Fintech-maksualusta','Johdin neljää tiimiä (22 kehittäjää); suunnittelin rajapintoja ja petostentunnistussääntöjä, ja virheelliset hälytykset tuhatta maksutapahtumaa kohden vähenivät tiimien yhteistyönä noin 20 %.'),
   ('Reaaliaikainen data AWS:ssä','Serverless-vastaanotto API Gatewaylla, Lambdalla, Kinesiksellä ja SQS:llä ECS- ja Aurora PostgreSQL -palveluihin.'),
   ('Terveydenhuollon alusta','Ajanvarausten, reseptien ja maksujen keskeiset työnkulut ja tietomalli.')],
  h_tech='Teknologiat', tech=['Python, Django, FastAPI, Flask','PostgreSQL, Redis, Celery, RabbitMQ','AWS: ECS, Lambda, API Gateway, SQS, Kinesis, Aurora','Docker, CI/CD, OAuth2 ja JWT','LLM-mallit, RAG, tekoälyagentit, MCP, arviointi'],
  h_cred='Tunnustukset', cred=['Verisk Way To Go -palkinto 2022 (kahdesti)','Puhuja, Google DevFest 2021','Avoimen lähdekoodin kehittäjä, Canonical cloud-init','AI Agents Intensive, Google ja Kaggle, 2025'],
  h_contact='Yhteystiedot', cta='Aloitetaan lyhyellä puhelulla: {web}/fi/contact'),
}
CAP_CSS = """
@font-face{font-family:Inter;src:url(../assets/fonts/inter-latin-wght-normal.woff2) format('woff2');font-weight:100 900}
@font-face{font-family:Inter;src:url(../assets/fonts/inter-latin-ext-wght-normal.woff2) format('woff2');font-weight:100 900;unicode-range:U+0100-02BA,U+1E00-1E9F}
@font-face{font-family:Manrope;src:url(../assets/fonts/manrope-latin-wght-normal.woff2) format('woff2');font-weight:200 800}
@font-face{font-family:Manrope;src:url(../assets/fonts/manrope-latin-ext-wght-normal.woff2) format('woff2');font-weight:200 800;unicode-range:U+0100-02BA,U+1E00-1E9F}
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,sans-serif;color:#202A31;font-size:8.2pt;line-height:1.38;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:296mm;overflow:hidden;display:grid;grid-template-columns:64mm 1fr;grid-template-rows:auto 1fr auto}
header{grid-column:1/-1;background:#F5F3EE;padding:7mm 14mm 5mm;border-bottom:1px solid #D8D2C7;display:flex;justify-content:space-between;align-items:flex-end;gap:10mm}
.wm{font-family:Manrope,sans-serif;font-weight:800;letter-spacing:.08em;font-size:21pt;margin:0;line-height:1}
.role{margin:4px 0 0;font-size:9.5pt;color:#3E4A51}
.tag{font-family:Manrope,sans-serif;font-weight:600;color:#244B40;font-size:9.5pt;text-align:right;margin:0}
aside{background:#202A31;color:#D5DADD;padding:8mm 7mm 8mm 9mm}
aside h3{font-family:Manrope,sans-serif;color:#F5F3EE;font-size:9pt;font-weight:700;letter-spacing:.04em;margin:0 0 6px;padding-bottom:4px;border-bottom:1px solid #3A464E}
aside section{margin-bottom:5.5mm}
.stat{margin:0 0 7px}.stat b{display:block;font-family:Manrope,sans-serif;font-size:14pt;color:#A8B5AA;line-height:1.1}.stat span{font-size:8pt}
aside ul{margin:0;padding:0;list-style:none}aside li{padding:2.5px 0;font-size:8.2pt}
aside .c{font-size:8.3pt;line-height:1.6;word-break:break-word}
main{padding:7mm 13mm 4mm 10mm}
.lead{font-family:Manrope,sans-serif;font-weight:500;font-size:10.4pt;line-height:1.42;margin:0 0 4.5mm;color:#202A31}
h2{font-family:Manrope,sans-serif;font-weight:700;font-size:10.5pt;color:#244B40;margin:0 0 3mm;display:flex;align-items:center;gap:8px}
h2::after{content:"";flex:1;height:1px;background:#D8D2C7}
.block{margin-bottom:3.2mm}
.help{display:grid;grid-template-columns:1fr 1fr;gap:2.4mm 6mm}
.help div{border-left:2.5px solid #244B40;padding-left:3mm}.help b{display:block;font-size:8.9pt}
.help div:last-child{grid-column:1/-1;border-left-color:#202A31;background:#F5F3EE;padding:2.5mm 3mm}
.pn{margin:1.6mm 0 0;font-size:7.4pt;color:#4E5A61}
.ways{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}
.ways div{border:1px solid #D8D2C7;border-top:2.5px solid #202A31;padding:2.5mm 3mm}.ways div:first-child{border-top-color:#244B40}
.ways b{display:block;font-family:Manrope,sans-serif;font-size:8.9pt;line-height:1.3;margin-bottom:2px}.ways i{display:block;font-style:normal;color:#244B40;font-weight:600;font-size:7.9pt;margin-bottom:3px}
ul.how{margin:0;padding-left:4mm}ul.how li{margin-bottom:2px}
.exp div{display:grid;grid-template-columns:38mm 1fr;gap:4mm;padding:2px 0 4px;border-bottom:1px solid #EAE5DC}.exp b{font-size:8.7pt}
footer{grid-column:1/-1;border-top:1px solid #D8D2C7;padding:2.8mm 14mm;display:flex;justify-content:space-between;gap:6mm;font-size:7.6pt;color:#4E5A61;background:#F5F3EE}
footer b{color:#244B40}
html[lang=fi] body{font-size:7.85pt}
html[lang=fi] .lead{font-size:9.9pt;margin-bottom:3.5mm}
html[lang=fi] .block{margin-bottom:3mm}
"""
def capability(lang, site):
    c = CAP2[lang]
    stats=''.join(f'<p class="stat"><b>{a}</b><span>{b}</span></p>' for a,b in c['stats'])
    tech=''.join(f'<li>{x}</li>' for x in c['tech']); cred=''.join(f'<li>{x}</li>' for x in c['cred'])
    helps=''.join(f'<div><b>{a}</b>{b}</div>' for a,b in c['help'])
    ways=''.join(f'<div><b>{a}</b><i>{p}</i>{d}</div>' for a,p,d in c['ways'])
    how=''.join(f'<li>{x}</li>' for x in c['how'])
    exp=''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in c['exp'])
    body=(f'<div class="page"><header><div><p class="wm">NEHA PANDEY</p><p class="role">{c["role"]} · {c["place"]}</p></div><p class="tag">{c["tagline"]}</p></header>'
      f'<aside><section><h3>{c["glance"]}</h3>{stats}</section>'
      f'<section><h3>{c["h_tech"]}</h3><ul>{tech}</ul></section>'
      f'<section><h3>{c["h_cred"]}</h3><ul>{cred}</ul></section>'
      f'<section><h3>{c["h_contact"]}</h3><p class="c">{site["email"]}<br>{site["phone_display"]}<br>{web(site)}<br>linkedin.com/in/neha-pandey-dev</p></section></aside>'
      f'<main><p class="lead">{c["lead"]}</p>'
      f'<div class="block"><h2>{c["h_help"]}</h2><div class="help">{helps}</div></div>'
      f'<div class="block"><h2>{c["h_ways"]}</h2><div class="ways">{ways}</div><p class="pn">{c["price_note"]}</p></div>'
      f'<div class="block"><h2>{c["h_how"]}</h2><ul class="how">{how}</ul></div>'
      f'<div class="block exp"><h2>{c["h_exp"]}</h2>{exp}</div></main>'
      f'<footer><span>{c["cta"].format(web=web(site))}</span><span>{VERSION[lang]}</span><b>{web(site)}</b></footer></div>')
    return f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{c["title"]}</title><style>{CAP_CSS}</style></head><body>{body}</body></html>'

def cv(site):
    jobs = [
     ('Chief Technology Officer, Zooly B.V.', 'June 2025 to present. Joined as Senior Software Engineer (Technical Architect / Principal Engineer) through Global Staffing Support.',
      ['Lead and mentor the engineering team, set technical direction and delivery standards, and take part in engineering hiring.',
       'Work with product stakeholders on the roadmap and coordinate technical direction with partner engineering teams.',
       'Own the end-to-end architecture of a multi-tenant recruitment platform (Django 5.2 and DRF) with a five-level scoping model, Platform → Tenant → Marketplace → Client → Vendor, and tenant-isolated data access across the whole application.',
       'Designed and shipped a content moderation engine with taxonomy-based classification, case management and moderator scope enforcement.',
       'Built JWT authentication and RBAC permission scoping across tenant, marketplace and client boundaries, and Celery/RabbitMQ pipelines for invitations, retention and GDPR data-subject requests.'],
      'Python, Django, DRF, PostgreSQL, Redis, Celery, RabbitMQ, AWS, Docker, JWT/OAuth2'),
     ('Senior Python Developer (Team Lead), Vanilla Tech, Kathmandu', 'June 2024 to June 2025. Project: Merchantrade Money eWallet.',
      ['Led cross-functional delivery across four teams (backend, frontend, QA and DevOps; 22 developers) building fintech microservices.',
       'Designed APIs and integrated fraud-detection rules into the transaction monitoring pipeline, reducing false-positive flags per 1,000 transactions by about 20%.',
       'Defined API contracts with product teams so services could be built in parallel.',
       'Mentored junior developers through design reviews and shared coding practices.'],
      'Python, FastAPI, PostgreSQL, SQLAlchemy, Redis, Docker, AWS'),
     ('Software Engineer, then Senior Software Engineer, Verisk Nepal, Kathmandu', 'February 2021 to June 2024. Promoted to Senior Software Engineer in March 2023.',
      ['Owned the AWS architecture of core microservices; architected and deployed services on ECS, Lambda, SQS and Aurora PostgreSQL.',
       'Migrated legacy systems to .NET 6.0 and Python with zero downtime.',
       'Brought API response times under one second through caching and indexing.',
       'Received two Verisk Way To Go Awards for timely delivery and innovation.'],
      'Python, Flask, FastAPI, React, AWS, .NET 6.0, pytest, Git'),
     ('Associate Software Engineer, then Software Engineer, Jeevee Health, Kathmandu', 'November 2019 to January 2021.',
      ['Built a healthcare system for appointments, consultations, prescriptions and payments.',
       'Integrated a Viber chatbot and payment gateways to improve patient engagement.',
       'Designed relational data models built to scale with a growing patient base.'],
      'Python, Flask, REST APIs, SQLAlchemy')]
    jh = ''.join(f'<section><h3>{t}</h3><p class="meta">{m}</p><ul>' + ''.join(f'<li>{b}</li>' for b in bl) + f'</ul><p class="meta">{tech}</p></section>' for t, m, bl, tech in jobs)
    body = ('<h1>NEHA PANDEY</h1><p class="role">Software engineer and CTO. Independent technology consultant, Finland.</p>'
            + CONTACT.format(email=site['email'], phone=site['phone_display'], web=web(site), city='Vantaa, Finland') + '<p style="margin:2mm 0 0;font-size:8pt;color:#4E5A61">Updated December 2026</p>'
            + '<h2>Summary</h2><p class="lead">Software engineer with more than seven years of experience designing and delivering backend systems and cloud architecture, from individual contributor to technical architect and engineering leader. I own system architecture end to end, have led four cross-functional teams of 22 engineers, and work with product on roadmap and hiring decisions. Strong in AWS, Python (FastAPI, Django, Flask) and applied generative AI.</p>'
            + '<h2>Experience</h2>' + jh
            + '<div class="two"><div><h2>Skills</h2><p><strong>Core:</strong> Python, Django, DRF, FastAPI, Flask, PostgreSQL, Redis, REST API design, AWS (ECS, Lambda, API Gateway, SQS, RDS), Docker, OAuth2/JWT, system design, microservices, Git, pytest.</p><p><strong>Also:</strong> C# (.NET), GraphQL, DynamoDB, Kafka, asyncio, Sentry, CI/CD, AWS (SNS, Kinesis, CloudFormation, KMS, Secrets Manager), LLMs (OpenAI, Hugging Face), prompt engineering, vector databases, AI coding agents, Agile.</p></div>'
            + '<div><h2>Achievements</h2><ul><li>Verisk Way To Go Award, February and June 2022</li><li>Speaker, DevFest 2021 (Google Developer Group), on the Factory design pattern</li><li>Open-source contributor, Canonical cloud-init</li><li>Women Developer Academy, Women Techmakers, 2021</li><li>First Winter Nepal AI School, 2018</li><li>AI Agents Intensive, Google and Kaggle, December 2025</li><li>Generative AI with Large Language Models, Coursera, March 2024</li></ul></div></div>'
            + '<h2>Education</h2><p>BSc in Computer Science and Information Technology (CSIT)</p>')
    return page('Neha Pandey, CV', 'en', body)
