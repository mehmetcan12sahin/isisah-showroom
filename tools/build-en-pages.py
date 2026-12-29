#!/usr/bin/env python3
# İngilizce sayfalar (v1, 1 Ara 2026): railway-heaters.html + electric-heater-manufacturer-turkey.html
# index.html'in stil/header/footer'ından (tools/pagegen.py), menü ve alt bilgi İngilizceye çevrilerek.
#
# KURAL (CC-3, uydurma yok): bu sayfalarda YALNIZ sitede zaten yazan bilgiler var.
#  - railway-heaters.html = demiryolu-isiticilari.html'in sadık çevirisi (spec eklenmedi).
#  - electric-heater-manufacturer-turkey.html = hakkimizda.html, index.html, llms.txt ve kategori
#    sayfalarındaki bilgilerden derlendi (1982, DOSAB, ISO 9001, üç marka, ürün aileleri, ray/savunma
#    referansları, ihracat projeleri, belgeler).
# v1: patronun 9 sorusu (docs/seo-plan-2026-11-28.md) cevaplanınca zenginleştirilecek (malzeme/çap,
#     güç/gerilim aralığı, özel üretim/MOQ, termin, teklif bilgisi, seçim kriteri, referans izni, belgeler, PDF katalog).
# Çalıştır: python3 tools/build-en-pages.py  (repo kökünden veya tools/ içinden)
import re
from pagegen import ROOT, page, ORG, raf_dizi

V1_NOTE = ('<!-- v1 (1 Ara 2026): yalnız sitede yazan bilgiler. Patron 9 soruyu cevaplayınca '
           'zenginleştirilecek (docs/seo-plan-2026-11-28.md). Üretici: tools/build-en-pages.py -->\n')

HREFLANG_RAYLI = ('\n<link rel="alternate" hreflang="tr" href="https://isisah.com.tr/demiryolu-isiticilari.html" />'
                  '\n<link rel="alternate" hreflang="en" href="https://isisah.com.tr/railway-heaters.html" />'
                  '\n<link rel="alternate" hreflang="x-default" href="https://isisah.com.tr/demiryolu-isiticilari.html" />')

# Menü ve alt bilgi etiketleri (yalnız görünen metin; bağlantılar Türkçe sayfalara gider, demiryolu hariç)
NAV_EN = [
    # yeni menü ve alt bilgi etiketleri (cümle düzeni)
    ('Demiryolu ısıtıcıları', 'Railway heaters'),
    ('Savunma sanayi ısıtma', 'Defence heating'),
    ('Beyaz eşya ısıtıcıları', 'Home appliance heaters'),
    ('Ağır sanayi', 'Heavy industry'),
    ('Endüstriyel mutfak', 'Commercial kitchen'),
    ('Vizyon ve misyon', 'Vision and mission'),
    ('Fabrika turu', 'Factory tour'),
    ('Teklif iste', 'Request a quote'),
    ('3B showroom', '3D showroom'),
    ('Sanayi tipi rezistans', 'Industrial heating elements'),
    ('Endüstriyel ısıtma ve klima santrali', 'Duct and AHU heaters'),
    ('Boya kurutma fırını', 'Paint drying unit'),
    ('SALMEX ısı eşanjörü', 'SALMEX heat exchangers'),
    ('Paslanmaz çelik boru', 'Stainless steel tube'),
    ('Rezistans çeşitleri', 'Heating element types'),
    ('Flanşlı ve daldırma rezistans', 'Flanged and immersion heaters'),
    ('Defrost rezistansı', 'Defrost heaters'),
    ('Kanal tipi ısıtıcı', 'Duct heaters'),
    ('Fabrika ısıtıcısı', 'Portable factory heaters'),
    ('Hakkımızda', 'About us'),
    ('Ara', 'Call'),
    ('Ürünler', 'Products'), ('Sektörler', 'Sectors'),
    ('Demiryolu Isıtıcıları', 'Railway Heaters'), ('Savunma Sanayi Isıtma', 'Defence Heating'),
    ('Beyaz Eşya Isıtıcıları', 'Home Appliance Heaters'), ('Ağır Sanayi', 'Heavy Industry'),
    ('Endüstriyel Mutfak', 'Commercial Kitchen'), ('Markalar', 'Brands'), ('Kurumsal', 'Company'),
    ('Hakkımızda', 'About Us'), ('Vizyon &amp; Misyon', 'Vision &amp; Mission'), ('Fabrika Turu', 'Factory Tour'),
    ('İletişim', 'Contact'), ('Teklif Al', 'Get a Quote'), ('Haberler', 'News'), ('3B Showroom', '3D Showroom'),
    ('Sanayi Tipi Rezistans', 'Industrial Heating Elements'),
    ('Endüstriyel Isıtma &amp; Klima Santrali', 'Duct &amp; AHU Heaters'),
    ('Boya Kurutma Fırını', 'Paint Drying Unit'), ('SALMEX Isı Eşanjörü', 'SALMEX Heat Exchangers'),
    ('Paslanmaz Çelik Boru', 'Stainless Steel Tube'), ('Ürün grupları', 'Product groups'),
]

def to_en(html):
    html = html.replace('<html lang="tr">', '<html lang="en">', 1)
    html = html.replace('<meta property="og:locale" content="tr_TR" />',
                        '<meta property="og:locale" content="en_US" />\n<meta property="og:locale:alternate" content="tr_TR" />', 1)
    html = html.replace('>İçeriğe atla<', '>Skip to content<', 1)
    html = html.replace('>Menü<', '>Menu<').replace('>Kapat<', '>Close<').replace('Osmangazi / Bursa, Türkiye', 'Osmangazi / Bursa, Turkey')
    html = html.replace('aria-label="Menü"', 'aria-label="Menu"')
    html = html.replace('aria-label="Ana menü"', 'aria-label="Main menu"').replace('aria-label="Hızlı iletişim"', 'aria-label="Quick contact"')
    html = html.replace('aria-label="Ürün kategorileri"', 'aria-label="Product categories"')
    html = html.replace('aria-label="Kurumsal"', 'aria-label="Company"')
    html = html.replace('Tüm hakları saklıdır.', 'All rights reserved.')
    for tr, en in NAV_EN:
        html = html.replace(f'>{tr}<', f'>{en}<')
    # İngilizce sayfalarda menüdeki demiryolu bağlantısı İngilizce karşılığına gider
    html = html.replace('<a href="demiryolu-isiticilari.html">Railway heaters</a>',
                        '<a href="railway-heaters.html">Railway heaters</a>')
    html = html.replace('<a href="rezistans-cesitleri.html">Heating element types</a>', '<a href="industrial-heating-elements.html">Heating element types</a>')
    # menüdeki dil bağlantısı ters yöne döner: demiryolu kendi Türkçe karşılığına, ötekiler ana sayfaya
    tr_sayfa = 'demiryolu-isiticilari.html' if f'<link rel="canonical" href="{R_URL}"' in html else 'index.html'
    if '<link rel="canonical" href="https://isisah.com.tr/industrial-heating-elements.html"' in html:
        tr_sayfa = 'rezistans-cesitleri.html'
    html, n = re.subn(r'<a href="[^"]+"(?: aria-current="page")? lang="en" hreflang="en">English</a>',
                      f'<a href="{tr_sayfa}" lang="tr" hreflang="tr">Türkçe</a>', html)
    assert n == 1, 'menüde "English" bağlantısı bulunamadı (index.html)'
    # sayaç biçimi Türkçe yerelde kalmasın
    html = html.replace("toLocaleString('tr-TR')", "toLocaleString('en-US')")
    return html.replace('<!doctype html>\n', '<!doctype html>\n' + V1_NOTE, 1)

CSS = ''''''

# Demiryolu ürünlerinin ve marka/ürün ailelerinin görselleri (R_CARDS, M_BRANDS, M_FAMILIES sırasıyla)
R_IMG = ['tren', 'railcar', 'makas', 'personel']
B_IMG = ['proses', 'salmex', 'boru']
F_IMG = ['rezistans', 'izgara', 'beyaz', 'firin', 'kanal', 'tren', 'gemi', 'boykur']

def size_of(rel):
    import subprocess
    try:
        out = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', str(ROOT / rel)],
                             capture_output=True, text=True, timeout=10, check=True).stdout
        return int(re.search(r'pixelWidth:\s*(\d+)', out).group(1)), int(re.search(r'pixelHeight:\s*(\d+)', out).group(1))
    except Exception:
        return None, None

def vis_img(rel, alt, tag):
    w, h = size_of(rel)
    dims = f'width="{w}" height="{h}"' if w else 'width="1200" height="800"'
    return f'<img src="{rel}" alt="{alt}" loading="eager" {dims}>', (w or 1200), (h or 630)

def esc_json(s):
    return s.replace('\\', '\\\\').replace('"', '\\"')

# =====================================================================================
# 1) railway-heaters.html: demiryolu-isiticilari.html'in sadık çevirisi
# =====================================================================================
R_SLUG = 'railway-heaters.html'
R_URL = f'https://isisah.com.tr/{R_SLUG}'
R_TITLE = 'Railway Heaters · Train, Tram and Switch Heaters | ISIŞAH'
R_DESC = ('Railway heaters made in Bursa, Turkey since 1986: rail vehicle, metro and tram, '
          'switch and staff cabin heaters. Shock, vibration and high-voltage tested.')

R_CARDS = [
    ('Railway climate solutions',
     "Serving the railway industry since the late '80s: air-conditioning heaters, passenger/under-seat and driver heaters, "
     'rail and switch heaters. The image shows the vehicle the product is used in, not the heater itself.',
     ['TÜVASAŞ · TÜRASAŞ', 'Metro &amp; Tram', 'High-Voltage Insulation']),
    ('Rail vehicle heater',
     'Stainless heater units for rail vehicles; shock and vibration tested, high-voltage insulation.',
     ['Rail Vehicle', 'Shock &amp; Vibration', 'Stainless']),
    ('Rail &amp; switch heaters',
     'Prevents switches from freezing in snow and low temperatures, helping prevent accidents. 1000 W / 230 V.',
     ['1000W / 230V', 'Switch', 'Anti-Freeze']),
    ('Staff cabin heaters',
     'Finned stainless heater units for rail vehicle staff cabins.',
     ['Finned', 'Stainless', 'TÜVASAŞ']),
]

R_TIMELINE = [
    ('1986', 'TÜVASAŞ TIJ Project:', 'under-window heating units for passenger coaches.'),
    ('1995', 'TÜVASAŞ TVS 2000:', 'under-floor (chassis) heaters.'),
    ('2009-10', 'TÜLOMSAŞ Project:', 'locomotive resistor units.'),
    ('2011-26', 'Switch &amp; Rail Heaters + Staff Heaters:', 'all-stainless staff heating units; thermostatic overheat protection.'),
    ('2014', 'Ankara Metro:', 'seat heaters (750 W / 1300 W, 380 V), HVAC heating elements and a brake pipe project (with Borşah stainless tubes).'),
    ('2015-16', 'Tram Air-Conditioning Heater · TÜVASAŞ DMU · Istanbul Transport Modernisation · YZK 850 IBB:', 'high-speed train passenger heaters, high-voltage withstand.'),
    ('2016-17', 'E-14000 / Istanbul Transport:', 'train air-conditioning heaters (M1 line).'),
    ('2018', 'Samsun Project:', 'rail and switch heaters.'),
    ('2018-19', 'Durmazlar Alibeyköy:', 'under-seat heaters (Eminönü-Alibeyköy line) and <b>Yazkar</b> air-conditioning coil heater.'),
    ('2018-21', 'Izmir Tram Project:', 'air-conditioning resistor units.'),
    ('2019-23', 'MERAK Brussels project (export):', 'fan heater units.'),
    ('2020', 'TÜLOMSAŞ &amp; TÜVASAŞ:', 'coach kitchen heating plates (AC-DC), kOhm resistors, rod heaters.'),
    ('2021-26', 'Romania Project:', 'electric heaters built for the seat layout of Bucharest trams.'),
    ('2022-26', 'Kayseri 5 UT:', 'built by Bozankaya; heaters for the Prague, Belgrade and Kayseri lines.'),
    ('2023-26', 'TÜRASAŞ EMU 225:', 'passenger, vestibule and driver heaters.'),
    ('2025-26', 'Istanbul Metro:', 'air-conditioning and under-seat heaters.'),
    ('2026', 'Samsun Project:', 'electric heaters built for the tram seat layout.'),
    ('', 'Airport Train Project:', 'rail vehicle heater units.'),
]

R_TESTS = ['Power test and insulation resistance test',
           'High-voltage leakage current (dielectric) test',
           'Shock and vibration tests (to railway standards); fire resistance',
           'Dimensional checks, pull test, earthing resistance',
           'Surface/heater temperature and IP rating tests; fan noise level (decibel) measurement']
R_MATS = ['Corrosion-resistant AISI 304 / AISI 316 sheet parts',
          'Heat-resistant, glass-fibre insulated, flame-retardant 3GKW / 4GKW cables',
          'EBM fans',
          'Vibration-resistant, non-loosening fasteners',
          'Two-stage thermostat protection on every unit']

def railway():
    subj = 'Quote%20request%3A%20Railway%20Heaters'
    rows = '\n'.join(f'      <div class="row"><span class="yr">{y}</span><span class="tx"><b>{b}</b> {t}</span></div>'
                     for y, b, t in R_TIMELINE)
    body = f'''
{CSS}
<section class="pad en-top">
  <div class="wrap prose en-prose">
    <p>Supplying the railway industry since the late 1980s: rail vehicle heaters for TÜVASAŞ and TÜLOMSAŞ (today TÜRASAŞ), metro/tram air-conditioning heaters, anti-freeze rail &amp; switch heaters and staff cabin heaters. Products are shock/vibration tested and have high-voltage insulation.</p>
    <div class="pgcta">
      <a class="btn" href="mailto:info@isisah.com.tr?subject={subj}">Request a quote</a>
      <a class="btn ghost" href="urunler.html#hol=isisah_rayli">View in the 3D showroom</a>
      <a class="btn ghost" href="tel:+902242610527">Call</a>
    </div>
    <p class="pgcta-mail">or email us: <a href="mailto:info@isisah.com.tr?subject={subj}">info@isisah.com.tr</a> · <a href="demiryolu-isiticilari.html" hreflang="tr" lang="tr">Türkçe</a></p>
  </div>
</section>
<section class="pad en-flat">
  <div class="wrap">
    <div class="sec-head"><h2>Product range</h2><p>{len(R_CARDS)} products. For full technical details and the 3D view, go to the showroom.</p></div>
    {raf_dizi([(i, h, p, c, 'urunler.html#urun=' + i, '') for i, (h, p, c) in zip(R_IMG, R_CARDS)], 'en')}
  </div>
</section>
<section class="pad en-flat">
  <div class="wrap">
    <div class="sec-head"><h2>Project history</h2><p>Our railway projects from 1986 to today.</p></div>
    <div class="railtime">
{rows}
    </div>
    <div class="railcols">
      <div class="railbox">
        <h3>Standard tests</h3>
        <ul>{''.join(f'<li>{x}</li>' for x in R_TESTS)}</ul>
      </div>
      <div class="railbox">
        <h3>Material selection</h3>
        <ul>{''.join(f'<li>{x}</li>' for x in R_MATS)}</ul>
      </div>
    </div>
  </div>
</section>
<section class="pad en-flat">
  <div class="wrap">
    <div class="pgcta">
      <a class="btn ghost sc" href="electric-heater-manufacturer-turkey.html">ISIŞAH GROUP, heater manufacturer in Turkey</a>
      <a class="btn ghost" href="index.html#iletisim">Contact</a>
    </div>
  </div>
</section>
'''
    items = ','.join(
        f'{{"@type":"Product","position":{i+1},"name":"{esc_json(re.sub("&amp;","&",h))}","description":"{esc_json(p)}","brand":{{"@type":"Brand","name":"ISIŞAH ENDÜSTRİYEL"}}}}'
        for i, (h, p, _) in enumerate(R_CARDS))
    ld = ('[{"@context":"https://schema.org","@type":"CollectionPage","name":"Railway Heaters","inLanguage":"en","url":"' + R_URL +
          '","description":"' + esc_json(R_DESC) + '","isPartOf":{"@type":"WebSite","name":"ISIŞAH GROUP","url":"https://isisah.com.tr/"},'
          '"mainEntity":{"@type":"ItemList","itemListElement":[' + items + ']}},'
          '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
          '{"@type":"ListItem","position":1,"name":"Home","item":"https://isisah.com.tr/"},'
          '{"@type":"ListItem","position":2,"name":"Heater manufacturer in Turkey","item":"https://isisah.com.tr/electric-heater-manufacturer-turkey.html"},'
          '{"@type":"ListItem","position":3,"name":"Railway Heaters","item":"' + R_URL + '"}]}]')
    vis, w, h = vis_img('assets/products/tren.webp', 'Railway climate solution, ISIŞAH', 'ISIŞAH ENDÜSTRİYEL')
    html = page(R_SLUG, R_TITLE, R_DESC, 'ISIŞAH · RAILWAY', 'Railway Heaters',
                "Serving rail systems since the late '80s: vehicle, switch and staff cabin heaters.",
                body, ld, vis, og_image='assets/products/tren.webp', og_w=w, og_h=h, head_extra=HREFLANG_RAYLI, dil='en')
    (ROOT / R_SLUG).write_text(to_en(html), encoding='utf-8')
    return R_SLUG, len(R_TITLE), len(R_DESC)

# =====================================================================================
# 2) electric-heater-manufacturer-turkey.html: sitedeki gerçeklerden derleme
# =====================================================================================
M_SLUG = 'electric-heater-manufacturer-turkey.html'
M_URL = f'https://isisah.com.tr/{M_SLUG}'
M_TITLE = 'Electric Heater Manufacturer in Turkey since 1982 | ISIŞAH'
M_DESC = ('ISIŞAH GROUP makes industrial electric heaters, heat exchangers and stainless tubes in '
          'Bursa, Turkey since 1982. ISO 9001:2015 and CE.')

M_BRANDS = [
    ('ISIŞAH ENDÜSTRİYEL', 'Industrial heating elements and heating systems: flanged, immersion and tubular heaters, process heater units, industrial ovens, duct and mobile heaters, and engineering projects.',
     ['Heating Elements', 'Heating Systems', 'Engineering']),
    ('SALMEX', 'Condensing, electric and conventional heat exchangers for combi boilers and boilers. Stainless coil, helical and finned exchanger families, made on a robotic production line in DOSAB.',
     ['Heat Exchangers', 'Combi &amp; Boiler', 'Robotic Line']),
    ('BORŞAH BORU', 'Welded stainless steel tube, Ø6-42 mm, 0.35-2 mm wall thickness, roll formed and TIG welded under argon/hydrogen shielding gas. Also annealed and coiled (100-400 m coils), and oval profiles.',
     ['Stainless Tube', 'Ø6-42 mm', 'TIG Welded']),
]

M_FAMILIES = [
    ('Industrial heating elements', 'Flanged, immersion, tubular and process heaters, including custom flange heaters.', 'industrial-heating-elements.html'),
    ('Commercial kitchen', 'Heaters for convection ovens, fryers, dishwashers and pasta cookers.', 'endustriyel-mutfak-isiticilari.html'),
    ('Home appliances', 'Dryer, defrost, spiral hob, disc and oven heaters; dryer heaters for Arçelik and Vestel.', 'beyaz-esya-isiticilari.html'),
    ('Heavy industry', 'Heat treatment ovens with control panels, portable fan heaters (Uğur Böceği series), flanged process heater units.', 'agir-sanayi-isiticilari.html'),
    ('HVAC', 'Finned duct heaters, fan-coil heaters, air handling unit (AHU) heaters and cylindrical duct fan heaters.', 'endustriyel-isitma-klima-santrali.html'),
    ('Railway', 'Rail vehicle, metro and tram air-conditioning, rail switch and staff cabin heaters, since 1986.', 'railway-heaters.html'),
    ('Defence', 'Blast heaters, baseboard convector heaters and NBC-compatible AHU integration for naval platforms.', 'savunma-sanayi-isitma-sistemleri.html'),
    ('Automotive', 'BOYKUR: infrared, computer-controlled mobile car paint drying unit, developed with Tofaş R&amp;D.', 'boya-kurutma-firini.html'),
]

EN_SAYFA = ('railway-heaters.html', 'industrial-heating-elements.html')

M_REFS = ('TÜVASAŞ · TÜLOMSAŞ · TÜRASAŞ · Durmazlar · Bozankaya · MERAK · Safkar · Yazkar · Elite KL · Eltesan · '
          'CSR MNG · Air Trade Centre · Heinen &amp; Hopman · Hispacold · Alfa Laval · Bronswerk · Erdemir · Eti Maden · '
          'Componenta · Mimsan Grup · Akkim · Elsitel · Alp Enerji · Calorflex · Revenga · Trakya Cam · TPI')

M_MILESTONES = [
    ('1982', 'Founded to manufacture industrial heating elements.'),
    ('1986', 'First railway project: heating units for TÜVASAŞ passenger coaches.'),
    ('1995', 'Integrated plant; series production for household electrical appliances.'),
    ('2003', 'Separate plant for custom industrial production.'),
    ('2004', 'ISO 9001 quality management certificate (today TS EN ISO 9001:2015).'),
    ('2011', 'Restructured under the ISIŞAH GROUP umbrella with three brands.'),
    ('2026', 'SALMEX robotic heat exchanger line in operation in DOSAB.'),
]

M_CERTS = ['TS EN ISO 9001:2015 quality management system (ISO 9001 certified since 2004)',
           'CE: European Union conformity; EN 60204-1 conformity',
           'RoHS compliant materials']

def manufacturer():
    subj = 'Quote%20request%20from%20isisah.com.tr'
    brands = raf_dizi([(i, h, p, c, None, '') for i, (h, p, c) in zip(B_IMG, M_BRANDS)], 'en')
    fams = raf_dizi([(i, h, p, None, None, f'<p><a href="{u}"' + ('' if u in EN_SAYFA else ' hreflang="tr"') +
                      f'>{"Details" if u in EN_SAYFA else "Details (in Turkish)"}</a></p>')
                     for i, (h, p, u) in zip(F_IMG, M_FAMILIES)], 'en')
    miles = '\n'.join(f'      <div class="row"><span class="yr">{y}</span><span class="tx">{t}</span></div>' for y, t in M_MILESTONES)
    body = f'''
{CSS}
<section class="pad en-top">
  <div class="wrap prose en-prose">
    <p>ISIŞAH GROUP is a heating technology manufacturer founded in Bursa, Turkey in 1982. It produces under three brands at its plants in Bursa DOSAB (Demirtaş Organised Industrial Zone): ISIŞAH ENDÜSTRİYEL (industrial heating elements and heating systems), SALMEX (heat exchangers for combi boilers and boilers) and BORŞAH BORU (welded stainless steel tube). Production runs under the ISO 9001:2015 quality management system, with manufacturing in Turkey.</p>
    <p>From stainless steel tube to industrial heating elements, from condensing heat exchangers to car paint drying systems, the group covers the chain from raw tube to finished heating system under one roof.</p>
    <div class="pgcta">
      <a class="btn" href="mailto:info@isisah.com.tr?subject={subj}">Request a quote</a>
      <a class="btn ghost" href="tel:+902242610527">Call +90 224 261 05 27</a>
      <a class="btn ghost" href="urunler.html">3D showroom</a>
    </div>
    <p class="pgcta-mail">or email us: <a href="mailto:info@isisah.com.tr?subject={subj}">info@isisah.com.tr</a></p>
  </div>
</section>
<section class="pad en-flat">
  <div class="wrap">
    <div class="sec-head"><h2>Brands</h2></div>
    {brands}
  </div>
</section>
<section class="pad en-flat">
  <div class="wrap">
    <div class="sec-head"><h2>Product families</h2><p>Eight ISIŞAH ENDÜSTRİYEL ranges, from the kitchen to defence.</p></div>
    {fams}
  </div>
</section>
<section class="pad en-flat">
  <div class="wrap prose en-prose">
    <h2>Rail and defence references</h2>
    <p>Since the late 1980s ISIŞAH ENDÜSTRİYEL has made air-conditioning heaters, staff and passenger seat heaters, under-window (TIJ) units, chassis heaters and rail &amp; switch heaters for the railway industry in Turkey and abroad. Since 1986, heaters made for companies such as TÜVASAŞ, TÜLOMSAŞ (today TÜRASAŞ) and Bozankaya have passed shock and vibration tests to high-speed train standards.</p>
    <p>For defence, ISIŞAH supplies heating and climate solutions for naval platforms, including TCG Anadolu (L400) amphibious assault ships and MİLGEM class vessels: fan blast heaters, NBC-compatible air handling unit integration and naval baseboard convector heaters.</p>
    <p>Selected references: {M_REFS}.</p>
    <div class="pgcta"><a class="btn ghost sc" href="railway-heaters.html">Railway project history</a></div>
  </div>
</section>
<section class="pad en-flat">
  <div class="wrap prose en-prose">
    <h2>Rail projects</h2>
    <p>ISIŞAH supplies the railway industry in Turkey and abroad. The MERAK Brussels project (2019-23) was an export delivery of fan heater units. Other rail projects include electric heaters built for the seat layout of Bucharest trams in Romania (2021-26) and heaters for the Kayseri 5 UT vehicles built by Bozankaya for the Prague, Belgrade and Kayseri lines (2022-26).</p>
    <p>Products carry CE conformity (EN 60204-1).</p>
  </div>
</section>
<section class="pad en-flat">
  <div class="wrap">
    <div class="sec-head"><h2>Milestones</h2><p>From 1982 to today.</p></div>
    <div class="railtime">
{miles}
    </div>
    <div class="railcols">
      <div class="railbox">
        <h3>Certificates</h3>
        <ul>{''.join(f'<li>{x}</li>' for x in M_CERTS)}</ul>
      </div>
      <div class="railbox">
        <h3>Contact</h3>
        <ul>
          <li>DOSAB Ali Osman Sönmez Cad. No:11, 16369 Osmangazi / Bursa, Türkiye</li>
          <li>Phone: <a href="tel:+902242610527">+90 224 261 05 27</a></li>
          <li>Email: <a href="mailto:info@isisah.com.tr?subject={subj}">info@isisah.com.tr</a></li>
        </ul>
      </div>
    </div>
  </div>
</section>
'''
    ld = ('[' + ORG + ',{"@context":"https://schema.org","@type":"WebPage","name":"Electric heater manufacturer in Turkey","inLanguage":"en","url":"' + M_URL +
          '","description":"' + esc_json(M_DESC) + '","about":{"@type":"Organization","name":"ISIŞAH GROUP","url":"https://isisah.com.tr/"},'
          '"isPartOf":{"@type":"WebSite","name":"ISIŞAH GROUP","url":"https://isisah.com.tr/"}},'
          '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
          '{"@type":"ListItem","position":1,"name":"Home","item":"https://isisah.com.tr/"},'
          '{"@type":"ListItem","position":2,"name":"Heater manufacturer in Turkey","item":"' + M_URL + '"}]}]')
    vis, w, h = vis_img('assets/img/fabrika-genel.webp', 'ISIŞAH GROUP plant, DOSAB Bursa', 'ISIŞAH GROUP')
    html = page(M_SLUG, M_TITLE, M_DESC, 'ISIŞAH GROUP · Bursa, Turkey · since 1982',
                'Electric heater manufacturer in Turkey',
                'Industrial heating elements, heat exchangers and stainless steel tube from one group, made in Bursa since 1982.',
                body, ld, vis, og_image='assets/img/fabrika-genel.webp', og_w=w, og_h=h,
                head_extra='\n<link rel="alternate" hreflang="tr" href="https://isisah.com.tr/" />\n<link rel="alternate" hreflang="en" href="' + M_URL + '" />\n<link rel="alternate" hreflang="x-default" href="https://isisah.com.tr/" />', dil='en')
    (ROOT / M_SLUG).write_text(to_en(html), encoding='utf-8')
    return M_SLUG, len(M_TITLE), len(M_DESC)

if __name__ == '__main__':
    for slug, t, d in (railway(), manufacturer()):
        print(f'{slug}: title={t}kr desc={d}kr' + ('  !! title uzun' if t > 60 else '') + ('  !! desc uzun' if d > 155 else ''))
