import os,json,html,shutil
exec(open("tools_img.py").read());exec(open("tools_office.py").read());exec(open("tools_scan.py").read());exec(open("tools_pdf2.py").read());exec(open("tools_new.py").read())
TOOLS={**T,**O}
# C4: rewritten English guide (with its own FAQ section) per tool, content/c4_en/<slug>.json. Only the EN pages change;
# localized pages keep their pre-C4 body from legacy_en/ (see i18n.py) until the new text is translated.
import json as _c4j,glob as _c4g
for _f in sorted(_c4g.glob("content/c4_en/*.json")):
    _s=os.path.basename(_f)[:-5];_c=_c4j.load(open(_f,encoding="utf-8"))
    assert _s in TOOLS and _c["g"].strip() and _c["faq"],_s
    for _k in ("g","t"):
        if _k in _c:TOOLS[_s][_k]=_c[_k]
    # "d" is also the card text on every other page, and localized pages cannot get a new translation without credits,
    # so the rewritten description is used only for the tool's own meta description, subtitle and JSON-LD ("d_page").
    if "d" in _c:TOOLS[_s]["d_page"]=_c["d"]
exec(open("config.py").read())
SITE=os.environ.get("BASE_URL",BASE_URL).rstrip("/")
KEY=open(".indexnow_key").read().strip()
GSC='<meta name="google-site-verification" content="tUSgNieMfnEGtYO6ftaOrCspkGS1s--0r4vVz2ilGL8" /><meta name="google-site-verification" content="F9hfBJhEt1anaSEgH8R34bYWu4ST6Jw_kzXOBEz-K8Q" />'
CATS={}
for k,v in TOOLS.items():CATS.setdefault(v['cat'],[]).append(k)
# Popularity rank: estimated global monthly searches (Ahrefs/Semrush public data on ilovepdf/smallpdf/11zon top keywords, Oct 2026)
RANK=["jpg-to-pdf","pdf-to-jpg","merge-pdf","compress-pdf","pdf-to-word","pdf-to-excel","password-generator","qr-code-generator","percentage-calculator","image-to-text","image-compressor","word-counter","image-resizer","png-to-jpg","heic-to-jpg","jpg-to-png","split-pdf","rotate-pdf","delete-pdf-pages","unlock-pdf","add-page-numbers-to-pdf","watermark-pdf","webp-to-jpg","document-scanner","hourly-to-salary-calculator","time-card-calculator","case-converter","text-compare","webp-to-png","business-days-calculator","csv-to-excel","merge-csv","remove-duplicate-rows","time-zone-meeting-planner","email-signature-generator","csv-to-json","meeting-cost-calculator"]
assert sorted(RANK)==sorted(TOOLS)
ORDER=["PDF tools","File converters","Pay & money","Text tools","Productivity","Date & time","Spreadsheet tools"]
CATS={c:sorted(CATS[c],key=RANK.index) for c in ORDER}
COL={"PDF tools":("#dc2626","#fee2e2"),"File converters":("#7c3aed","#ede9fe"),"Spreadsheet tools":("#15803d","#dcfce7"),"Text tools":("#0369a1","#e0f2fe"),"Date & time":("#c2410c","#ffedd5"),"Pay & money":("#a16207","#fef9c3"),"Productivity":("#4338ca","#e0e7ff")}
ICON={"PDF tools":'<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 14h8M8 18h5"/>',"File converters":'<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="M21 15l-5-5L5 21"/>',"Spreadsheet tools":'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18"/>',"Text tools":'<path d="M4 7V4h16v3M9 20h6M12 4v16"/>',"Date & time":'<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',"Pay & money":'<path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',"Productivity":'<path d="M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h3v3h-3zM18 18h3v3h-3z"/>'}
def svg(c,s=24):return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[c]}</svg>'
POP=RANK[:10]
LOGO='<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="fmg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22c55e"/><stop offset="1" stop-color="#166534"/></linearGradient></defs><rect width="32" height="32" rx="9" fill="url(#fmg)"/><path d="M10 7h8.5L23 11.5V25H10z" fill="#fff"/><path d="M18.5 7v4.5H23" fill="#bbf7d0"/><path d="M13 22c0-4 2.5-6.5 6.5-7-0.3 4-2.8 6.6-6.5 7z" fill="#16a34a"/><path d="M13 22c1-2 2.5-3.5 4.5-4.6" stroke="#fff" stroke-width="1" fill="none" stroke-linecap="round"/><circle cx="14" cy="13" r="1.3" fill="#86efac"/><circle cx="17" cy="11.6" r="0.9" fill="#86efac"/></svg>'
_st=open("style.css").read().split("\n");_st=[l for j,l in enumerate(_st) if j>=8];_st="\n".join(_st);import re as _re;_st=_re.sub(r"footer\{[^}]*\}|footer \.w\{[^}]*\}|footer a\{[^}]*\}|footer h4\{[^}]*\}|\.page\{max-width:780px\}|nav a\.hide\{display:none\}|\.hero\{padding:36px 0 42px\}|body\{font-size:16px\}","",_st)
css=":root{--logoB:#15803d;--p:#15803d;--p2:#4ade80;--a:#16a34a;--aInk:#15803d;--tick:#16a34a;--ink:#0f172a;--muted:#475569;--line:#e5e7eb;--soft:#f0fdf4;--bg:#f8faf8;--dark:#052e16;--hero:linear-gradient(180deg,#ecfdf5,#f8faf8);--heroInk:#0f172a;--heroMuted:#475569;--resMuted:#bbf7d0}"+_st+open("ds.css").read()+""".hero{border-bottom:1px solid var(--line)}.card p{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.toolbox{background:#fff;border:1px solid var(--line);border-radius:22px;padding:28px;box-shadow:0 4px 16px rgba(15,23,42,.05)}@media(max-width:640px){.toolbox{padding:16px;border-radius:18px}}
.drop{border:2px dashed var(--p2);background:var(--soft);border-radius:18px;padding:36px 18px}.drop b{border-radius:12px;font-weight:600}.btn{border-radius:12px;font-weight:600}
.res{background:linear-gradient(135deg,var(--p),var(--dark));border-radius:18px;padding:22px}.res h2{color:var(--a);color:#86efac;font-size:12px;letter-spacing:.08em;text-transform:uppercase}.res td:last-child{color:#fff}.res td{border-bottom-color:rgba(255,255,255,.12)}
.mob-ad{display:none}@media(max-width:1000px){.mob-ad{display:block}}.guide{max-width:none;margin:0}.guide h2:first-child{margin-top:0}.slot:empty{display:none}"""
nav=f"<header class='top'><div class='w'><a class='logo' href='/'>{LOGO}<span>File<b>Moss</b></span></a><nav class='nav' aria-label='Main'><a href='/jpg-to-pdf/'>JPG to PDF</a><a href='/pdf-to-jpg/'>PDF to JPG</a><a href='/merge-pdf/'>Merge PDF</a><a href='/compress-pdf/'>Compress PDF</a><a href='/pdf-to-word/'>PDF to Word</a><a href='/image-compressor/'>Compress image</a><a href='/how-we-test/'>How we test</a><a class='cta' href='/#tools'>All tools</a></nav></div></header>"
_fc=[("PDF",CATS["PDF tools"]),("CONVERT",CATS["File converters"]),("OFFICE",[k for k in RANK if TOOLS[k]["cat"] not in ("PDF tools","File converters")])]
foot="<footer class='ft'><div class='w'><div class='cols'><div class='brand'><a class='logo' href='/'>"+LOGO+"<span>File<b>Moss</b></span></a><p>Free, private file and office tools that run in your browser. Your files never leave your device.</p></div>"+"".join(f"<div><p class='fh'>{h}</p>"+"".join(f"<a href='/{k}/'>{TOOLS[k]['h']}</a>" for k in ks)+"</div>" for h,ks in _fc)+"<div><p class='fh'>FILEMOSS</p><a href='/about/'>About</a><a href='/how-we-test/'>How we test</a><a href='/privacy/'>Privacy Policy</a><a href='/contact/'>Contact</a></div></div><div class='bot'><span>© 2026 FileMoss · Free tools, no sign-up</span><span>Files are processed locally — 0 bytes uploaded.</span></div></div></footer>"
foot+="<script>(function(){if(!/[?&]evtest=1(&|$)/.test(location.search))return;document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.hasAttribute('download')||!/^https?:$/.test(a.protocol)||a.origin!==location.origin||/[?&]evtest=1/.test(a.search))return;a.search+=(a.search?'&':'?')+'evtest=1'},true)})()</script>"
def page(path,title,desc,body,schema,scripts=""):
    os.makedirs("dist/"+path,exist_ok=True)
    open(("dist/"+path+"/index.html").replace("//","/"),"w").write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{GSC}<meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{SITE}/{path}{'/' if path else ''}"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website"><meta property="og:site_name" content="FileMoss"><meta property="og:url" content="{SITE}/{path}{'/' if path else ''}"><meta property="og:image" content="{SITE}/og.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#15803d"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><style>{css}</style><script type="application/ld+json">{json.dumps(schema)}</script></head><body>{nav}{body}{foot}{scripts}</body></html>""")
def card(k):
    v=TOOLS[k];c=v['cat'];fg,bg=COL[c]
    return f"<a class='card' href='/{k}/' data-c='{c}' data-s='{html.escape((v['h']+' '+v['d']+' '+c).lower())}'><span class='ic' style='background:{bg};color:{fg}'>{svg(c)}</span><span><h3>{v['h']}</h3><p>{v['d']}</p></span></a>"
shutil.rmtree("dist",ignore_errors=True);os.makedirs("dist/assets/tess/lang")
for src,dst in [("node_modules/pdf-lib/dist/pdf-lib.min.js","pdf-lib.min.js"),("node_modules/qrcode-generator/dist/qrcode.js","qrcode.js"),("node_modules/xlsx/dist/xlsx.full.min.js","xlsx.full.min.js"),("node_modules/pdfjs-dist/legacy/build/pdf.min.mjs","pdf.min.mjs"),("node_modules/pdfjs-dist/legacy/build/pdf.worker.min.mjs","pdf.worker.min.mjs"),("node_modules/heic2any/dist/heic2any.min.js","heic2any.min.js"),("node_modules/jszip/dist/jszip.min.js","jszip.min.js"),("node_modules/@pdf-lib/fontkit/dist/fontkit.umd.min.js","fontkit.umd.min.js"),("node_modules/@neslinesli93/qpdf-wasm/dist/qpdf.js","qpdf.js"),("node_modules/@neslinesli93/qpdf-wasm/dist/qpdf.wasm","qpdf.wasm"),("fonts/NotoSans-sub.ttf","NotoSans-sub.ttf"),("fonts/NotoSansJP-sub.ttf","NotoSansJP-sub.ttf"),("src/stamp.js","stamp.js"),("src/watermark.js","watermark.js"),("src/csvkit.js","csvkit.js"),("src/unlock.js","unlock.js"),("src/pdfxl.js","pdfxl.js"),("src/core.js","core.js"),("src/ui.js","ui.js"),("src/scan.js","scan.js"),("src/cmykjpeg.js","cmykjpeg.js"),("src/pdf2docx.js","pdf2docx.js"),("node_modules/tesseract.js/dist/tesseract.min.js","tess/tesseract.min.js"),("node_modules/tesseract.js/dist/worker.min.js","tess/worker.min.js")]+[(f"node_modules/tesseract.js-core/{f}",f"tess/{f}") for f in ["tesseract-core-lstm.wasm.js","tesseract-core-simd-lstm.wasm.js","tesseract-core.wasm.js","tesseract-core-simd.wasm.js"]]+[(f"node_modules/@tesseract.js-data/{l}/4.0.0_best_int/{l}.traineddata.gz",f"tess/lang/{l}.traineddata.gz") for l in ["eng","vie","spa","por","fra","deu","ita","ind","jpn"]]:
    shutil.copy(src,"dist/assets/"+dst)
open("dist/favicon.svg","w").write(LOGO.replace('width="32" height="32" ','xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"',''))
shutil.copyfile("favicon.ico","dist/favicon.ico")
open("dist/_redirects","w").write("/en    /    301\n/en/   /    301\n/en/*  /:splat  301\n")
import subprocess;subprocess.run(["python3","make_og.py",SITE],check=True)
open("dist/_headers","w").write("/*\n  Strict-Transport-Security: max-age=31536000\n/assets/*\n  Cache-Control: public, max-age=604800\n/*.mjs\n  Content-Type: text/javascript\n")
for k,v in TOOLS.items():
    _dp=v.get('d_page',v['d']);c=v['cat'];rel_keys=[x for x in CATS[c] if x!=k][:4];rel="".join(card(x) for x in rel_keys)
    libs="".join(f"<script src='/assets/{l}'></script>" for l in v['libs'])
    faqs=list(v['faq']) if 'faq' in v else []
    fq="".join(f"<details{' open' if j==0 else ''}><summary>{q}</summary><p>{a}</p></details>" for j,(q,a) in enumerate(faqs))
    # S4: guide already has its own FAQ heading (always its last H2) -> no second "FAQ" H2; the shared FAQ items follow the guide
    # directly (before Related tools) and the section is labelled by the guide heading (no new strings)
    _dup="<h2>FAQ</h2>" in v['g']
    _g=v['g'].replace("<h2>FAQ</h2>","<h2 id='faq'>FAQ</h2>",1) if _dup else v['g']
    if faqs:
        _fs=(f"<section class='faq' style='max-width:none' aria-labelledby='faq'>{fq}</section>" if _dup else f"<section class='faq' style='max-width:none'><h2 class='h' style='margin-bottom:12px'>FAQ</h2>{fq}</section>")
    else:
        _fs=""
    rel_sec=(f"<aside class='related' aria-label='Related tools'><h2 class='h' style='margin-bottom:12px'>Related tools</h2><div class='rel'>{rel}</div></aside>" if rel_keys else "")
    side="<aside class='side' aria-label='Sidebar'><div class='ad ad-mr' aria-hidden='true'></div><nav class='pop' aria-label='Popular tools'><h2>Popular tools</h2>"+"".join(f"<a href='/{x}/'>{TOOLS[x]['h']}</a>" for x in [y for y in POP if y!=k][:7])+"</nav><div class='sticky'><div class='ad ad-sky' aria-hidden='true'></div></div></aside>"
    body=f"<div class='w tp'><div class='toolcol'><main class='main'><nav class='crumb' aria-label='Breadcrumb'><a href='/'>Home</a>  /  <a href='/#tools'>{c}</a>  /  {v['h']}</nav><div class='th'><h1>{v['h']}</h1><p>{_dp}</p></div><section class='toolbox'>{v['ui']}</section><p class='priv'><a href='/how-we-test/'>How we test these tools</a></p><div class='ad ad-mr mob-ad' aria-hidden='true'></div><article class='guide panel'>{_g}</article>{_fs if _dup else ''}<div class='slot'><!-- AD_SLOT --></div>{'' if _dup else _fs}</main>{rel_sec}</div>{side}</div>"
    page(k,v['t'],_dp,body,{"@context":"https://schema.org","@type":"WebApplication","name":v['h'],"url":f"{SITE}/{k}/","applicationCategory":"BusinessApplication","operatingSystem":"Any (web browser)","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"description":_dp},
         f"<script src='/assets/core.js'></script><script src='/assets/ui.js'></script>{libs}<script>{v['js']}</script>")
srch='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/></svg>'
n=len(TOOLS)
home=f"<section class='hero'><div class='w'><h1>Free file tools that never upload your files.</h1><p>Merge, convert, compress and scan — right in your browser. No account, no watermark.</p><form class='search' role='search' onsubmit='return false'>{srch}<label class='sr' for='q'>Search tools</label><input id='q' type='search' placeholder='Search {n} tools — “merge pdf”, “heic to jpg”…'><button type='submit'>Search</button></form><ul class='trust'><li><span class='td'>Files stay on your device</span><span class='tm'>No upload</span></li><li>No watermark</li><li><span class='td'>Works offline</span><span class='tm'>Free</span></li></ul></div></section><section class='sec alt' id='tools'><div class='w'><div class='shead'><h2>All tools</h2><div class='chips' role='group' aria-label='Filter by category'><button class='chip' aria-pressed='true' data-f=''>All</button>"+"".join(f"<button class='chip' aria-pressed='false' data-f='{c}'>{c}</button>" for c in list(CATS)[:4])+"</div></div><div class='grid' id='all'>"+"".join(card(k) for k in POP+[k for k in TOOLS if k not in POP])+"</div><p id='none' hidden>No tool for this yet. Try another word or browse all tools below.</p></div></section><section class='sec'><div class='w'><p class='eyebrow'>Browse by category</p><div class='shead'><h2>What do you need to do?</h2></div><div class='cats'>"+"".join(f"<a class='cat' href='#tools' data-f='{c}'><span class='ic' style='background:{COL[c][1]};color:{COL[c][0]}'>{svg(c)}</span><h3>{c}</h3><span class='n'>{len(ks)} tools →</span></a>" for c,ks in CATS.items())+"</div></div></section><div class='adrow'><div class='w'><div class='ad ad-lb' aria-hidden='true'></div></div></div><section class='sec'><div class='w'><p class='eyebrow'>Trust</p><div class='shead'><h2>Private by design, not by promise</h2></div><div class='why'><div><b class='i'>🔒</b><h3>Nothing is uploaded</h3><p>Your files are processed by your own browser with open-source libraries (pdf-lib, pdf.js, SheetJS). We never see or store them.</p></div><div><b class='i'>⚡</b><h3>Fast on any device</h3><p>No upload queue and no server wait — results appear in seconds, even on phones.</p></div><div><b class='i'>✓</b><h3>Tested on real files</h3><p>Automated tests on real PDFs, photos and spreadsheets run before every update.</p></div></div><div class='kpis'><div><b>{n}</b><span>free tools</span></div><div><b>0</b><span>files uploaded</span></div><div><b>0</b><span>sign-ups needed</span></div></div></div></section><section class='sec alt'><div class='w faq'><p class='eyebrow'>FAQ</p><h2 class='h' style='margin-bottom:16px'>Questions, answered</h2><details open><summary>Are my files uploaded anywhere?</summary><p>No. Every tool runs inside your browser, so files never leave your device. You can even disconnect from the internet after the page loads.</p></details><details><summary>Is FileMoss free?</summary><p>Yes, all tools are free with no daily limits and no watermark.</p></details><details><summary>Does it work on my phone?</summary><p>Yes. The tools and the document scanner are built for iPhone and Android browsers.</p></details></div></section><script>function nm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/[đĐ]/g,'d').toLowerCase()}function ed1(a,b){if(a===b)return true;var la=a.length,lb=b.length,i=0;if(Math.abs(la-lb)>1)return false;while(i<la&&i<lb&&a[i]===b[i])i++;if(la===lb)return a.slice(i+1)===b.slice(i+1)||(a[i]===b[i+1]&&a[i+1]===b[i]&&a.slice(i+2)===b.slice(i+2));return la>lb?a.slice(i+1)===b.slice(i):a.slice(i)===b.slice(i+1)}function tk(s){return nm(s).split(/[^a-z0-9]+/).filter(Boolean)}function st(w){if(w.length>=5&&/(x|ch|sh|ss)es$/.test(w))return w.slice(0,-2);if(w.length>=4&&/[^s]s$/.test(w))return w.slice(0,-1);return w}var SW={to:1,and:1,sang:1,the:1,of:1,for:1,va:1,cho:1,an:1},GW={calculator:1,converter:1,cong:1,cu:1,tinh:1,chuyen:1};function lv(w,ts,pf,fz,gw){var b=0;ts.forEach(function(x){var v=x===w?3:(pf&&x.indexOf(w)===0&&!(gw&&GW[x]))?2:(fz&&w.length>=5&&x[0]===w[0]&&(ed1(w,x)||(x.length>w.length&&ed1(w,x.slice(0,w.length)))))?1:0;if(v>b)b=v});return b}function sc(c,ws){if(!c._t){c._t=tk(c.querySelector('h3').textContent+' '+(c.dataset.x||'')).map(st);c._v=tk(c.dataset.v||'').map(st);c._d=tk((c.dataset.s||'')+' '+c.textContent+' '+(c.dataset.k||''))}var s=0,fz=0;for(var i=0;i<ws.length;i++){var w=ws[i],v;if(w.length<3){v=(lv(w,c._t,1,0,1)||lv(w,c._v,1,0))?6:0}else{var t=lv(w,c._t,1,1),k=lv(w,c._v,1,1),d=(c._d.indexOf(w)>=0||c._d.indexOf(ws.r[i])>=0)?3:0;v=Math.max([0,1,5,7][t],[0,1,4,6][k],d)}if(!v)return [0,0];if(v<2)fz=1;s+=v}return [s,fz]}function srch(cs,q,f){var raw=nm(q).trim(),rw=tk(q),ws=rw.map(st),ex=0,r=[];ws.r=rw;var ns=[],nr=[];ws.forEach(function(w,i){if(!SW[w]){ns.push(w);nr.push(rw[i])}});if(ns.length&&ns.length<ws.length){ws=ns;ws.r=nr}var all1=!raw||(ws.length===1&&ws[0].length===1&&raw.length===1);cs.forEach(function(c,i){if(c._i===undefined)c._i=i;var m;if(all1)m=[1,0];else if(!ws.length)m=[nm(c.querySelector('h3').textContent+' '+(c.dataset.x||'')+' '+(c.dataset.v||'')).indexOf(raw)>=0?1:0,0];else m=sc(c,ws);c._s=(!f||c.dataset.c===f)?m:[0,0];if(c._s[0]&&!c._s[1])ex=1});cs.forEach(function(c){var ok=c._s[0]>0&&!(ex&&c._s[1]);c.hidden=!ok;if(ok)r.push(c)});var all=Array.prototype.slice.call(cs).sort(function(a,b){return (b.hidden?0:b._s[0])-(a.hidden?0:a._s[0])||a._i-b._i});var g=cs[0]&&cs[0].parentNode;all.forEach(function(c){g.appendChild(c)});r.sort(function(a,b){return b._s[0]-a._s[0]||a._i-b._i});return r}var q=document.getElementById('q'),f='',cs=document.querySelectorAll('#all .card');function ap(){{var r=srch(cs,q.value,f);document.getElementById('none').hidden=r.length>0}}function sf(v){{f=v;document.querySelectorAll('.chip').forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.f===f)}});ap()}}q.addEventListener('input',ap);document.querySelectorAll('[data-f]').forEach(function(b){{b.addEventListener('click',function(){{sf(b.dataset.f)}})}});</script>"
page("","FileMoss – Free Private Office Tools: PDF, Image Converters, Calculators","Free online office tools that run in your browser: merge and split PDF, HEIC to JPG, image compressor, CSV to Excel, word counter, business days and time card calculators.",home,{"@context":"https://schema.org","@type":"WebSite","name":"FileMoss","url":SITE+"/"})
EM="Duylinh30190@gmail.com"
def sp(p,t,d,b,title=None):page(p,title or (t+" – FileMoss"),d,f"<main class='w page'><h1>{t}</h1><div class='panel guide'>{b}</div></main>",{"@context":"https://schema.org","@type":"WebPage","name":t,"url":f"{SITE}/{p}/"})
sp("about","About FileMoss","FileMoss is a free set of 37 PDF, image, spreadsheet and text tools that process files in your browser. How that works, and where to send a correction.",open("content/about.en.html",encoding="utf-8").read(),title="About FileMoss – File tools that run on your device")
sp("how-we-test","How we test","The open-source libraries behind FileMoss, the automated tests we run, and a step-by-step way to confirm in DevTools that your file contents are not uploaded.",open("content/how-we-test.en.html",encoding="utf-8").read(),title="How we test FileMoss tools")
sp("privacy","Privacy Policy","FileMoss privacy policy.",f"<p><i>Last updated: October 29, 2026</i></p><h2>Your files and text</h2><p>All FileMoss tools process files and text locally in your web browser. Files you select, text you paste and numbers you enter are not uploaded to, or stored on, our servers.</p><h2>Hosting and logs</h2><p>The site is hosted on Cloudflare Pages, which may process technical data such as IP addresses for security and performance, as described in Cloudflare's privacy policy.</p><h2>Cookies and advertising</h2><p>We do not currently set cookies. In the future we may show ads (for example via Google AdSense). Third-party vendors, including Google, may then use cookies to serve ads based on your prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits. You can opt out of personalized advertising at <a href='https://adssettings.google.com'>Google Ads Settings</a> or <a href='https://www.aboutads.info'>aboutads.info</a>. This policy will be updated before any such service is enabled.</p><h2>Affiliate links</h2><p>Some pages may in future contain clearly disclosed affiliate links, at no extra cost to you.</p><h2>Anonymous usage counts</h2><p>To learn which tools are actually used, the site sends a tiny anonymous signal when you use a tool, for example when you press Calculate, choose a file, finish processing or download a result. The signal contains only the tool name, the type of action, the page language, your country as reported by Cloudflare and your browser family (such as Chrome). It never includes your files, text or the values you enter. Actions counted are: Calculate (including the first valid live result on a page), choose a file, finish processing, download and copy. Each count is stored with the date only (no time of day). We set no cookies, use no identifiers and do not store your IP address. To block abuse, the server keeps a salted one-way hash of your IP address and the current minute for at most a few minutes, then deletes it.</p><h2>Contact</h2><p>Questions about this policy: <a href='mailto:{EM}'>{EM}</a>.</p>")
sp("contact","Contact","Contact FileMoss.",f"<p>Found a bug, a wrong result, or want a new tool? We'd love to hear from you.</p><p>Email: <a href='mailto:{EM}'>{EM}</a></p><p>You can also <a href='https://github.com/yamakaru/filemoss/issues'>open an issue on GitHub</a>.</p>")
open("dist/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
# sitemap.xml/sitemap-*.xml are rewritten by i18n.py; real <lastmod> is added by seo_post.py (lastmod.json)
open("dist/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}/{p}</loc></url>" for p in [""]+[k+"/" for k in TOOLS]+["about/","privacy/","contact/"])+"</urlset>")
open(f"dist/{KEY}.txt","w").write(KEY)
# 404.html is a real not-found page written by seo_post.py (not a copy of the homepage)
print(len(TOOLS),"tools built")

# Host canonicalisation: *.pages.dev and www -> apex (301, path + query preserved).
# Exception: the IndexNow key file must return 200 on the same host (no redirect).
TOOLSET=[d for d in os.listdir("dist") if os.path.exists(f"dist/{d}/index.html") and d not in ("about","privacy","contact","how-we-test")]
_worker=(
    open("ev_worker.js").read()
    +"\nconst TOOLS=new Set("+json.dumps(sorted(TOOLSET))+");"
    +"\nconst INDEXNOW_PATH="+json.dumps("/"+KEY+".txt")+";"
    +"\nconst INDEXNOW_KEY="+json.dumps(KEY)+";"
    +"""
export default{async fetch(req,env){
  const u=new URL(req.url),h=u.hostname,apex=new URL('"""+SITE+"""').hostname;
  function stripEn(u){const p=u.pathname;if(p==='/en'||p==='/en/'||p.startsWith('/en/'))return (p.slice(3)||'/')+u.search}
  const en=stripEn(u);
  if(h!==apex&&h!=='localhost'&&(h.endsWith('.pages.dev')||h==='www.'+apex)){
    if(u.pathname===INDEXNOW_PATH){
      try{
        const asset=await env.ASSETS.fetch(req);
        if(asset&&asset.status===200){
          const headers=new Headers(asset.headers);
          if(!(headers.get('content-type')||'').toLowerCase().startsWith('text/plain')) headers.set('content-type','text/plain; charset=utf-8');
          return new Response(asset.body,{status:200,headers});
        }
      }catch(e){}
      return new Response(INDEXNOW_KEY,{status:200,headers:{'content-type':'text/plain; charset=utf-8'}});
    }
    return Response.redirect('"""+SITE+"""'+(en||(u.pathname+u.search)),301);
  }
  if(en)return Response.redirect((h==='localhost'?u.origin:'"""+SITE+"""')+en,301);
  if(u.pathname==='/api/e')return ev(req,env,'filemoss','filemoss.com',TOOLS);
  if(u.pathname==='/api/usage')return usage(req,env,'filemoss');
  return env.ASSETS.fetch(req);
}};
"""
)
open("dist/_worker.js","w").write(_worker)
import glob as _g,shutil as _sh
_sh.copy("t.js","dist/t.js")
for _f in _g.glob("dist/**/*.html",recursive=True):
    _h=open(_f).read()
    if "/t.js" not in _h:open(_f,"w").write(_h.replace("</body>","<script src='/t.js' defer></script></body>",1))
subprocess.run(["python3","i18n.py","FileMoss",SITE],check=True)
# cache-busting: /assets/* is cached for a week at the edge, so every reference carries a content hash
import hashlib as _h,glob as _g,re as _r
_V={}
for _f in _g.glob("dist/assets/**/*",recursive=True):
    if os.path.isfile(_f) and not _f.endswith(".gz"):_V[_f[len("dist"):]]=_h.sha256(open(_f,"rb").read()).hexdigest()[:10]
_pat=_r.compile(r"(/assets/[\w./-]+?\.(?:js|mjs|css|wasm))(?![\w?])")
for _f in _g.glob("dist/**/*.html",recursive=True)+[x for x in _g.glob("dist/assets/**/*.js",recursive=True) if "/tess/" not in x]:
    _s=open(_f,encoding="utf-8").read();_n=_pat.sub(lambda m:m.group(1)+"?v="+_V[m.group(1)] if m.group(1) in _V else m.group(1),_s)
    if _n!=_s:open(_f,"w",encoding="utf-8").write(_n)
print("cache-busted",len(_V),"assets")

subprocess.run(["python3","searchidx.py"],check=True)

subprocess.run(["python3","seo_post.py"],check=True)
