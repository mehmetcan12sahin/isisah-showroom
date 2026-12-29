#!/usr/bin/env python3
# Ürün sayfalarının ortak parçaları: ölçü tablosu, raf, soru-cevap, sayfa kimliği (JSON-LD).
# Ölçüler TEK KAYNAK assets/data/katalog-olculer.json'dan gelir (basılı 2016 kataloğu); katalogda olmayan değer yazılmaz.
import html, json, re
from urllib.parse import quote
from pagegen import ROOT, page, ORG, olcu, gorunen

OLCU = json.loads((ROOT/'assets/data/katalog-olculer.json').read_text(encoding='utf-8'))
SITE = 'https://isisah.com.tr/'
GUNCEL = '2026-12-30'

STIL = '''
<style>
  .tablo{overflow-x:auto;margin-top:30px;-webkit-overflow-scrolling:touch}
  .tablo+.tablo{margin-top:56px}
  .tablo table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
  .tablo caption{padding-bottom:16px;text-align:left;font:640 clamp(20px,1.7vw,26px)/1.2 var(--disp);letter-spacing:-.012em}
  .tablo th,.tablo td{padding:12px 22px 11px 0;border-bottom:1px solid var(--line);text-align:left;vertical-align:baseline;white-space:nowrap}
  .tablo thead th{border-bottom:3px solid #9AA2AA;font-weight:600}
  .tablo tbody th{font-weight:600}
  .tablo td{color:var(--muted)}
  .tablo tbody tr:hover td,.tablo tbody tr:hover th{background:var(--bg2);color:var(--ink)}
  .tablo caption span{position:sticky;left:0;display:inline-block;max-width:calc(100vw - 2*var(--pad))}
  .tablo.sik td:nth-child(even){padding-right:44px;color:var(--ink);font-weight:600}
  .tablo-not{max-width:72ch;margin-top:20px;color:var(--muted)}
  .kfoto .urg{height:clamp(170px,17vw,250px)}
  .sss{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:0 32px}
  .sss>h2{grid-column:1/5;max-width:12ch;font-size:clamp(30px,3.5vw,52px)}
  .sss>div{grid-column:5/-1}
  .sss h3{padding-top:26px;border-top:1px solid var(--line)}
  .sss h3:first-child{padding-top:0;border-top:0}
  .sss p{max-width:70ch;margin:10px 0 26px;color:var(--muted)}
  .hesap{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px 32px;margin-top:34px}
  .hesap label{display:block;font-weight:600}
  .hesap input,.hesap select{display:block;width:100%;margin-top:8px;padding:13px 12px;border:1px solid #9AA2AA;border-radius:0;background:#fff;color:var(--ink);font:inherit}
  .hesap output{grid-column:1/-1;padding-top:22px;border-top:3px solid #9AA2AA;font:640 clamp(22px,2.2vw,34px)/1.25 var(--disp);letter-spacing:-.012em}
  .hesap output small{display:block;margin-top:8px;color:var(--muted);font:400 17px/1.5 var(--body,inherit);letter-spacing:0}
  @media(max-width:900px){.sss{display:block}.sss>h2{max-width:none;margin-bottom:26px}.hesap{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media(max-width:620px){.kfoto .urg{height:auto}.tablo tbody th,.tablo thead th:first-child{position:sticky;left:0;min-width:96px;max-width:38vw;white-space:normal;background:#fff}.tablo.sik thead th:first-child{position:static}}
  @media(max-width:460px){.hesap{grid-template-columns:minmax(0,1fr)}}
</style>'''


def tablo(baslik, kolon, satirlar, sinif=''):
    """Ölçü tablosu; ilk sütun satır başlığıdır. Boş sütun tabloya alınmaz."""
    dolu = [i for i in range(len(kolon)) if any(str(s[i]) for s in satirlar)]
    bas = ''.join(f'<th scope="col">{kolon[i]}</th>' for i in dolu)
    gov = ''.join('<tr>' + ''.join((f'<th scope="row">{s[i]}</th>' if i == 0 and sinif != 'sik' else f'<td>{s[i]}</td>') for i in dolu) + '</tr>'
                  for s in satirlar)
    return (f'<div class="tablo{" " + sinif if sinif else ""}" tabindex="0" role="region" aria-label="{html.escape(baslik)}"><table><caption><span>{baslik}</span></caption>'
            f'<thead><tr>{bas}</tr></thead><tbody>{gov}</tbody></table></div>')


def bin_nokta(n):
    return f'{n:,}'.replace(',', '.') if n >= 10000 else str(n)


def boy_guc(baslik, ciftler, blok=4, boy='Boy (mm)', guc='Güç (W)'):
    """Uzun boy-güç listesini yan yana bloklara böler: okuması kolay, veri eksiksiz."""
    n = -(-len(ciftler)//blok)
    sat = []
    for r in range(n):
        s = []
        for b in range(blok):
            i = b*n + r
            s += [bin_nokta(ciftler[i][0]), bin_nokta(ciftler[i][1])] if i < len(ciftler) else ['', '']
        sat.append(s)
    return tablo(baslik, [boy, guc]*blok, sat, 'sik')


def raf(items, sutun=3, dil='tr'):
    """Ürün fotoğrafları çelik rafta. items: (görsel, ad, metin, bağlantı ya da None, alt)"""
    g = {2: 6, 3: 4, 4: 3}[sutun]
    out = ['<div class="katgrid rafta kfoto">']
    for img, ad, metin, href, alt in items:
        w, h = olcu(f'assets/img/u-{img}.webp')
        isim = f'<a href="{href}">{ad}</a>' if href else ad
        out.append(f'<article class="katcard g{g}"><div class="urg"><img src="assets/img/u-{img}.webp" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy"></div>'
                   f'<div class="raf" aria-hidden="true"></div><h3>{isim}</h3><p>{metin}</p></article>')
    return '\n'.join(out + ['</div>'])


def sss(sorular, baslik='Sık sorulanlar'):
    ic = '\n'.join(f'<h3>{s}</h3>\n<p>{c}</p>' for s, c in sorular)
    return f'<section class="pad"><div class="wrap sss"><h2>{baslik}</h2><div>\n{ic}\n</div></div></section>'


def duz(t):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()


def sss_ld(sorular):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": duz(s), "acceptedAnswer": {"@type": "Answer", "text": duz(c)}} for s, c in sorular]}


def bolum(ic, sinif=''):
    return f'<section class="pad"><div class="wrap{" " + sinif if sinif else ""}">\n{ic}\n</div></section>'


def basli(h2, p, ic):
    return bolum(f'<div class="sec-head"><h2>{h2}</h2><p>{p}</p></div>\n{ic}')


def liste(maddeler):
    return '<ul>' + ''.join(f'<li>{m}</li>' for m in maddeler) + '</ul>'


def cta(slug, h1, showroom=None, dil='tr'):
    k = slug[:-5]
    if dil == 'en':
        konu = quote('Quote request: ' + h1)
        return (f'<div class="pgcta"><a class="btn" href="mailto:info@isisah.com.tr?subject={konu}">Request a quote</a>'
                f'<a class="btn ghost" href="tel:+902242610527">Call +90 224 261 05 27</a></div>'
                f'<p class="pgcta-mail">or email us: <a href="mailto:info@isisah.com.tr?subject={konu}">info@isisah.com.tr</a></p>')
    s = f'<a class="btn ghost" href="urunler.html#urun={showroom}">3B showroom\'da incele</a>' if showroom else ''
    return (f'<div class="pgcta"><a class="btn" href="teklif.html?konu={k}">Teklif iste</a>{s}<a class="btn ghost" href="tel:+902242610527">Ara</a></div>'
            f'<p class="pgcta-mail">veya e-posta ile yazın: <a href="mailto:info@isisah.com.tr?subject={quote("Teklif Talebi · " + h1)}">info@isisah.com.tr</a></p>')


def yaz(slug, title, desc, h1, lead, giris, govde, sorular, vis, alt, ust, showroom=None, head_extra='', dil='tr', son_adim=''):
    """ust: (ad, dosya) üst kategori. giris: ilk bölümün paragrafları."""
    url = SITE + slug
    p = ''.join(f'<p>{x}</p>' for x in giris)
    body = STIL + bolum(p + cta(slug, h1, showroom, dil), 'prose' + (' en-prose' if dil == 'en' else '')) + '\n' + govde + '\n' + \
        sss(sorular, 'Frequently asked questions' if dil == 'en' else 'Sık sorulanlar') + '\n' + son_adim
    ld = [json.loads(ORG),
          {"@context": "https://schema.org", "@type": "WebPage", "name": h1, "url": url, "description": desc, "inLanguage": dil,
           "dateModified": GUNCEL, "about": {"@type": "Thing", "name": h1},
           "publisher": {"@type": "Organization", "name": "ISIŞAH GROUP", "url": SITE},
           "isPartOf": {"@type": "WebSite", "name": "ISIŞAH GROUP", "url": SITE}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home" if dil == 'en' else "Ana Sayfa", "item": SITE},
              {"@type": "ListItem", "position": 2, "name": ust[0], "item": SITE + ust[1]},
              {"@type": "ListItem", "position": 3, "name": h1, "item": url}]},
          sss_ld(sorular)]
    w, h = olcu(vis)
    v = f'<img src="{vis}" alt="{html.escape(alt)}" loading="eager" width="{w}" height="{h}">'
    s = page(slug, title, desc, '', h1, lead, body, json.dumps(ld, ensure_ascii=False).replace('</', '<\\/'), v,
             og_image=vis, og_w=w, og_h=h, head_extra=head_extra, dil=dil)
    return s, (slug, len(title), len(desc))
