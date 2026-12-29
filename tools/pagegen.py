#!/usr/bin/env python3
# Ortak sayfa iskeleti: index.html'in stil/header/footer'ından statik alt sayfalar üretir.
# build-pages.py (kurumsal) ve build-category-pages.py (kategori/marka) BUNU import eder.
# index.html'in CSS'i değişince ÜÇÜNÜ de yeniden çalıştır.
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
idx = (ROOT/'index.html').read_text(encoding='utf-8')
style  = re.search(r'<style>.*?</style>', idx, re.S).group(0)
fonts  = re.search(r'<link rel="stylesheet" href="assets/fonts/inter\.css[^"]*">', idx).group(0)
header = re.search(r'<header id="hdr">.*?</header>', idx, re.S).group(0)
footer = re.search(r'<footer>.*?</footer>', idx, re.S).group(0)
def sub(html, cur):
    html = html.replace('href="#top"', 'href="index.html"')
    html = re.sub(r'href="#([a-z-]+)"', r'href="index.html#\1"', html)
    html = html.replace(f'href="{cur}"', f'href="{cur}" aria-current="page"')
    # menüdeki "English": İngilizce karşılığı olan sayfa ona, ötekiler İngilizce ana sayfaya gider
    if cur == 'demiryolu-isiticilari.html':
        html = html.replace('<a href="electric-heater-manufacturer-turkey.html" lang="en"', '<a href="railway-heaters.html" lang="en"')
    if cur == 'rezistans-cesitleri.html':
        html = html.replace('<a href="electric-heater-manufacturer-turkey.html" lang="en"', '<a href="industrial-heating-elements.html" lang="en"')
    return html

EXTRA_CSS = '''
  /* İÇ SAYFA. Giriş: ürün, sayfayı boydan boya geçen çelik borunun üstünde durur; boru yalnız ürünün altında kızar. */
  .pad{padding-block:clamp(60px,7vw,116px)}
  .pg{background:var(--bg2) url(assets/img/desen-isisah.svg) 0 0/var(--desen);padding-top:clamp(40px,5vw,84px)}
  .pg .wrap{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:0 32px;align-items:end}
  .pg .soz{grid-column:1/8;align-self:center;padding-bottom:clamp(44px,5.4vw,92px)}
  .pg h1{font-size:clamp(34px,4.5vw,68px);line-height:1.04}
  .pg .lead{max-width:56ch;margin-top:26px;color:var(--muted);font-size:clamp(17px,1.35vw,20px);line-height:1.55}
  .pg .hero-visual{grid-column:8/-1}
  .pg .hero-visual img{width:100%;max-height:clamp(260px,36vw,520px);object-fit:contain;object-position:50% 100%}
  .pg.foto .hero-visual{margin-right:calc(-1*max(var(--pad),(100vw - 1472px)/2 + var(--pad)))}
  .pg.foto .hero-visual img{height:clamp(280px,33vw,520px);max-height:none;object-fit:cover;object-position:50% 50%}
  .pg .raf{position:relative;height:14px;background:var(--boru);box-shadow:0 14px 16px -10px rgba(31,31,35,.32)}
  .pg .raf::after{content:"";position:absolute;inset:0 max(0px,(100vw - 1472px)/2) 0 52%;background:linear-gradient(180deg,rgba(255,255,255,.6),rgba(255,255,255,0) 38%,rgba(60,0,10,.45)),linear-gradient(90deg,#C1163F,#E4501F 45%,#F09E06 70%,#C1163F);-webkit-mask:linear-gradient(90deg,#0000,#000 22%,#000 80%,#0000);mask:linear-gradient(90deg,#0000,#000 22%,#000 80%,#0000);animation:kiz 1.8s .25s var(--ease-out) both}
  @keyframes kiz{from{opacity:0}}
  .pg+.pad{padding-top:clamp(56px,6vw,100px)}
  .pad+.pad,style+.pad~.pad{padding-top:0}

  .sec-head{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:18px 32px;align-items:first baseline;margin-bottom:clamp(30px,3.4vw,54px)}
  .sec-head h2{grid-column:1/8;max-width:18ch;font-size:clamp(30px,3.5vw,52px)}
  .sec-head p{grid-column:8/-1;max-width:46ch;color:var(--muted)}

  .prose p,.prose ul,.prose ol{max-width:68ch}
  .prose p{margin-top:18px}
  .prose>p:first-child{margin-top:0;font-size:clamp(19px,1.55vw,23px);line-height:1.5}
  .prose h2{max-width:22ch;margin-top:clamp(48px,5vw,80px);font-size:clamp(28px,2.9vw,42px)}
  .prose h2:first-child{margin-top:0}
  .prose h3{margin-top:34px}
  .prose h3.arabas{margin-top:30px}
  .prose ul,.railbox ul{margin-top:18px}
  .prose li,.railbox li{padding:13px 0 12px;border-bottom:1px solid var(--line)}
  .prose a:not(.btn),.katcard a,.pgcta-mail a{text-decoration:underline;text-decoration-thickness:2px;text-decoration-color:#9AA2AA;text-underline-offset:4px;transition:text-decoration-color .2s}
  .prose a:not(.btn):hover,.katcard a:hover,.pgcta-mail a:hover{text-decoration-color:var(--acc)}
  .pgcta{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}
  .pgcta-mail,.prose .pgcta-mail{margin-top:20px;color:var(--muted)}

  /* ürün dökümü: katalog satırı. Satırın üstündeki çelik çizgi, üstüne gelince ısınır */
  .katcard{position:relative;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:10px 32px;padding:30px 0 34px}
  .katcard::before,.hubcard::after{content:"";position:absolute;inset:0 0 auto;height:3px;background:var(--isi) 0 0/0 100% no-repeat,#9AA2AA;transition:background-size .5s var(--ease-out)}
  .katcard:hover::before,.hubcard:hover::after,.hubcard:focus-visible::after{background-size:100% 100%,auto}
  .katcard h3{grid-column:1/5}
  .katcard p{grid-column:5/10;color:var(--muted);max-width:56ch}
  .katcard .chips{grid-column:10/-1;font-weight:500;line-height:1.35}
  .katcard .chips span{display:block;padding:0 0 9px}
  .hubgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 32px}
  .hubcard{position:relative;display:block;padding:24px 0 30px;text-decoration:none}
  .hubcard::after{inset:auto 0 0}
  .hubcard b{display:block;font:640 clamp(22px,2vw,30px)/1.2 var(--disp);letter-spacing:-.012em}
  .hubcard span{display:block;margin-top:8px;color:var(--muted)}

  .two{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:48px 32px;align-items:start}
  .two>:first-child{grid-column:1/7}
  .two>:last-child{grid-column:8/-1}
  .time,.railtime{position:relative;padding-left:44px}
  .time::before,.railtime::before{content:"";position:absolute;inset:0 auto 0 0;width:12px;background:linear-gradient(90deg,#fff,#c9cfd5 30%,#8f979f 78%,#c4cad0)}
  .time .row,.railtime .row{display:grid;grid-template-columns:clamp(86px,8vw,130px) minmax(0,1fr);gap:4px 24px;padding:0 0 26px}
  .time .row:last-child,.railtime .row:last-child{padding-bottom:4px}
  .yr{font:640 clamp(23px,1.9vw,29px)/1.15 var(--disp);letter-spacing:-.012em;white-space:nowrap}
  .tx{color:var(--muted);padding-top:2px}
  .tx b{color:var(--ink);font-weight:600}
  .railtime .row{grid-template-columns:clamp(120px,12vw,190px) minmax(0,72ch)}
  .railcols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:48px 32px}
  .railbox{padding-top:26px;border-top:3px solid #9AA2AA}
  .badges{display:grid;gap:0;max-width:68ch;margin-top:34px}
  .badges span{display:flex;justify-content:space-between;gap:24px;padding:13px 0 12px;border-bottom:1px solid var(--line);color:var(--muted)}
  .badges b{color:var(--ink);font-weight:600}
  .kareler{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px}
  .kareler img{width:100%;aspect-ratio:4/3;object-fit:cover}
  .kareler figcaption{margin-top:14px;font-weight:600}
  .logorow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 32px}
  .logorow a{position:relative;display:block;padding:0 0 26px;text-decoration:none}
  .logorow a::after{content:"";position:absolute;inset:auto 0 0;height:3px;background:var(--isi) 0 0/0 100% no-repeat,#9AA2AA;transition:background-size .5s var(--ease-out)}
  .logorow a:hover::after,.logorow a:focus-visible::after{background-size:100% 100%,auto}
  .logorow img{height:64px;width:auto}
  .logorow span{display:block;margin-top:20px;color:var(--muted)}
  .vmbox p{margin-top:22px;font-size:clamp(20px,1.8vw,27px);line-height:1.42}
  .quote{max-width:62ch;margin-top:30px;padding-left:32px;background:linear-gradient(90deg,#fff,#c9cfd5 30%,#8f979f 78%,#c4cad0) 0 0/8px 100% no-repeat;font-size:clamp(19px,1.5vw,22px);line-height:1.5}
  .quote footer{padding:18px 0 0;background:none;color:var(--muted);font-size:17px}
  .en-prose p{max-width:74ch}
  @media(max-width:900px){
    .pg .wrap,.two,.sec-head,.katcard,.railcols{display:block}
    .pg .soz{padding-bottom:0}
    .pg .hero-visual{margin:30px auto 0;max-width:560px}
    .pg .hero-visual img{max-height:320px}
    .pg.foto .hero-visual{max-width:none;margin-inline:calc(-1*var(--pad))}
    .pg.foto .hero-visual img{height:auto;aspect-ratio:3/2}
    .pg .raf::after{inset:0 8%}
    .sec-head p{margin-top:16px}
    .katcard{padding:24px 0 28px}.katcard p{margin-top:12px}.katcard .chips{margin-top:16px}
    .two>:last-child,.railbox+.railbox{margin-top:56px}
    .hubgrid,.kareler{grid-template-columns:minmax(0,1fr)}
    .logorow{grid-template-columns:minmax(0,1fr);gap:34px}
  }
  @media(max-width:560px){.time .row,.railtime .row{display:block}.tx{display:block;margin-top:6px}}

  /* Ürünler çelik rafta: ana sayfadaki #urSerit ile aynı kurulum */
  .rafta{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));row-gap:clamp(56px,6vw,100px)}
  .rafta .katcard{display:block;padding:0}
  .rafta .katcard::before{content:none}
  .rafta .g3{grid-column:span 3}.rafta .g4{grid-column:span 4}.rafta .g5{grid-column:span 5}.rafta .g6{grid-column:span 6}.rafta .g7{grid-column:span 7}
  .rafta .urg{display:flex;align-items:flex-end;justify-content:center;height:clamp(230px,25vw,390px);padding-inline:7%}
  .rafta .urg img{width:auto;max-width:100%;max-height:calc(var(--k,.94)*100%);object-fit:contain;object-position:50% 100%}
  .rafta .raf{position:relative;height:12px;background:var(--boru);box-shadow:0 14px 16px -10px rgba(31,31,35,.32)}
  .rafta .raf::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.6),rgba(255,255,255,0) 38%,rgba(60,0,10,.45)),linear-gradient(90deg,rgba(193,22,63,0),#C1163F 18%,#F07A12 50%,#C1163F 82%,rgba(193,22,63,0));opacity:0;transition:opacity .55s}
  .rafta .katcard:hover .raf::after,.rafta .katcard:focus-within .raf::after{opacity:1}
  .rafta h3{margin-top:24px;padding-right:28px}
  .rafta h3 a{text-decoration:none}
  .rafta h3 a::after{content:"";position:absolute;inset:0}
  .rafta p{margin-top:8px;padding-right:28px;max-width:44ch}
  .rafta .chips{margin-top:12px;padding-right:28px;max-width:44ch;line-height:1.5}
  .two h2{margin:0 0 26px;font-size:clamp(27px,2.5vw,38px)}
  .railtime+.railcols{margin-top:clamp(64px,7vw,110px)}
  @media(max-width:900px){.rafta .katcard{grid-column:span 6}}
  @media(max-width:620px){.rafta{row-gap:48px}.rafta .katcard{grid-column:1/-1}.rafta .urg{height:auto;padding-inline:7%}.rafta .urg img{max-height:calc(var(--k,.94)*62vw)}.rafta h3{margin-top:20px}}
  .rafta img[src*=boykur]{-webkit-mask:linear-gradient(90deg,#0000,#000 14%);mask:linear-gradient(90deg,#0000,#000 14%)}
  @media(min-width:901px){.pg.foto .soz{grid-column:1/6}.pg.foto .hero-visual{grid-column:6/-1}}
  @media(min-width:901px){
    .en-prose:has(>h2){display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:32px}
    .en-prose>h2{grid-column:1/6;grid-row:1/span 9}
    .en-prose:has(>h2)>:not(h2){grid-column:6/-1}
    .en-prose:has(>h2)>.pgcta{justify-self:start}
  }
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
  // kuruluş yılından bugüne geçen yıl elle yazılmaz (JS yoksa HTML'deki değer kalır)
  document.querySelectorAll('[data-kurulus]').forEach(el=>{el.textContent=new Date().getFullYear()-(+el.dataset.kurulus)+(el.dataset.suffix||'')});
  const yr=document.getElementById('yr');if(yr)yr.textContent=new Date().getFullYear();
</script>'''

def gorunen(html, dil='tr'):
    """Yalnız ekranda görünen metni sadeleştirir (öznitelik, betik ve JSON-LD aynı kalır):
    ' · ' ayraçları virgüle, '&' işareti 've' / 'and' sözcüğüne döner."""
    ve = 've' if dil == 'tr' else 'and'
    out, atla = [], 0
    for p in re.split(r'(<!--.*?-->|<[^>]+>)', html, flags=re.S):
        if p.startswith('<'):
            if re.match(r'<(script|style)\b', p): atla += 1
            elif re.match(r'</(script|style)>', p): atla -= 1
        elif not atla:
            p = re.sub(r'\s+·\s+', ', ', p)
            p = re.sub(r'(?<=\s)(&amp;|&)(?=\s)', ve, p)
        out.append(p)
    return ''.join(out)


OZEL = {'Arçelik', 'Vestel', 'Tofaş', 'Bursa', 'Türkiye', 'Ankara', 'İstanbul', 'Ø', 'Fan-Coil', 'Pro', 'Oxiris', 'Ar-Ge', 'Uğur', 'Böceği', 'Alman', 'Avrupa', 'Türk', 'R&amp;D', 'Combi', 'CondHex', 'E-Hex', 'Anadolu'}


def cumle(ad, dil='tr'):
    """Ürün adını cümle düzeninde gösterir: 'Fırın Üst Rezistans' olur 'Fırın üst rezistans'.
    Özel adlar, kısaltmalar ve rakamlı kodlar olduğu gibi kalır. Yalnız görünen başlık içindir."""
    s = re.split(r'(\s+|/|\()', ad)
    ilk = True
    for i, w in enumerate(s):
        if not w.strip() or w in '/(':
            continue
        harf = re.sub(r'[^A-Za-zÇĞİÖŞÜçğıöşü]', '', w)
        if not ilk and harf and w not in OZEL and not re.search(r'\d', w) and not (len(harf) > 1 and harf == harf.upper()):
            s[i] = (w.replace('I', 'ı').replace('İ', 'i') if dil == 'tr' else w).lower()
        elif ilk and '-' in w and w not in OZEL and not re.search(r'\d', w):
            bas, son = w.split('-', 1)
            s[i] = bas + '-' + (son.replace('I', 'ı').replace('İ', 'i') if dil == 'tr' else son).lower()
        ilk = False
    return ''.join(s)


def olcu(yol):
    """webp dosyasının gerçek genişlik ve yüksekliğini başlığından okur."""
    b = (ROOT/yol).read_bytes()
    if b[12:16] == b'VP8X':
        return 1+int.from_bytes(b[24:27], 'little'), 1+int.from_bytes(b[27:30], 'little')
    if b[12:16] == b'VP8L':
        n = int.from_bytes(b[21:25], 'little')
        return 1+(n & 0x3FFF), 1+((n >> 14) & 0x3FFF)
    return int.from_bytes(b[26:28], 'little') & 0x3FFF, int.from_bytes(b[28:30], 'little') & 0x3FFF


# Rafın sıra düzeni: ürün sayısına göre 12 sütunluk ızgarada kaplanan genişlikler.
DIZI = {2: [7, 5], 3: [6, 3, 3], 4: [7, 5, 5, 7], 5: [7, 5, 4, 4, 4], 6: [6, 3, 3, 4, 4, 4], 7: [6, 3, 3, 3, 3, 3, 3],
        8: [6, 3, 3, 3, 3, 6, 5, 7], 9: [6, 3, 3, 4, 4, 4, 3, 3, 6], 10: [7, 5, 4, 4, 4, 5, 7, 4, 4, 4]}
# Bazı ürünler rafı doldurmasın diye yükseklik payı (varsayılan yüzde 94).
BOY = {'ocak': 78, 'serpantin': 82, 'kangal': 78, 'firinrez': 80, 'disk': 80, 'defrost': 66, 'boyler': 62, 'oval': 82,
       'helis': 88, 'rezistans': 90, 'bulasik': 84, 'mobil': 80, 'bitermik': 78, 'baseboard': 74, 'makas': 84}


def etiketler(chips, dil='tr'):
    """['Daldırma Tip', 'Boru Tip'] listesini 'Daldırma tip, boru tip' satırına çevirir."""
    out = []
    for i, c in enumerate(chips):
        c = cumle(c, dil)
        ilk = re.match(r'[^\s/,-]+', c)
        if i and ilk and ilk.group(0) not in OZEL and re.match(r'[A-ZÇĞİÖŞÜ][a-zçğıöşü]', c):
            c = (c[0].replace('I', 'ı').replace('İ', 'i') if dil == 'tr' else c[0]).lower() + c[1:]
        out.append(c)
    return ', '.join(out)


def raf_dizi(items, dil='tr'):
    """Ürünleri ana sayfadaki gibi tek parça çelik borunun üstüne dizer.
    items: (görsel adı, ad, metin, etiketler, bağlantı, sona eklenecek html)"""
    out = ['<div class="katgrid rafta">']
    for (img, ad, metin, etiket, href, son), g in zip(items, DIZI[len(items)]):
        w, h = olcu(f'assets/img/u-{img}.webp')
        y = f' style="--k:{BOY[img]/100:g}"' if img in BOY else ''
        dilek = ' hreflang="tr"' if dil == 'en' else ''
        isim = f'<a href="{href}"{dilek}>{ad}</a>' if href else ad
        chips = f'<div class="chips">{etiketler(etiket, dil)}</div>' if etiket else ''
        out.append(f'<article class="katcard g{g}"><div class="urg"><img src="assets/img/u-{img}.webp" alt="{ad}" width="{w}" height="{h}"{y} loading="lazy"></div>'
                   f'<div class="raf" aria-hidden="true"></div><h3>{isim}</h3><p>{metin}</p>{chips}{son or ""}</article>')
    out.append('</div>')
    return '\n'.join(out)


def gorsel(vis):
    """Giriş görseli: ürün dekupeleri kırpılmış u-*.webp ile değişir (borunun üstüne tam otursun).
    Fotoğraflar sağ kenara taşar (foto=True)."""
    m = re.search(r'assets/products/([\w-]+)\.webp', vis)
    if not m:
        return vis, True
    ad = f'assets/img/u-{m.group(1)}.webp'
    w, h = olcu(ad)
    vis = vis.replace(m.group(0), ad)
    vis = re.sub(r'width="\d+"', f'width="{w}"', vis)
    return re.sub(r'height="\d+"', f'height="{h}"', vis), False


def page(fn, title, desc, kick, h1, lead, body, ld, vis, og_image=None, og_w=1200, og_h=630, head_extra='', dil='tr'):
    # og_image: assets/... köküne göreli yol (gerçek görsel, showroom altında barındırılır — deploy topolojisi).
    # Verilmezse (veya boyutu okunamadıysa) jenerik og-cover.jpg 1200x630'a düşer; ASLA sahte 1200x630 iddia etme
    # (çağıran taraf gerçek piksel boyutunu sips/python ile ölçüp og_w/og_h ile geçirmeli).
    url = f'https://isisah.com.tr/{fn}'
    og_url = f'https://isisah.com.tr/showroom/{og_image}' if og_image else 'https://isisah.com.tr/showroom/assets/img/og-cover.jpg'
    lead_html = f'<p class="lead">{lead}</p>' if lead else ''
    vis, foto = gorsel(vis)
    h1 = re.sub(r'\.$', '', re.sub(r' · ', '<br>', h1))
    h1, lead_html, body = gorunen(h1, dil), gorunen(lead_html, dil), gorunen(body, dil)
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<meta name="theme-color" content="#FFFFFF" />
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
<section class="pg{' foto' if foto else ''}">
  <div class="wrap">
    <div class="soz">
      <h1>{h1}</h1>
      {lead_html}
    </div>
    <div class="hero-visual">{vis}</div>
  </div>
  <div class="raf" aria-hidden="true"></div>
</section>
{body}
</main>

{sub(footer, fn)}
{CORE_JS}
</body>
</html>
'''

ORG = '{"@context":"https://schema.org","@type":"Organization","name":"ISIŞAH GROUP","legalName":"ISIŞAH Endüstriyel","url":"https://isisah.com.tr/","foundingDate":"1982","address":{"@type":"PostalAddress","streetAddress":"DOSAB Ali Osman Sönmez Cad. No:11","addressLocality":"Osmangazi","addressRegion":"Bursa","postalCode":"16369","addressCountry":"TR"},"telephone":"+90 224 261 05 27","email":"info@isisah.com.tr","sameAs":["https://www.instagram.com/isisah_group","https://www.linkedin.com/in/isi%C5%9Fah-group-9b45aa125/"],"brand":[{"@type":"Brand","name":"ISIŞAH ENDÜSTRİYEL"},{"@type":"Brand","name":"BORŞAH BORU"},{"@type":"Brand","name":"SALMEX"}]}'

