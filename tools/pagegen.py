#!/usr/bin/env python3
# Ortak sayfa iskeleti: index.html'in stil/header/footer'ından statik alt sayfalar üretir.
# build-pages.py (kurumsal) ve build-category-pages.py (kategori/marka) BUNU import eder.
# index.html'in CSS'i değişince ÜÇÜNÜ de yeniden çalıştır.
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
idx = (ROOT/'index.html').read_text(encoding='utf-8')
style  = re.search(r'<style>.*?</style>', idx, re.S).group(0)
fonts  = re.search(r'<link rel="stylesheet" href="assets/fonts/inter\.css">', idx).group(0)
header = re.search(r'<header id="hdr">.*?</header>', idx, re.S).group(0)
footer = re.search(r'<footer>.*?</footer>', idx, re.S).group(0)
def sub(html, cur):
    html = html.replace('href="#top"', 'href="index.html"')
    html = re.sub(r'href="#([a-z-]+)"', r'href="index.html#\1"', html)
    html = html.replace(f'href="{cur}"', f'href="{cur}" aria-current="page"')
    return html

EXTRA_CSS = '''
  .pg{padding:calc(74px + clamp(40px,6vw,84px)) 0 clamp(36px,5vw,64px);position:relative;z-index:1}
  .pg .wrap{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(28px,4vw,56px);align-items:center}
  .pg .hero-visual{aspect-ratio:16/11}
  .pg .hero-visual img{object-position:76% center}
  .kareler{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:8px}
  .kareler figure{position:relative;overflow:hidden;aspect-ratio:16/10;background:var(--bg2)}
  .kareler img{width:100%;height:100%;object-fit:cover;transition:transform 600ms var(--ease-out)}
  .kareler figcaption{position:absolute;left:0;bottom:0;z-index:2;font-weight:600;font-size:.68rem;letter-spacing:.16em;text-transform:uppercase;color:#26262A;background:#F5F3EE;padding:7px 12px}
  @media(hover:hover){.kareler figure:hover img{transform:scale(1.04)}}
  .logorow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:8px}
  .logorow a{display:flex;flex-direction:column;align-items:center;gap:14px;padding:34px 22px;background:var(--dark);border-bottom:3px solid var(--dark);transition:border-color 200ms var(--ease-out)}
  .logorow a img{height:54px;width:auto}
  .logorow a span{font-weight:600;font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;color:var(--on-dark-m);text-align:center}
  @media(hover:hover){.logorow a:hover{border-bottom-color:var(--amber)}}
  @media(max-width:960px){.pg{padding-top:calc(74px + 34px)}.pg .wrap{grid-template-columns:minmax(0,1fr)}.pg .hero-visual{aspect-ratio:16/9}.kareler{grid-template-columns:minmax(0,1fr)}.logorow{grid-template-columns:minmax(0,1fr)}}
  .pg .kick{display:block;color:var(--muted)}
  .pg .kick b{color:var(--acc);font-weight:600}
  .pg h1{font-size:clamp(2.5rem,5.6vw,4.4rem);margin:18px 0 0;line-height:1.04}
  @media(max-width:560px){.pg h1{font-size:clamp(2.1rem,10vw,2.6rem)}}
  .pg .lead{color:var(--muted);font-size:1.12rem;max-width:760px;margin-top:22px}
  .prose{max-width:820px}
  .prose p{color:var(--steel);margin-top:18px;font-size:1.04rem}
  .prose h2{font-size:clamp(1.8rem,3.6vw,2.6rem);margin-top:70px}
  .prose h2:first-child{margin-top:0}
  .prose ul{list-style:none;margin-top:18px;display:flex;flex-direction:column;gap:10px}
  .prose li{display:flex;gap:12px;color:var(--steel)}
  .prose li::before{content:"";flex:none;width:6px;height:6px;margin-top:.68em;background:var(--acc)}
  .quote{border-left:3px solid var(--acc);padding:4px 0 4px 24px;margin-top:26px;color:var(--ink);font-family:var(--disp);font-size:1.28rem;line-height:1.42}
  .quote footer{padding:14px 0 0;color:var(--muted);font-family:var(--body);font-size:.86rem;line-height:1.5}
  .two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,4vw,56px);align-items:start}
  .two .time{margin-top:0}
  .badges{display:flex;flex-wrap:wrap;gap:8px 26px;margin-top:26px;padding-top:16px;border-top:1px solid var(--line)}
  .badges span{font-weight:600;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
  .badges span b{color:var(--ink);font-weight:600;margin-left:8px}
  .vmbox{border-top:1px solid var(--ink);padding:26px 0 0}
  .vmbox h2{font-size:2rem;margin:0 0 14px}
  .vmbox p{color:var(--steel);font-size:1.12rem;line-height:1.7}
  .vmbox .k{font-weight:600;font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);margin-bottom:12px;display:block}
  .pgcta{display:flex;gap:14px;flex-wrap:wrap;margin-top:44px}
  @media(max-width:900px){.two{grid-template-columns:minmax(0,1fr)}}
'''

CORE_JS = '''<script>
  // header shrink
  const hdr=document.getElementById('hdr');
  addEventListener('scroll',()=>hdr.classList.toggle('small',scrollY>40),{passive:true});
  // mobile menu
  const menuBtn=document.getElementById('menuBtn');
  const linksNav=document.getElementById('links');
  const syncMenu=()=>menuBtn.setAttribute('aria-expanded',hdr.classList.contains('open')?'true':'false');
  function closeAllDD(){document.querySelectorAll('.navdd').forEach(dd=>{dd.classList.remove('open');dd.querySelector('.dd-btn').setAttribute('aria-expanded','false');});}
  function openMenu(){hdr.classList.add('open');syncMenu();const first=linksNav.querySelector('a,button');if(first)first.focus();}
  function closeMenu(focusBtn){hdr.classList.remove('open');syncMenu();closeAllDD();if(focusBtn)menuBtn.focus();}
  menuBtn.onclick=()=>{hdr.classList.contains('open')?closeMenu(false):openMenu();};
  document.querySelectorAll('#links a').forEach(a=>a.addEventListener('click',()=>closeMenu(false)));
  addEventListener('keydown',(e)=>{if(e.key==='Escape'&&hdr.classList.contains('open')){closeMenu(true);}});
  // nav açılır menüleri (Sektörler / Kurumsal) — disclosure pattern (index.html ile birebir)
  document.querySelectorAll('.navdd').forEach(dd=>{
    const btn=dd.querySelector('.dd-btn'),menu=dd.querySelector('.dd-menu');
    const open=()=>{closeAllDD();dd.classList.add('open');btn.setAttribute('aria-expanded','true');};
    const close=(focusBtn)=>{dd.classList.remove('open');btn.setAttribute('aria-expanded','false');if(focusBtn)btn.focus();};
    btn.addEventListener('click',e=>{e.stopPropagation();dd.classList.contains('open')?close(false):open();});
    btn.addEventListener('keydown',e=>{
      if(e.key==='Escape'&&dd.classList.contains('open')){e.stopPropagation();close(true);}
      else if(e.key==='ArrowDown'&&!dd.classList.contains('open')){e.preventDefault();open();const f=menu.querySelector('a');if(f)f.focus();}
    });
    menu.addEventListener('keydown',e=>{if(e.key==='Escape'){e.stopPropagation();close(true);}});
    dd.addEventListener('focusout',e=>{if(!dd.contains(e.relatedTarget))close(false);});
  });
  document.addEventListener('click',e=>{if(!e.target.closest('.navdd'))closeAllDD();});
  const reveals=[...document.querySelectorAll('.reveal')];
  let raf=0;
  function showReveals(){raf=0;const vh=innerHeight;let remaining=false;
    for(const el of reveals){if(!el.classList.contains('in')){
      if(el.getBoundingClientRect().top<vh*0.92)el.classList.add('in');else remaining=true;}}
    return remaining;}
  const kick=()=>{if(!raf)raf=requestAnimationFrame(showReveals)};
  addEventListener('scroll',kick,{passive:true,capture:true});
  addEventListener('resize',kick,{passive:true});
  addEventListener('load',showReveals);
  const iv=setInterval(()=>{if(!showReveals())clearInterval(iv);},250);
  setTimeout(()=>{reveals.forEach(el=>el.classList.add('in'));clearInterval(iv);},3000);
  showReveals();
  // kuruluş yılından bugüne geçen yıl elle yazılmaz (JS yoksa HTML'deki değer kalır)
  document.querySelectorAll('[data-kurulus]').forEach(el=>{const y=new Date().getFullYear()-(+el.dataset.kurulus);if('count' in el.dataset)el.dataset.count=y;else el.textContent=y;});
  const counters=[...document.querySelectorAll('[data-count]')];
  const redM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fmt=(el,v)=>{el.textContent=(el.dataset.prefix||'')+v.toLocaleString('tr-TR')+(el.dataset.suffix||'');};
  const io=new IntersectionObserver(es=>es.forEach(e=>{
    if(!e.isIntersecting)return; io.unobserve(e.target);
    const el=e.target,end=+el.dataset.count;
    if(redM){fmt(el,end);return;}
    const t0=performance.now(),D=1400;
    (function tick(t){const k=Math.min(1,(t-t0)/D),ease=1-Math.pow(1-k,3);
      fmt(el,Math.round(end*ease)); if(k<1)requestAnimationFrame(tick);})(t0);
  }),{threshold:0.4});
  counters.forEach(el=>io.observe(el));
  document.getElementById('yr').textContent=new Date().getFullYear();
</script>'''

def page(fn, title, desc, kick, h1, lead, body, ld, vis, og_image=None, og_w=1200, og_h=630, head_extra=''):
    # og_image: assets/... köküne göreli yol (gerçek görsel, showroom altında barındırılır — deploy topolojisi).
    # Verilmezse (veya boyutu okunamadıysa) jenerik og-cover.jpg 1200x630'a düşer; ASLA sahte 1200x630 iddia etme
    # (çağıran taraf gerçek piksel boyutunu sips/python ile ölçüp og_w/og_h ile geçirmeli).
    url = f'https://isisah.com.tr/{fn}'
    og_url = f'https://isisah.com.tr/showroom/{og_image}' if og_image else 'https://isisah.com.tr/showroom/assets/img/og-cover.jpg'
    kick_html = f'<span class="kick">{kick}</span>' if kick else ''
    lead_html = f'<p class="lead">{lead}</p>' if lead else ''
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<meta name="theme-color" content="#F5F3EE" />
<link rel="canonical" href="{url}" />{head_extra}
<meta property="og:type" content="website" />
<meta property="og:site_name" content="ISIŞAH GROUP" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{og_url}" />
<meta property="og:image:width" content="{og_w}" /><meta property="og:image:height" content="{og_h}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1" />
<meta property="og:locale" content="tr_TR" />
<meta name="twitter:title" content="{title}" />
<meta name="twitter:description" content="{desc}" />
<meta name="twitter:image" content="{og_url}" />
<script type="application/ld+json">{ld}</script>
<link rel="icon" href="/favicon.ico" sizes="32x32" />
<link rel="icon" type="image/png" sizes="48x48" href="assets/img/favicon-48.png" />
<link rel="icon" type="image/png" sizes="192x192" href="assets/img/favicon-192.png" />
<link rel="apple-touch-icon" sizes="180x180" href="assets/img/apple-touch-icon.png" />
<link rel="manifest" href="assets/site.webmanifest" />
<script>document.documentElement.classList.add('js')</script>
{fonts}
{style[:-8]}{EXTRA_CSS}</style>
</head>
<body>
<a class="skip-link" href="#main">İçeriğe atla</a>
{sub(header, fn)}

<main id="main">
<a id="top"></a>
<section class="pg">
  <div class="wrap">
    <div class="reveal in">
      {kick_html}
      <h1>{h1}</h1>
      {lead_html}
    </div>
    <div class="hero-visual reveal in" data-d="2">{vis}</div>
  </div>
</section>
{body}
</main>

{sub(footer, fn)}
{CORE_JS}
</body>
</html>
'''

ORG = '{"@context":"https://schema.org","@type":"Organization","name":"ISIŞAH GROUP","legalName":"ISIŞAH Endüstriyel","url":"https://isisah.com.tr/","foundingDate":"1982","address":{"@type":"PostalAddress","streetAddress":"DOSAB Ali Osman Sönmez Cad. No:11","addressLocality":"Osmangazi","addressRegion":"Bursa","postalCode":"16369","addressCountry":"TR"},"telephone":"+90 224 261 05 27","email":"info@isisah.com.tr","sameAs":["https://www.instagram.com/isisah_group","https://www.linkedin.com/in/isi%C5%9Fah-group-9b45aa125/"],"brand":[{"@type":"Brand","name":"ISIŞAH ENDÜSTRİYEL"},{"@type":"Brand","name":"BORŞAH BORU"},{"@type":"Brand","name":"SALMEX"}]}'

