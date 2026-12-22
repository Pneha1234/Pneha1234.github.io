AIP = {
"/ AI platform architecture": "/ Tekoälyalustan arkkitehtuuri",
"Designing a governed AI platform for a multi-tenant SaaS": "Hallitun tekoälyalustan suunnittelu monivuokralaiseen SaaS-palveluun",
"A secure, human-controlled architecture that brings specialised AI into complex business workflows.": "Turvallinen, ihmisen ohjaama arkkitehtuuri, joka tuo erikoistuneen tekoälyn vaativiin liiketoiminnan työnkulkuihin.",
"The business platform stays the system of record. AI helps people write, check and understand information. It does not make business decisions or change authoritative records on its own.":
 "Liiketoiminta-alusta on edelleen tietojen virallinen lähde. Tekoäly auttaa ihmisiä kirjoittamaan, tarkistamaan ja ymmärtämään tietoa. Se ei tee liiketoimintapäätöksiä eikä muuta virallisia tietoja omin päin.",
"Type": "Tyyppi", "Anonymised architecture case study": "Anonymisoitu arkkitehtuurin tapauskuvaus", "Multi-tenant B2B SaaS platform": "Monivuokralainen B2B SaaS -alusta",
"Status": "Tila", "Architecture design and engineering approach": "Arkkitehtuurisuunnitelma ja tekninen lähestymistapa",
"The engineering challenge": "Tekninen haaste", "Architectural principles": "Arkkitehtuurin periaatteet", "System architecture": "Järjestelmän arkkitehtuuri",
"Core components": "Keskeiset komponentit", "Security, privacy, governance": "Tietoturva, tietosuoja, hallinta", "Human-in-the-loop design": "Ihminen päätöksenteossa",
"Reliability and evaluation": "Luotettavuus ja arviointi", "Key engineering decisions": "Tärkeimmät tekniset päätökset", "Implementation roadmap": "Toteutuksen tiekartta",
"Lessons and trade-offs": "Opit ja kompromissit",
"A B2B platform serving many organisations wanted AI help inside its everyday workflows: drafting documents, checking submissions and explaining complex records. I designed the architecture that makes this possible without weakening tenant isolation, privacy or human accountability.":
 "Monia organisaatioita palveleva B2B-alusta halusi tekoälyn avuksi arjen työnkulkuihin: asiakirjojen luonnosteluun, lähetysten tarkistamiseen ja monimutkaisten tietojen selittämiseen. Suunnittelin arkkitehtuurin, joka tekee tämän mahdolliseksi heikentämättä vuokralaisten eristystä, tietosuojaa tai ihmisen vastuuta.",
"This page describes an architecture design. Labels show whether a part is a concept, a designed capability, a proposed implementation step or a future development. No production metrics are claimed.":
 "Tämä sivu kuvaa arkkitehtuurisuunnitelman. Merkinnät kertovat, onko osa konsepti, suunniteltu ominaisuus, ehdotettu toteutusvaihe vai tuleva kehityskohde. Tuotantolukuja ei esitetä.",
"Adding a chat box to a SaaS product is easy. Adding AI that respects which tenant a user belongs to, never sees more data than a task needs, can be audited, and never silently changes a contract or an invoice is not.":
 "Chat-ikkunan lisääminen SaaS-tuotteeseen on helppoa. Sellaisen tekoälyn lisääminen ei ole, joka kunnioittaa käyttäjän vuokralaista, ei koskaan näe enempää dataa kuin tehtävä vaatii, on auditoitavissa eikä koskaan muuta sopimusta tai laskua huomaamatta.",
"Each tenant’s data must stay invisible to every other tenant, including inside prompts.": "Jokaisen vuokralaisen datan pitää pysyä näkymättömissä kaikilta muilta, myös kehotteiden sisällä.",
"Model providers fail, change and cost money, so the platform cannot depend on one.": "Mallien tarjoajilla on katkoja, ne muuttuvat ja maksavat, joten alusta ei voi olla riippuvainen yhdestä.",
"A suggestion must never become a business record until a person accepts it.": "Ehdotuksesta ei saa tulla liiketoimintatietoa ennen kuin ihminen hyväksyy sen.",
"Quality has to be measured before a change reaches users.": "Laatu pitää mitata ennen kuin muutos päätyy käyttäjille.",
"Records stay authoritative": "Viralliset tiedot pysyvät virallisina", "AI writes suggestions. Only a person can apply one to a record.": "Tekoäly kirjoittaa ehdotuksia. Vain ihminen voi viedä ehdotuksen tietoihin.",
"Permissions are server-side": "Oikeudet ratkaistaan palvelimella", "The platform decides what a user may see before any context is built. The model never does.": "Alusta päättää, mitä käyttäjä saa nähdä, ennen kuin kontekstia rakennetaan. Malli ei koskaan päätä sitä.",
"Minimum necessary context": "Vain tarpeellinen konteksti", "Each task gets only the fields it needs, with personal data reduced first.": "Jokainen tehtävä saa vain tarvitsemansa kentät, ja henkilötietoja vähennetään ensin.",
"Everything versioned": "Kaikki versioitu", "Expert instructions, knowledge sources and evaluations have versions, like code.": "Asiantuntijoiden ohjeilla, tietolähteillä ja arvioinneilla on versiot, kuten koodilla.",
"One platform": "Yksi alusta", "Components are modules inside the existing platform, sharing its auth, tenancy and audit.": "Komponentit ovat moduuleja olemassa olevan alustan sisällä ja jakavat sen tunnistautumisen, vuokralaismallin ja audit-lokin.",
"User interfaces": "Käyttöliittymät", "AI application layer": "Tekoälysovelluskerros", "interactions, workflow orchestration": "vuorovaikutus, työnkulkujen ohjaus",
"AI governance and execution layer": "Tekoälyn hallinta- ja suorituskerros", "Policy resolver": "Käytäntöjen ratkaisija", "Expert registry": "Asiantuntijarekisteri",
"Context builder": "Kontekstin rakentaja", "Model gateway": "Mallien yhdyskäytävä", "Suggestion ledger": "Ehdotusrekisteri", "Evaluation framework": "Arviointikehys",
"Shared platform infrastructure": "Alustan yhteinen infrastruktuuri", "Authoritative business records": "Viralliset liiketoimintatiedot", "Cross-cutting controls": "Läpileikkaavat kontrollit",
"Authentication and authorisation": "Tunnistautuminen ja valtuutus", "Tenant isolation": "Vuokralaisten eristys", "Privacy and data protection": "Tietosuoja",
"Human oversight": "Ihmisen valvonta", "Audit and retention": "Audit-loki ja säilytys",
"Architecture concept. The governance layer is a set of modules inside the platform rather than separate services. A suggestion reaches the records only after a person accepts it, and then still goes through the normal validation, permission and concurrency checks.":
 "Arkkitehtuurikonsepti. Hallintakerros on joukko moduuleja alustan sisällä eikä erillisiä palveluja. Ehdotus päätyy tietoihin vasta, kun ihminen hyväksyy sen, ja silloinkin se käy läpi tavalliset validointi-, oikeus- ja samanaikaisuustarkistukset.",
"decides which AI operations are allowed": "päättää, mitkä tekoälytoiminnot ovat sallittuja",
"Resolves user, role, tenant and feature policy into an allow-list of operations before anything else runs, so a disallowed request never reaches context building or a model.":
 "Muuntaa käyttäjän, roolin, vuokralaisen ja ominaisuuksien käytännöt sallittujen toimintojen listaksi ennen kuin mitään muuta ajetaan, joten kielletty pyyntö ei koskaan päädy kontekstin rakentamiseen tai mallille.",
"specialised experts, versioned": "erikoistuneet asiantuntijat, versioituina",
"Each expert has instructions, allowed tools, knowledge sources and an evaluation suite, published as an immutable version. Rolling back is choosing the previous version.":
 "Jokaisella asiantuntijalla on ohjeet, sallitut työkalut, tietolähteet ja arviointisarja, jotka julkaistaan muuttumattomana versiona. Paluu taaksepäin tarkoittaa edellisen version valitsemista.",
"the right data, and no more": "oikea data, eikä enempää",
"Fetches only records the user may already see, minimises fields per task, and marks retrieved content as data rather than instructions to limit prompt injection.":
 "Hakee vain tietoja, jotka käyttäjä saa jo nähdä, karsii kentät tehtäväkohtaisesti ja merkitsee haetun sisällön dataksi eikä ohjeiksi, mikä rajoittaa kehoteinjektioita.",
"one controlled door to providers": "yksi hallittu reitti mallien tarjoajille",
"Routing, timeouts, retries, budgets and fallbacks in one place, so a provider outage or a price change means a configuration change and leaves business code alone.":
 "Reititys, aikakatkaisut, uusintayritykset, budjetit ja varareitit ovat yhdessä paikassa, joten tarjoajan katko tai hinnanmuutos tarkoittaa asetusmuutosta eikä koske liiketoimintakoodiin.",
"every suggestion and what happened to it": "jokainen ehdotus ja mitä sille tapahtui",
"Stores each suggestion with its expert version, inputs reference, status and reviewer decision. Idempotency keys and optimistic locking stop a suggestion being applied twice or over newer data.":
 "Tallentaa jokaisen ehdotuksen asiantuntijaversioineen, syöteviitteineen, tiloineen ja katselmoijan päätöksineen. Idempotenssiavaimet ja optimistinen lukitus estävät ehdotuksen viemisen kahdesti tai uudemman tiedon päälle.",
"quality gates before release": "laatuportit ennen julkaisua",
"Checks accuracy, safety, privacy and regressions against fixed test sets before an expert version is published.": "Tarkistaa tarkkuuden, turvallisuuden, tietosuojan ja regressiot kiinteitä testijoukkoja vasten ennen kuin asiantuntijaversio julkaistaan.",
"Security, privacy and governance": "Tietoturva, tietosuoja ja hallinta",
"Tenant scope is resolved on the server and applied to retrieval, storage and logs alike.": "Vuokralaisrajaus ratkaistaan palvelimella, ja sitä sovelletaan yhtä lailla hakuun, tallennukseen ja lokeihin.",
"Suggestions and prompts follow the platform’s retention rules. Erasure and legal holds apply to them like any other personal data.": "Ehdotukset ja kehotteet noudattavat alustan säilytyssääntöjä. Poistot ja oikeudelliset säilytysvelvoitteet koskevat niitä kuten muitakin henkilötietoja.",
"External tools are reached through MCP-style interfaces with per-tool permissions, never with a user’s full credentials.": "Ulkoisiin työkaluihin päästään MCP-tyyppisten rajapintojen kautta työkalukohtaisin oikeuksin, ei koskaan käyttäjän täysillä tunnuksilla.",
"Provider calls send minimised context only, and provider choice is a governed configuration.": "Kutsut mallien tarjoajille sisältävät vain karsittua kontekstia, ja tarjoajan valinta on hallittu asetus.",
"Suggestion generated": "Ehdotus luodaan", "Shown with its sources": "Näytetään lähteineen", "Person accepts, edits or rejects": "Ihminen hyväksyy, muokkaa tai hylkää",
"Record updated, decision audited": "Tieto päivitetään, päätös kirjataan",
"Designed capability. Rejections and edits feed back into evaluation sets.": "Suunniteltu ominaisuus. Hylkäykset ja muokkaukset palautuvat arviointijoukkoihin.",
"The gateway isolates provider failures, so a slow model degrades one feature instead of the platform. New expert versions must pass their evaluation suite before release, and reviewer decisions in the ledger show where quality drifts.":
 "Yhdyskäytävä eristää tarjoajien viat, joten hidas malli heikentää yhtä ominaisuutta eikä koko alustaa. Uusien asiantuntijaversioiden pitää läpäistä arviointisarjansa ennen julkaisua, ja rekisteriin kirjatut katselmoijien päätökset näyttävät, missä laatu heikkenee.",
"Suggestions live apart from records": "Ehdotukset erillään virallisista tiedoista",
"A separate ledger makes AI output reviewable, reversible and auditable without touching record schemas.": "Erillinen rekisteri tekee tekoälyn tuotoksista katselmoitavia, peruttavia ja auditoitavia koskematta tietojen rakenteisiin.",
"Modules inside the platform": "Moduulit alustan sisällä", "Reusing the platform’s tenancy, auth and audit avoids re-implementing the hardest controls.": "Kun alustan vuokralaismalli, tunnistautuminen ja audit-loki käytetään uudelleen, vaikeimpia kontrolleja ei tarvitse toteuttaa uudestaan.",
"Experts as versioned configuration": "Asiantuntijat versioituna asetuksena", "Instructions change often. Treating them like releases means every change can be tested and rolled back.": "Ohjeet muuttuvat usein. Kun niitä käsitellään julkaisuina, jokaisen muutoksen voi testata ja perua.",
"Phase 1, proposed": "Vaihe 1, ehdotettu", "Foundations": "Perusta", "Policy resolver, context builder, model gateway and suggestion ledger": "Käytäntöjen ratkaisija, kontekstin rakentaja, mallien yhdyskäytävä ja ehdotusrekisteri",
"Phase 2, proposed": "Vaihe 2, ehdotettu", "Experts and evaluation": "Asiantuntijat ja arviointi", "Versioned expert registry with evaluation gates": "Versioitu asiantuntijarekisteri arviointiportein",
"Phase 3, future development": "Vaihe 3, tuleva kehitys", "Tools and integrations": "Työkalut ja integraatiot", "Governed external tools through MCP-style interfaces": "Hallitut ulkoiset työkalut MCP-tyyppisten rajapintojen kautta",
"Human review adds a step for users, so it is only required for outputs that have consequences.": "Ihmisen katselmointi lisää käyttäjälle vaiheen, joten sitä vaaditaan vain tuotoksille, joilla on seurauksia.",
"Giving the model less context can make answers worse. Evaluation shows where a little more context is worth the privacy cost.": "Kun mallille annetaan vähemmän kontekstia, vastaukset voivat heiketä. Arviointi näyttää, missä hieman laajempi konteksti on tietosuojan hinnan arvoinen.",
"Staying inside one platform limits independent scaling, in exchange for one source of truth for security.": "Yhdessä alustassa pysyminen rajoittaa itsenäistä skaalautumista, mutta vastineeksi tietoturvalla on yksi totuuden lähde.",
"Discuss an AI architecture review": "Keskustellaan tekoälyarkkitehtuurin arvioinnista",
"A worked example": "Esimerkki käytännössä",
"Here is how the design handles one request, from upload to decision.": "Näin suunnitelma käsittelee yhden pyynnön latauksesta päätökseen.",
"A customer uploads a contract to the platform.": "Asiakas lataa sopimuksen alustalle.",
"A contract specialist extracts the clauses that matter, using only data that customer may see.": "Sopimusasiantuntija poimii olennaiset ehdot käyttäen vain dataa, jonka kyseinen asiakas saa nähdä.",
"A second specialist checks the extracted information against the original document.": "Toinen asiantuntija tarkistaa poimitut tiedot alkuperäistä asiakirjaa vasten.",
"The suggestions appear next to the contract, each with its source.": "Ehdotukset näkyvät sopimuksen vieressä, jokainen lähteineen.",
"A person accepts, edits or rejects each suggestion.": "Ihminen hyväksyy, muokkaa tai hylkää jokaisen ehdotuksen.",
"The platform updates the record and logs the decision in the suggestion ledger and the audit trail.": "Alusta päivittää tiedon ja kirjaa päätöksen ehdotusrekisteriin ja audit-lokiin.",
"Illustrative scenario for the architecture design. It is not a description of a workflow running in production.": "Havainnollistava esimerkki arkkitehtuurisuunnitelmasta. Se ei kuvaa tuotannossa toimivaa työnkulkua.",
}

AIP.update({
"What it means for the business": "Mitä se tarkoittaa liiketoiminnalle",
"A B2B platform wanted AI help in everyday work without weakening tenant isolation, privacy or human accountability.":
 "B2B-alusta halusi tekoälyn avuksi arjen työhön heikentämättä vuokralaisten eristystä, yksityisyyttä tai ihmisen vastuuta.",
"I designed the architecture and the engineering approach.": "Suunnittelin arkkitehtuurin ja teknisen lähestymistavan.",
"A model gateway, tenant-safe context, a separate suggestion ledger, evaluation gates and human approval before any record changes.":
 "Mallien yhdyskäytävä, vuokralaiskohtaisesti turvallinen konteksti, erillinen ehdotusrekisteri, arviointiportit ja ihmisen hyväksyntä ennen kuin mikään tietue muuttuu.",
"Faster drafting and checking for users, while the platform stays the system of record. This is a design, so no production results are claimed.":
 "Nopeampaa luonnostelua ja tarkistamista käyttäjille, ja alusta pysyy tietojen ensisijaisena lähteenä. Kyseessä on suunnitelma, joten tuotantotuloksia ei väitetä.",
"The architecture is designed so that the business gets the benefits of AI without taking on new risk:":
 "Arkkitehtuuri on suunniteltu niin, että liiketoiminta saa tekoälyn hyödyt ottamatta uusia riskejä:",
"People spend less time drafting documents and checking submissions.": "Asiakirjojen luonnosteluun ja hakemusten tarkistamiseen kuluu vähemmän aikaa.",
"AI never changes a contract, invoice or other record on its own, so a wrong suggestion costs a rejected draft, not a wrong record.":
 "Tekoäly ei koskaan muuta sopimusta, laskua tai muuta tietuetta omin päin, joten väärä ehdotus maksaa hylätyn luonnoksen, ei väärää tietuetta.",
"Model providers can be switched or combined through configuration, so an outage or a price change does not mean rebuilding features.":
 "Mallitoimittajia voi vaihtaa tai yhdistellä asetuksilla, joten katkos tai hinnanmuutos ei tarkoita ominaisuuksien uudelleenrakentamista.",
"Every suggestion and every human decision is recorded, which helps when customers or auditors ask how AI is used.":
 "Jokainen ehdotus ja jokainen ihmisen päätös tallennetaan, mikä auttaa, kun asiakkaat tai auditoijat kysyvät, miten tekoälyä käytetään.",
"Each tenant’s data stays invisible to every other tenant, including inside prompts.":
 "Jokaisen vuokralaisen data pysyy näkymättömänä kaikille muille vuokralaisille myös kehotteiden sisällä.",
"These are design goals, not measured results.": "Nämä ovat suunnittelun tavoitteita, eivät mitattuja tuloksia.",
})

AIP.update({
"A multi-tenant B2B SaaS platform that wanted AI help in everyday work: drafting documents, checking submissions and explaining complex records.":
 "Monivuokralainen B2B SaaS -alusta, joka halusi tekoälyn avuksi arjen työhön: asiakirjojen luonnosteluun, hakemusten tarkistamiseen ja monimutkaisten tietojen selittämiseen.",
"Adding AI without weakening tenant isolation, privacy or human accountability, and without depending on a single model provider.":
 "Tekoälyn lisääminen heikentämättä vuokralaisten eristystä, yksityisyyttä tai ihmisen vastuuta ja olematta riippuvainen yhdestä mallitoimittajasta.",
"The platform stays the system of record, AI suggestions live in a separate ledger, every model call goes through one gateway, and a person approves before any record changes.":
 "Alusta pysyy tietojen ensisijaisena lähteenä, tekoälyn ehdotukset ovat erillisessä rekisterissä, jokainen mallikutsu kulkee yhden yhdyskäytävän kautta ja ihminen hyväksyy ennen kuin mikään tietue muuttuu.",
"Designed as modules inside the existing platform, sharing its authentication, tenancy and audit trail, with evaluation gates before anything is released.":
 "Suunniteltu moduuleiksi olemassa olevan alustan sisään, jakaen sen tunnistautumisen, vuokralaisrajauksen ja kirjausketjun, ja arviointiportit ennen kuin mitään julkaistaan.",
})
