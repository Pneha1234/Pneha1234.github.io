// Renders the Open Graph share images (1200x630) for English and Finnish.
const {chromium}=require('playwright');const path=require('path');
const root=path.resolve(__dirname,'..','..');
const T={en:{kick:'Independent software engineering and AI consultant',h:'Engineering complex systems. Delivering practical outcomes.',tags:'Python · Django · SaaS architecture · AI engineering · Fractional CTO',loc:'Vantaa and Helsinki, Finland · remote across Europe',out:'og-image.png'},
         fi:{kick:'Itsenäinen ohjelmistokehityksen ja tekoälyn konsultti',h:'Vaativia järjestelmiä. Käytännön tuloksia.',tags:'Python · Django · SaaS-arkkitehtuuri · Tekoälykehitys · Osa-aikainen CTO',loc:'Vantaa ja Helsinki · etänä koko Euroopassa',out:'og-image-fi.png'}};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const k of Object.keys(T)){const t=T[k];
const html=`<html><head><style>
@font-face{font-family:Manrope;src:url(file://${root}/assets/fonts/manrope-latin-wght-normal.woff2);font-weight:200 800}
@font-face{font-family:Inter;src:url(file://${root}/assets/fonts/inter-latin-wght-normal.woff2);font-weight:100 900}
@font-face{font-family:Inter;src:url(file://${root}/assets/fonts/inter-latin-ext-wght-normal.woff2);font-weight:100 900;unicode-range:U+0100-024F}
body{margin:0;width:1200px;height:630px;background:#F5F3EE;font-family:Inter;color:#202A31;display:flex;overflow:hidden}
.l{flex:1;padding:64px 56px 56px 72px;display:flex;flex-direction:column}
.wm{font-family:Manrope;font-weight:800;letter-spacing:.08em;font-size:26px}
.k{margin-top:44px;font-size:22px;color:#4E5A61}
h1{font-family:Manrope;font-weight:700;font-size:58px;line-height:1.06;letter-spacing:-.02em;margin:16px 0 0}
.t{margin-top:auto;font-size:19px;color:#244B40;font-weight:600}.loc{margin-top:8px;font-size:18px;color:#4E5A61}
.bar{height:6px;background:#244B40;width:72px;margin-top:22px}
.r{width:360px;background:#202A31;position:relative}.r img{width:100%;height:100%;object-fit:cover;object-position:center 20%}
</style></head><body><div class="l"><div class="wm">NEHA PANDEY</div><div class="k">${t.kick}</div><h1>${t.h}</h1><div class="bar"></div><div class="t">${t.tags}</div><div class="loc">${t.loc}</div></div>
<div class="r"><img src="file://${root}/assets/img/neha-pandey.jpg" alt=""></div></body></html>`;
const f=path.join(root,'tools','og','_og.html');require('fs').writeFileSync(f,html);await p.goto('file://'+f,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(root,'assets/img',t.out)});console.log('wrote',t.out);require('fs').unlinkSync(f);}
await b.close();})();
