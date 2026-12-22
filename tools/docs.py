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

CONTACT = ('<div class="contact"><span>{email}</span><span>{phone}</span><span>nehapandey.fi</span>'
           '<span>linkedin.com/in/neha-pandey-dev</span><span>github.com/Pneha1234</span><span>{city}</span></div>')

CAP = {
 'en': dict(title='Neha Pandey, capability statement', role='Independent technology consultant, Finland. Thoughtful engineering. Practical outcomes.', city='Vantaa, Finland',
  lead='I’m a software engineer and CTO based in Vantaa, with more than seven years of Python backend engineering in production. I help companies build, fix and grow backend systems, multi-tenant SaaS platforms and AI features, and I turn GDPR, EU AI Act and security requirements into controls that live in the code. I work on-site in Helsinki, Espoo and Vantaa, and remotely across Europe.',
  h_services='What you receive', h_eng='Engagement', h_del='Deliverable', h_shape='Typical shape',
  services=[('Architecture assessment','Written technical findings and prioritised recommendations, walked through with your team','Fixed scope, typically one to two weeks'),
   ('Backend and platform development','Tested APIs, integrations and data models, with documented implementation','Fixed-scope project or ongoing'),
   ('SaaS architecture','A tenant and access model, architecture decision records and a staged modernisation plan','Project'),
   ('AI integration','Working AI features with evaluation, human oversight and an audit trail','Project'),
   ('Compliance and security engineering','GDPR, AI Act and security requirements built into the product as controls, with the evidence behind them','Project'),
   ('AI-first workflow consulting','A practical AI development workflow for your team: written rules, guardrails and a verification strategy','Short engagement'),
   ('Technical leadership','Architecture decisions, engineering reviews and delivery guidance for your team','Monthly')],
  h_work='Selected work',
  work=[('Compliance engineering for a multi-tenant SaaS platform','CTO and technical architect, 2025 to present','A five-level tenant model across 40+ Django apps, GDPR rights workflows, legal holds, consent and retention, a tamper-evident audit trail, AI disclosure and human review, and security engineering for ISO/IEC 27001 readiness.'),
   ('A governed AI platform for a multi-tenant SaaS','Architecture design','A design in which AI makes suggestions and people make the decisions: a policy resolver, model gateway, suggestion ledger and evaluation gates, with no data shared between customers.'),
   ('Fintech: multi-currency eWallet backend','Senior Python Developer and team lead, Vanilla Tech, 2024 to 2025','Led four teams (22 engineers). Designed APIs and integrated fraud-detection rules into transaction monitoring; false-positive flags fell by about 20% as a team result.'),
   ('Real-time driver data on AWS','Senior software engineer','A serverless pipeline with API Gateway, Lambda, Kinesis, SQS and ECS, with dead-letter queues, idempotent writes and CloudWatch alarms.')],
  h_ai='How I work with AI', ai='I build software with AI coding agents at almost every step, inside written rules that tools enforce: command guardrails, rule checks on every commit and push, and read-only review agents. AI-generated code is untrusted until it is reviewed and verified, and I review and merge every change myself.',
  h_tech='Technology', tech='Python, Django, Django REST Framework, FastAPI, Flask, PostgreSQL, Redis, Celery, RabbitMQ, AWS (ECS, Lambda, API Gateway, SQS, Kinesis, Aurora PostgreSQL), Docker, JWT and OAuth2, LLMs, RAG, AI agents, MCP, evaluation, pytest, CI/CD',
  h_cred='Recognition', cred=['Verisk Way To Go Award, February and June 2022','Speaker, DevFest 2021, Google Developer Group','Open-source contributor, Canonical cloud-init','AI Agents Intensive, Google and Kaggle, December 2025','Generative AI with Large Language Models, Coursera, March 2024'],
  h_how='How an engagement runs', how='A short discovery call, then a written proposal with scope, deliverables, price and how changes are handled. Work is delivered in your repository, through your review and release process, followed by documentation and handover or continued hourly or monthly support. Rates are agreed per engagement.',
  note='My consulting practice is independent of my role at Zooly and is not endorsed by it.'),
 'fi': dict(title='Neha Pandey, osaamiskuvaus', role='Itsenäinen teknologiakonsultti, Suomi. Harkittua ohjelmistotyötä. Käytännön tuloksia.', city='Vantaa',
  lead='Olen vantaalainen ohjelmistokehittäjä ja teknologiajohtaja (CTO), ja minulla on yli seitsemän vuoden kokemus Python-backend-kehityksestä tuotannossa. Autan yrityksiä rakentamaan, korjaamaan ja kasvattamaan backend-järjestelmiä, monivuokralaisia SaaS-alustoja ja tekoälyominaisuuksia sekä muutan GDPR:n, EU:n tekoälysäädöksen ja tietoturvan vaatimukset koodissa toimiviksi tarkistuksiksi. Työskentelen paikan päällä Helsingissä, Espoossa ja Vantaalla sekä etänä koko Euroopassa.',
  h_services='Mitä saat', h_eng='Toimeksianto', h_del='Tuotos', h_shape='Tyypillinen muoto',
  services=[('Arkkitehtuuriarviointi','Kirjalliset tekniset havainnot ja priorisoidut suositukset, jotka käydään läpi tiimisi kanssa','Kiinteä laajuus, yleensä 1–2 viikkoa'),
   ('Backend- ja alustakehitys','Testatut rajapinnat, integraatiot ja tietomallit sekä dokumentoitu toteutus','Kiinteä projekti tai jatkuva'),
   ('SaaS-arkkitehtuuri','Vuokralais- ja käyttöoikeusmalli, kirjatut arkkitehtuuripäätökset ja vaiheistettu modernisointisuunnitelma','Projekti'),
   ('Tekoälyintegraatio','Toimivat tekoälyominaisuudet, joissa on arviointi, ihmisen valvonta ja kirjausketju','Projekti'),
   ('Vaatimustenmukaisuus ja tietoturva','GDPR:n, EU:n tekoälysäädöksen ja tietoturvan vaatimukset rakennettuina tuotteeseen kontrolleiksi, todisteineen','Projekti'),
   ('AI-first-työtapojen konsultointi','Käytännöllinen tekoälyavusteinen kehitystyötapa tiimillesi: kirjatut säännöt, suojaukset ja varmennusstrategia','Lyhyt toimeksianto'),
   ('Tekninen johtaminen','Arkkitehtuuripäätökset, tekniset katselmoinnit ja toimituksen ohjaus tiimillesi','Kuukausittain')],
  h_work='Valittuja töitä',
  work=[('Vaatimustenmukaisuus monivuokralaisessa SaaS-alustassa','Teknologiajohtaja ja tekninen arkkitehti, 2025–','Viisitasoinen vuokralaismalli yli 40 Django-sovelluksessa, GDPR-oikeuksien työnkulut, oikeudelliset säilytysvelvoitteet, suostumukset ja säilytysajat, peukaloinnin paljastava audit-loki, tekoälyn käytön ilmoittaminen ja ihmisen tarkistus sekä ISO/IEC 27001 -valmiutta tukeva tietoturvatyö.'),
   ('Hallittu tekoälyalusta monivuokralaiseen SaaS-palveluun','Arkkitehtuurisuunnitelma','Suunnitelma, jossa tekoäly ehdottaa ja ihminen päättää: käytäntöjen ratkaisija, mallien yhdyskäytävä, ehdotusrekisteri ja arviointiportit, eikä asiakkaiden data sekoitu keskenään.'),
   ('Fintech: monivaluuttaisen e-lompakon backend','Senior Python Developer ja tiiminvetäjä, Vanilla Tech, 2024–2025','Johdin neljää tiimiä (22 kehittäjää). Suunnittelin rajapintoja ja integroin petostentunnistussääntöjä maksujen valvontaan; virheelliset petoshälytykset vähenivät tiimien yhteistyönä noin 20 %.'),
   ('Reaaliaikainen kuljettajadata AWS:ssä','Senior software engineer','Serverless-putki API Gatewaysta, Lambdasta, Kinesiksestä, SQS:stä ja ECS:stä, mukana dead-letter-jonot, idempotentit kirjoitukset ja CloudWatch-hälytykset.')],
  h_ai='Miten työskentelen tekoälyn kanssa', ai='Kirjoitan ohjelmistoja tekoälykoodausagenttien kanssa lähes jokaisessa vaiheessa kirjattujen sääntöjen sisällä, joita työkalut valvovat: komentojen suojaukset, sääntötarkistukset jokaisessa commitissa ja pushissa sekä vain lukevat katselmointiagentit. Tekoälyn tuottamaan koodiin ei luoteta ennen kuin se on katselmoitu ja varmennettu, ja katselmoin ja yhdistän jokaisen muutoksen itse.',
  h_tech='Teknologiat', tech='Python, Django, Django REST Framework, FastAPI, Flask, PostgreSQL, Redis, Celery, RabbitMQ, AWS (ECS, Lambda, API Gateway, SQS, Kinesis, Aurora PostgreSQL), Docker, JWT ja OAuth2, LLM-mallit, RAG, tekoälyagentit, MCP, arviointi, pytest, CI/CD',
  h_cred='Tunnustukset', cred=['Verisk Way To Go -palkinto, helmikuu ja kesäkuu 2022','Puhuja, DevFest 2021, Google Developer Group','Avoimen lähdekoodin kehittäjä, Canonical cloud-init','AI Agents Intensive, Google ja Kaggle, joulukuu 2025','Generative AI with Large Language Models, Coursera, maaliskuu 2024'],
  h_how='Näin toimeksianto etenee', how='Lyhyt kartoituspuhelu ja sen jälkeen kirjallinen tarjous, jossa on laajuus, tuotokset, hinta ja muutosten käsittely. Työ toimitetaan teidän repositorioonne teidän katselmointi- ja julkaisuprosessinne kautta, ja lopuksi dokumentaatio ja luovutus tai jatkuva tunti- tai kuukausituki. Hinnat sovitaan toimeksiannoittain.',
  note='Konsultointini on itsenäistä liiketoimintaa, erillään roolistani Zoolyssä, eikä Zooly ole sen takana.'),
}

def capability(lang, site):
    c = CAP[lang]
    rows = ''.join(f'<tr><th>{a}</th><td>{b}</td><td class="s">{s}</td></tr>' for a, b, s in c['services'])
    work = ''.join(f'<section><h3>{t}</h3><p class="meta">{m}</p><p>{d}</p></section>' for t, m, d in c['work'])
    cred = ''.join(f'<li>{x}</li>' for x in c['cred'])
    body = (f'<h1>NEHA PANDEY</h1><p class="role">{c["role"]}</p>'
            + CONTACT.format(email=site['email'], phone=site['phone_display'], city=c['city'])
            + f'<p class="lead">{c["lead"]}</p>'
            + f'<h2>{c["h_services"]}</h2><table><tr><th>{c["h_eng"]}</th><th style="width:auto">{c["h_del"]}</th><th>{c["h_shape"]}</th></tr>{rows}</table>'
            + f'<h2>{c["h_work"]}</h2>{work}'
            + f'<h2>{c["h_ai"]}</h2><p>{c["ai"]}</p>'
            + f'<div class="two"><div><h2>{c["h_tech"]}</h2><p>{c["tech"]}</p></div><div><h2>{c["h_cred"]}</h2><ul>{cred}</ul></div></div>'
            + f'<h2>{c["h_how"]}</h2><p>{c["how"]}</p><p class="note">{c["note"]}</p>')
    return page(c['title'], lang, body)

def cv(site):
    jobs = [
     ('Chief Technology Officer, Zooly B.V.', 'June 2025 to present. Joined as Senior Software Engineer (Technical Architect / Principal Engineer) through Global Staffing Support.',
      ['Lead and mentor the engineering team, set technical direction and delivery standards, and take part in engineering hiring.',
       'Work with product stakeholders on the roadmap and coordinate technical direction with partner engineering teams.',
       'Own the end-to-end architecture of a multi-tenant recruitment platform (Django 5.2 and DRF) with a five-level scoping model, Platform → Tenant → Marketplace → Client → Vendor, and tenant-isolated data access across 40+ Django apps.',
       'Designed and shipped a content moderation engine with taxonomy-based classification, case management and moderator scope enforcement.',
       'Built JWT authentication and RBAC permission scoping across tenant, marketplace and client boundaries, and Celery/RabbitMQ pipelines for invitations, retention and GDPR data-subject requests.'],
      'Python, Django, DRF, PostgreSQL, Redis, Celery, RabbitMQ, AWS, Docker, JWT/OAuth2'),
     ('Senior Python Developer (Team Lead), Vanilla Tech, Kathmandu', 'June 2024 to June 2025. Project: Merchantrade Money eWallet.',
      ['Led cross-functional delivery across four teams (backend, frontend, QA and DevOps; 22 developers) building fintech microservices.',
       'Designed APIs and integrated fraud-detection rules into the transaction monitoring pipeline, reducing false-positive flags by about 20%.',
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
            + CONTACT.format(email=site['email'], phone=site['phone_display'], city='Vantaa, Finland')
            + '<h2>Summary</h2><p class="lead">Software engineer with more than seven years of experience designing and delivering backend systems and cloud architecture, from individual contributor to technical architect and engineering leader. I own system architecture end to end, have led cross-functional teams of 20+ engineers, and work with product on roadmap and hiring decisions. Strong in AWS, Python (FastAPI, Django, Flask) and applied generative AI.</p>'
            + '<h2>Experience</h2>' + jh
            + '<div class="two"><div><h2>Skills</h2><p><strong>Core:</strong> Python, Django, DRF, FastAPI, Flask, PostgreSQL, Redis, REST API design, AWS (ECS, Lambda, API Gateway, SQS, RDS), Docker, OAuth2/JWT, system design, microservices, Git, pytest.</p><p><strong>Also:</strong> C# (.NET), GraphQL, DynamoDB, Kafka, asyncio, Sentry, CI/CD, AWS (SNS, Kinesis, CloudFormation, KMS, Secrets Manager), LLMs (OpenAI, Hugging Face), prompt engineering, vector databases, AI coding agents, Agile.</p></div>'
            + '<div><h2>Achievements</h2><ul><li>Verisk Way To Go Award, February and June 2022</li><li>Speaker, DevFest 2021 (Google Developer Group), on the Factory design pattern</li><li>Open-source contributor, Canonical cloud-init</li><li>Women Developer Academy, Women Techmakers, 2021</li><li>First Winter Nepal AI School, 2018</li><li>AI Agents Intensive, Google and Kaggle, December 2025</li><li>Generative AI with Large Language Models, Coursera, March 2024</li></ul></div></div>'
            + '<h2>Education</h2><p>BSc in Computer Science and Information Technology (CSIT)</p>')
    return page('Neha Pandey, CV', 'en', body)
