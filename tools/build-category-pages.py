#!/usr/bin/env python3
# 10 kategori (gam) sayfası + 3 marka hub sayfası — index.html'in stil/header/footer'ından (tools/pagegen.py).
# İçerik TEK KAYNAK assets/data/products.json'dan gelir (fabrikasyon yok; bkz. tools/build-products.py,
# .claude/skills/isisah-urun-ekle/SKILL.md). Ürün metni değişince önce products.json'u güncelleyip
# build-products.py'yi, ardından bu scripti çalıştırın. Kategori/hub başlıkları, girişleri ve her
# sayfanın hangi ürün anahtarlarını (keys) içerdiği hâlâ bu dosyada elle tanımlanır.
# Çalıştır: python3 tools/build-category-pages.py  (repo kökünden veya tools/ içinden)
import json, pathlib, re, subprocess
from urllib.parse import quote
from pagegen import ROOT, page, ORG, cumle, etiketler, raf_dizi
from katalog import OLCU, STIL, tablo, raf, sss, sss_ld, bolum, basli

def img_size(rel_path):
    """Görselin GERÇEK piksel boyutu (macOS 'sips' ile, yeni bağımlılık eklemeden).
    Okunamazsa (None, None) döner · çağıran taraf bu durumda eski 1200x800/1200x630
    varsayılanına düşer; ASLA sahte/tahmini boyut iddia ETME (G2 kuralı)."""
    try:
        out = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', str(ROOT / rel_path)],
                              capture_output=True, text=True, timeout=10, check=True).stdout
        w = re.search(r'pixelWidth:\s*(\d+)', out)
        h = re.search(r'pixelHeight:\s*(\d+)', out)
        if w and h:
            return int(w.group(1)), int(h.group(1))
    except Exception:
        pass
    return None, None

# ---------------- ürün verisi: TEK KAYNAK assets/data/products.json (fabrikasyon yok) ----------------
_PRODUCTS_PATH = ROOT / 'assets/data/products.json'
_products = json.loads(_PRODUCTS_PATH.read_text(encoding='utf-8'))['products']
if len(_products) < 30:
    raise SystemExit(f'HATA: {_PRODUCTS_PATH} beklenenden az ürün içeriyor ({len(_products)}).')


def _by_brand(brand):
    return {p['img']: (p['h'], p['p'], p['chips']) for p in _products if p['brand'] == brand}


ISISAH = _by_brand('isisah')
SALMEX = _by_brand('salmex')
BORSAH = _by_brand('borsah')

def sade(t):
    return t.replace('iklimlendirme çözümleri.', 'iklimlendirme sistemleri.').replace('iklimlendirme çözümleri', 'iklimlendirme')

def cards(src, keys, vis_img=''):
    """Ürünler çelik rafta; ada tıklayınca showroom o ürünü açar. Girişteki ürün hemen altta yinelenmesin diye
    ilk sıranın sonuna alınır. Tek ürünlü sayfada (BOYKUR) görsel zaten girişte: düz satır kalır."""
    if len(keys) == 1:
        h, p, chips = src[keys[0]]
        return f'<div class="katgrid"><article class="katcard"><h3>{cumle(h)}</h3><p>{p}</p><div class="chips">{etiketler(chips)}</div></article></div>'
    keys = list(keys)
    if f'/{keys[0]}.webp' in vis_img:
        n = 3 if len(keys) in (3, 9) else 2
        keys = keys[1:n] + keys[:1] + keys[n:]
    return raf_dizi([(k, sade(cumle(src[k][0])), sade(src[k][1]), src[k][2], f'urunler.html#urun={k}', '') for k in keys])

def breadcrumb_ld(name, url):
    return ('{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
            '{"@type":"ListItem","position":1,"name":"Ana Sayfa","item":"https://isisah.com.tr/"},'
            '{"@type":"ListItem","position":2,"name":"Ürünler","item":"https://isisah.com.tr/showroom/urunler.html"},'
            f'{{"@type":"ListItem","position":3,"name":"{name}","item":"{url}"}}]}}')

def collection_ld(name, url, desc, items, brandname):
    # brandname: sayfanın gerçek marka hub'ı (ISIŞAH ENDÜSTRİYEL / SALMEX / BORŞAH BORU) —
    # urunler.html'in kendi JSON-LD ItemList'indeki marka adlarıyla birebir (fabrikasyon yok, F1 düzeltmesi).
    li = ','.join(f'{{"@type":"Product","position":{i+1},"name":"{h}","description":"{p}","brand":{{"@type":"Brand","name":"{brandname}"}}}}' for i,(h,p,_) in enumerate(items))
    return ('{"@context":"https://schema.org","@type":"CollectionPage","name":"'+name+'","url":"'+url+'","description":"'+desc+'",'
            '"isPartOf":{"@type":"WebSite","name":"ISIŞAH GROUP","url":"https://isisah.com.tr/"},'
            '"mainEntity":{"@type":"ItemList","itemListElement":['+li+']}}')


def cat_body(h1, slug_noext, holkey, brandhub, brandhubname, intro_p, src, keys,
             secim_kriterleri=None, teklif_bilgileri=None, extra_body='', after_intro='', vis_img=''):
    # after_intro: giriş/CTA bölümünden hemen sonra gelen özel blok (ör. SALMEX patlatma).
    # secim_kriterleri / teklif_bilgileri: veri yok (CC-3) — hiçbir çağrı bunları şu an geçmiyor.
    # Şirketten gerçek "nasıl seçilir" kriterleri / teklif için istenen bilgi listesi gelmeden
    # buraya fabrikasyon madde EKLENMEMELİ; parametreler sadece veri gelince render edilsin diye var.
    h1_plain = h1.replace('<br>', ' ')
    mail_subject = quote(f'Teklif Talebi · {h1_plain}')
    extra = ''
    if secim_kriterleri:
        lis = ''.join(f'<li>{x}</li>' for x in secim_kriterleri)
        extra += f'''
<section class="pad">
  <div class="wrap prose">
    <h2>Nasıl seçilir?</h2>
    <ul>{lis}</ul>
  </div>
</section>'''
    if teklif_bilgileri:
        lis = ''.join(f'<li>{x}</li>' for x in teklif_bilgileri)
        extra += f'''
<section class="pad">
  <div class="wrap prose">
    <h2>Teklif için gerekli bilgiler</h2>
    <ul>{lis}</ul>
  </div>
</section>'''
    return f'''
<section class="pad">
  <div class="wrap prose">
    <p>{intro_p}</p>
    <div class="pgcta">
      <a class="btn" href="teklif.html?konu={slug_noext}">Teklif iste</a>
      <a class="btn ghost" href="urunler.html#hol={holkey}">3B showroom'da incele</a>
      <a class="btn ghost" href="tel:+902242610527">Ara</a>
    </div>
    <p class="pgcta-mail">veya e-posta ile yazın: <a href="mailto:info@isisah.com.tr?subject={mail_subject}">info@isisah.com.tr</a></p>
  </div>
</section>
{after_intro}
<section class="pad">
  <div class="wrap">
    <div class="sec-head"><h2>Ürün gamı</h2><p>{len(keys)} ürün. Teknik detay ve 3B görünüm showroom'da.</p></div>
    {cards(src, keys, vis_img)}
  </div>
</section>
{extra}{extra_body}
<section class="pad">
  <div class="wrap">
    <div class="pgcta">
      <a class="btn ghost sc" href="{brandhub}">{brandhubname} markasının tamamı</a>
      <a class="btn ghost" href="hakkimizda.html">Hakkımızda</a>
      <a class="btn ghost" href="index.html#iletisim">İletişim</a>
    </div>
  </div>
</section>
'''

def build_cat(slug, holkey, title, desc, kick, h1, lead, intro_p, src, keys, brandhub, brandhubname, vis_img, vis_alt,
              secim_kriterleri=None, teklif_bilgileri=None, extra_body='', head_extra='',
              after_intro='', og_image=None):
    url = f'https://isisah.com.tr/{slug}'
    slug_noext = slug[:-5] if slug.endswith('.html') else slug
    items = [src[k] for k in keys]
    h1_plain = h1.replace('<br>',' ')
    ld = '[' + collection_ld(h1_plain, url, desc, items, brandhubname) + ',' + breadcrumb_ld(h1_plain, url) + ']'
    body = cat_body(h1, slug_noext, holkey, brandhub, brandhubname, intro_p, src, keys,
                     secim_kriterleri, teklif_bilgileri, extra_body, after_intro, vis_img)
    w, h = img_size(vis_img)  # gerçek piksel boyutu (sips) — okunamazsa eski 1200x800 varsayılanına düş
    dims = f'width="{w}" height="{h}"' if w and h else 'width="1200" height="800"'
    vis = f'<img src="{vis_img}" alt="{vis_alt}" loading="eager" {dims}>'
    og_src = og_image or vis_img
    ow, oh = img_size(og_src)
    og_w, og_h = (ow, oh) if ow and oh else (1200, 630)
    (ROOT/slug).write_text(page(slug, title, desc, kick, h1, lead, body, ld, vis,
                                 og_image=og_src, og_w=og_w, og_h=og_h, head_extra=head_extra), encoding='utf-8')
    return len(title), len(desc)

# Marka sayfasındaki sektör kartlarının görselleri
HUB = {'sanayi-tipi-rezistans.html': 'rezistans', 'endustriyel-mutfak-isiticilari.html': 'izgara', 'beyaz-esya-isiticilari.html': 'beyaz',
       'agir-sanayi-isiticilari.html': 'firin', 'endustriyel-isitma-klima-santrali.html': 'kanal', 'demiryolu-isiticilari.html': 'tren',
       'savunma-sanayi-isitma-sistemleri.html': 'gemi', 'boya-kurutma-firini.html': 'boykur'}

def build_hub(slug, title, desc, kick, h1, lead, intro_p, spokes, doorkey, logo, vis_img, vis_alt):
    url = f'https://isisah.com.tr/{slug}'
    slug_noext = slug[:-5] if slug.endswith('.html') else slug
    mail_subject = quote(f'Teklif Talebi · {h1}')
    cardsHtml = raf_dizi([(HUB[s[0]], cumle(s[1]), s[2] + '.', None, s[0], '') for s in spokes])
    body = f'''
<section class="pad">
  <div class="wrap prose">
    <p>{intro_p}</p>
    <div class="pgcta">
      <a class="btn" href="teklif.html?konu={slug_noext}">Teklif iste</a>
      <a class="btn ghost sc" href="urunler.html#marka={doorkey}">3B showroom'da marka kapısını aç</a>
      <a class="btn ghost" href="tel:+902242610527">Ara</a>
    </div>
    <p class="pgcta-mail">veya e-posta ile yazın: <a href="mailto:info@isisah.com.tr?subject={mail_subject}">info@isisah.com.tr</a></p>
  </div>
</section>
<section class="pad">
  <div class="wrap">
    <div class="sec-head"><h2>Ürün gamları</h2><p>Kategoriye göre incele, showroom'da 3B gör.</p></div>
    {cardsHtml}
  </div>
</section>
{E_HUB}
<section class="pad">
  <div class="wrap">
    <div class="pgcta">
      <a class="btn ghost" href="hakkimizda.html">Hakkımızda</a>
      <a class="btn ghost" href="vizyon-misyon.html">Vizyon ve misyon</a>
      <a class="btn ghost" href="index.html#iletisim">İletişim</a>
    </div>
  </div>
</section>
'''
    ld = '[' + ('{"@context":"https://schema.org","@type":"CollectionPage","name":"'+h1+'","url":"'+url+'","description":"'+desc+'",'
          '"isPartOf":{"@type":"WebSite","name":"ISIŞAH GROUP","url":"https://isisah.com.tr/"}}') + ',' + breadcrumb_ld(h1, url) + ']'
    w, h = img_size(vis_img)  # gerçek piksel boyutu (sips) — okunamazsa eski 1200x800 varsayılanına düş
    dims = f'width="{w}" height="{h}"' if w and h else 'width="1200" height="800"'
    vis = f'<img src="{vis_img}" alt="{vis_alt}" loading="eager" {dims}>'
    og_w, og_h = (w, h) if w and h else (1200, 630)
    (ROOT/slug).write_text(page(slug, title, desc, kick, h1, lead, body, ld, vis,
                                 og_image='assets/img/fabrika-genel.webp', og_w=1400, og_h=788), encoding='utf-8')
    return len(title), len(desc)

# G4: index.html'in eski #demiryolu bölümünden VERBATİM taşınan zaman çizelgesi + test/malzeme kutuları
# (kaynak: git show HEAD:index.html, eski #demiryolu satır ~741-783). Metin harfiyen aynı, olgular değişmedi.
# "Referanslar" listesi (railrefs) buraya taşınMADI — H tarafından zaten #kurumsal'a "Referanslarımızdan"
# olarak taşındı; burada tekrarlanırsa aynı liste iki yerde mükerrer olur.
DEMIRYOLU_EXTRA = '''
<section class="pad">
  <div class="wrap">
    <div class="sec-head"><h2>Proje geçmişi</h2><p>1986'dan bugüne demiryolu projelerimiz.</p></div>
    <div class="railtime">
      <div class="row"><span class="yr">1986</span><span class="tx"><b>TÜVASAŞ TIJ Projesi:</b> yolcu vagonları pencere altı ısıtma üniteleri.</span></div>
      <div class="row"><span class="yr">1995</span><span class="tx"><b>TÜVASAŞ TVS 2000:</b> vagon altı (şasi) ısıtıcılar.</span></div>
      <div class="row"><span class="yr">2009-10</span><span class="tx"><b>TÜLOMSAŞ Projesi:</b> lokomotif rezistans üniteleri.</span></div>
      <div class="row"><span class="yr">2011-26</span><span class="tx"><b>Makas & Ray Isıtıcıları + Personel Isıtıcıları:</b> tamamı paslanmaz personel ısıtma üniteleri; termostatik aşırı ısınma emniyeti.</span></div>
      <div class="row"><span class="yr">2014</span><span class="tx"><b>Ankara Metro:</b> koltuk ısıtıcıları (750 W / 1300 W · 380 V), HVAC ısıtma elemanları ve fren borusu projesi (Borşah paslanmaz borularıyla).</span></div>
      <div class="row"><span class="yr">2015-16</span><span class="tx"><b>Tramvay Klima Isıtıcısı · TÜVASAŞ DMU · İstanbul Ulaşım Modernizasyon · YZK 850 İBB:</b> yüksek hızlı tren yolcu ısıtıcıları, yüksek gerilim dayanımı.</span></div>
      <div class="row"><span class="yr">2016-17</span><span class="tx"><b>E-14000 / İstanbul Ulaşım:</b> tren klima ısıtıcıları (M1 hattı).</span></div>
      <div class="row"><span class="yr">2018</span><span class="tx"><b>Samsun Projesi:</b> ray ve makas ısıtıcıları.</span></div>
      <div class="row"><span class="yr">2018-19</span><span class="tx"><b>Durmazlar Alibeyköy:</b> koltuk altı ısıtıcılar (Eminönü-Alibeyköy hattı) ve <b>Yazkar</b> klima batarya ısıtıcısı.</span></div>
      <div class="row"><span class="yr">2018-21</span><span class="tx"><b>İzmir Tramvay Projesi:</b> klima rezistans üniteleri.</span></div>
      <div class="row"><span class="yr">2019-23</span><span class="tx"><b>MERAK Brüksel Projesi:</b> ihracat: fanlı ısıtma üniteleri.</span></div>
      <div class="row"><span class="yr">2020</span><span class="tx"><b>TÜLOMSAŞ & TÜVASAŞ:</b> vagon mutfağı ısıtma plakaları (AC-DC), kOhm dirençler, çubuk rezistanslar.</span></div>
      <div class="row"><span class="yr">2021-26</span><span class="tx"><b>Romanya Projesi:</b> Bükreş tramvayları için koltuk düzenine özel elektrikli ısıtıcılar.</span></div>
      <div class="row"><span class="yr">2022-26</span><span class="tx"><b>Kayseri 5 UT:</b> Bozankaya üretimi; Prag-Belgrad-Kayseri hatları için ısıtıcılar.</span></div>
      <div class="row"><span class="yr">2023-26</span><span class="tx"><b>TÜRASAŞ EMU 225:</b> yolcu, vestibül ve makinist ısıtıcıları.</span></div>
      <div class="row"><span class="yr">2025-26</span><span class="tx"><b>İstanbul Metro:</b> klima ve koltuk altı ısıtıcıları.</span></div>
      <div class="row"><span class="yr">2026</span><span class="tx"><b>Samsun Projesi:</b> tramvay koltuk düzenine özel elektrikli ısıtıcılar.</span></div>
      <div class="row"><span class="yr"></span><span class="tx"><b>Havalimanı Treni Projesi:</b> raylı araç ısıtıcı üniteleri.</span></div>
    </div>

    <div class="railcols">
      <div class="railbox">
        <h3>Standart testler</h3>
        <ul>
          <li>Güç testi ve izolasyon direnci testi</li>
          <li>Yüksek gerilimde kaçak akım (dielektrik) testi</li>
          <li>Şok ve vibrasyon testleri (demiryolu standartlarına uygun); yangına dayanım</li>
          <li>Boyut kontrolleri, çekme testi, topraklama direnci</li>
          <li>Yüzey/ısıtıcı sıcaklık ve IP seviye testleri; fan gürültü seviyesi (desibel) ölçümü</li>
        </ul>
      </div>
      <div class="railbox">
        <h3>Malzeme seçimi</h3>
        <ul>
          <li>Korozyona dayanıklı AISI 304 / AISI 316 sac parçalar</li>
          <li>Isıya dayanıklı cam elyaf izoleli, alev geciktirici 3GKW / 4GKW kablolar</li>
          <li>EBM fanlar</li>
          <li>Titreşime dayanıklı, çözülmez bağlantı ekipmanları</li>
          <li>Her ünitede çift kademeli termostat koruması</li>
        </ul>
      </div>
    </div>
  </div>
</section>
'''

# İngilizce karşılık (tools/build-en-pages.py): hreflang çifti iki sayfada da aynı olmalı.
HREFLANG_RAYLI = ('\n<link rel="alternate" hreflang="tr" href="https://isisah.com.tr/demiryolu-isiticilari.html" />'
                  '\n<link rel="alternate" hreflang="en" href="https://isisah.com.tr/railway-heaters.html" />'
                  '\n<link rel="alternate" hreflang="x-default" href="https://isisah.com.tr/demiryolu-isiticilari.html" />')

# ---------------- katalog ölçüleri ve soru-cevap (kaynak: basılı katalog, assets/data/katalog-olculer.json) ----------------
def ekle(bolumler, sorular=None):
    """extra_body + head_extra: ölçü tabloları, soru-cevap ve FAQPage kimliği."""
    ic = '\n'.join(bolumler) + ('\n' + sss(sorular) if sorular else '')
    ic = ic.replace('<section class="pad"><div', '<section class="pad">' + STIL + '<div', 1)
    ld = ('\n<script type="application/ld+json">' + json.dumps(sss_ld(sorular), ensure_ascii=False).replace('</', '<\\/') + '</script>') if sorular else ''
    return {'extra_body': ic, 'head_extra': ld}


def olcu_sayfalari(baslik, p, kartlar):
    return basli(baslik, p, raf(kartlar, 4 if len(kartlar) == 4 else 3))


K_DEF = ('defrost', 'Defrost rezistansı', 'Düz, tek çıkışlı, çift ve U tipi. 220-2000 W.', 'defrost-rezistansi.html', 'Kablolu defrost rezistansları')
K_FLA = ('ucgen-flans', 'Flanşlı ve daldırma', '1"-2" kafalı ve üçgen flanşlı, 10 kW\'a kadar.', 'flansli-daldirma-rezistans.html', 'Üçgen flanşlı daldırma rezistansı')
K_CUB = ('cubuk', 'Çubuk rezistans', '169 standart ölçü, 6 metreye kadar.', 'cubuk-rezistans.html', 'Farklı uçlu çubuk rezistanslar')
K_CES = ('rezistans', 'Rezistans çeşitleri', 'Hangi iş için hangi rezistans?', 'rezistans-cesitleri.html', 'Farklı tip sanayi rezistansları')
K_KAN = ('kanatli-u', 'Kanatlı rezistans', 'Kanal ve hava ısıtma için, ölçü tablolu.', 'kanal-tipi-elektrikli-isitici.html', 'U bükümlü kanatlı rezistans')
K_FAB = ('mobil', 'Fabrika ısıtıcısı', '3-30 kW, kW hesaplayıcı ve model tabloları.', 'elektrikli-fabrika-isitici.html', 'Taşınabilir fanlı fabrika ısıtıcıları')
K_MAK = ('makas', 'Ray ve makas ısıtıcısı', '1000 W / 230 V, makasın donmasını önler.', 'ray-makas-isiticisi.html', 'Ray üzerine takılmış makas ısıtıcısı')

E_SANAYI = ekle([olcu_sayfalari('Ölçü tabloları', 'Çap, boy ve güç değerleri bu sayfalarda.', [K_FLA, K_CUB, K_DEF, K_CES])],
    [('Sanayi tipi rezistans nedir?', 'Makine, tank, fırın ve kanal gibi endüstriyel donanımı ısıtan elektrikli ısıtıcı elemandır. Ev tipi rezistanstan farkı, gücünün, ölçüsünün ve bağlantısının makineye göre belirlenmesidir.'),
     ('Özel ölçü rezistans yaptırabilir miyim?', 'Evet. Özel tip flanş rezistansları uygulamaya göre tasarlanır. Isıtılacak ortamı, gücü, gerilimi ve ölçüyü ya da çizimi yazmanız yeterlidir.'),
     ('Elimdeki rezistansın aynısını üretir misiniz?', 'Fotoğrafını, dış çapını, boyunu, gücünü ve gerilimini gönderin; üretip üretemeyeceğimizi teklifle birlikte bildiririz.'),
     ('Rezistanslar nerede üretiliyor?', 'Bursa DOSAB\'daki fabrikamızda, ISO 9001:2015 kalite yönetim sistemi altında üretilir. Üretim 1982\'de başladı.')])

E_MUTFAK = ekle([basli('Biçimler', 'Cihazın tankına ya da fırın hacmine göre.', raf([
        ('mutfak-plaka', 'Izgara biçimli, kafalı', 'Üç elemanlı, 3x3333 W, 230 V.', None, 'Izgara biçimli fritöz rezistansı'),
        ('mutfak-l', 'L biçimli daldırma', 'Tanka üstten giren daldırma eleman.', None, 'L biçimli daldırma mutfak rezistansı'),
        ('mutfak-halka', 'Halka', 'Konveksiyonel fırın fanının çevresine; Ø192 ve Ø205 mm.', None, 'Konveksiyonel fırın halka rezistansı'),
        ('mutfak-spiral', 'Spiral ocak', '2100 W, 240 V, Ø180 mm.', None, 'Spiral ocak rezistansı')], 4)),
    basli('Ölçü tablosu', '35 mutfak rezistansı ve bulaşık makinesi ısıtıcısı.',
        tablo('Endüstriyel mutfak rezistansları', ['Kod', 'Boru', 'Güç (W)', 'Gerilim (V)', 'A (mm)', 'B (mm)', 'C (mm)'], OLCU['end']) +
        '<p class="tablo-not">A ve B, rezistansın en ve boy ölçüleridir; C yalnız üç elemanlı modellerde vardır. Bulaşık makinesi rezistansı KAF.020: 2040 W, 230 V, Ø40 mm, 145 mm.</p>'),
    olcu_sayfalari('Diğer ölçü tabloları', 'Tank ve hazne ısıtması için.', [K_FLA, K_CUB, K_CES])],
    [('Fritöz rezistansı nasıl seçilir?', 'Tankın iç ölçüsüne sığan en ve boy, yağın içinde kalacak yükseklik, güç ve gerilim belirlenir. Rezistansın ısıtan kısmı çalışırken yağın içinde kalmalıdır.'),
     ('Konveksiyonel fırın rezistansı kaç watt olur?', 'Katalogdaki halka tipi modeller Ø192 ve Ø205 mm çapta, 1100 ile 2100 W arasındadır.'),
     ('Yassı rezistansın avantajı nedir?', 'Aynı güçte sıvıya değen yüzeyi daha büyüktür. Böylece yüzey sıcaklığı düşer; fritözde yağın yanması azalır.'),
     ('Mutfak rezistansı için hangi bilgiler gerekir?', 'Cihazın markası ve modeli, rezistansın en ve boyu, boru çapı, güç, gerilim ve bağlantı tipi. Eski parçanın fotoğrafı işi hızlandırır.')])

E_HUB = ekle([olcu_sayfalari('Ölçü tabloları', 'En çok sorulan ürünlerin çap, boy ve güç değerleri.', [K_FLA, K_CUB, K_DEF, K_FAB])])['extra_body']
E_BEYAZ = ekle([olcu_sayfalari('Ölçü tabloları', 'Çap, boy ve güç değerleri.', [K_DEF, K_CUB, K_CES])])
E_AGIR = ekle([olcu_sayfalari('Ayrıntılı sayfalar', 'Model tabloları ve kW hesabı.', [K_FAB, K_FLA, K_CES])])
E_HVAC = ekle([olcu_sayfalari('Ölçüler ve kW hesabı', 'Debiye ve hacme göre güç seçimi.', [K_KAN, K_FAB, K_CES])],
    [('Klima santrali ısıtıcısının gücü nasıl hesaplanır?', 'Güç (W) = 0,34 x hava debisi (m³/h) x sıcaklık artışı (°C). 5000 m³/h havayı 10 °C ısıtmak 17 kW ister.'),
     ('Fan-coil için elektrikli ısıtıcı üretiyor musunuz?', 'Evet. Fan-coil üniteleri ve ortam ısıtması için dik finli paslanmaz ısıtıcılar üretiyoruz. Ölçü ve güç, ünitenin içine göre belirlenir.'),
     ('Teklif için ne göndermeliyim?', 'Kanal ya da santral kesiti, hava debisi, giriş ve istenen çıkış sıcaklığı, gerilim ve kademe sayısı yeterlidir.')])
E_RAY = ekle([DEMIRYOLU_EXTRA.strip(), olcu_sayfalari('İlgili ürünler', 'Demiryolu için de kullanılan elemanlar.', [K_MAK, K_KAN, K_CUB])],
    [('ISIŞAH demiryoluna ne zamandan beri üretim yapıyor?', '1986\'dan beri. İlk proje, TÜVASAŞ yolcu vagonlarının pencere altı ısıtma üniteleridir.'),
     ('Hangi raylı araç ısıtıcılarını üretiyorsunuz?', 'Klima ısıtıcıları, yolcu ve koltuk altı ısıtıcıları, makinist ve personel kabini ısıtıcıları, vagon altı ısıtıcılar, ray ve makas ısıtıcıları.'),
     ('Ürünler hangi testlerden geçiyor?', 'Güç, izolasyon direnci, yüksek gerilimde kaçak akım, şok ve vibrasyon, çekme, topraklama direnci, sıcaklık, IP seviyesi ve fan gürültü testlerinden geçer.')])
E_BOYKUR = ekle([basli('İki model', 'Kısa dalga infrared, mobil gövde.', tablo('BOYKUR modelleri', ['Özellik', 'BK-103', 'BK-206'], [
        ['Güç', '3 kW', '6 kW'], ['Gerilim', '230 V', '380 V'], ['Isıtma kaseti', '1', '2'], ['Program', '40', '40'], ['Mesafe ve sıcaklık sensörü', 'İsteğe bağlı', 'İsteğe bağlı']])),
    bolum('<h2>Nasıl çalışır?</h2><p>Kısa dalga infrared ışın boyanın içine girer ve boyayı içten dışa doğru kurutur. İçeride kalan su ve buhar dışarı çıkar, yüzey kalitesi korunur. Isıtma kısa sürdüğü için boyalı yüzeyin toz tutma riski de azalır.</p><p>Lamba reflektörleri altın kaplıdır; ışın yüzeye eşit dağılır. Kasetlerin içindeki fan lambaları soğutur. Kollar ayarlanır, kaset kurutulacak yüzeye yaklaştırılır. Sensörlü modelde istenen mesafenin dışına çıkılınca sesli ve ışıklı uyarı verir.</p><h2>Nerede kullanılır?</h2><ul><li>Otomobil üretimi ve otomotiv yan sanayi</li><li>Oto servis istasyonları ve boya atölyeleri</li><li>Tekne imalatı</li><li>Mobilya imalatında astar boya ve vernik kurutma</li></ul>', 'prose')],
    [('Infrared boya kurutma nedir?', 'Boyayı sıcak hava yerine kızılötesi ışınla kurutma yöntemidir. Isı doğrudan boyanın içinde oluşur, bu yüzden kuruma içten dışa doğru ilerler.'),
     ('BOYKUR hangi elektrikle çalışır?', 'BK-103 modeli 3 kW gücünde ve 230 V, BK-206 modeli 6 kW gücünde ve 380 V\'tur.'),
     ('BOYKUR ile lokal boya kurutulabilir mi?', 'Evet. Mobil gövdesi ve ayarlanabilir kolu sayesinde kaset yalnız boyanan bölgeye getirilir.'),
     ('Özel boya kurutma sistemi yapıyor musunuz?', 'Evet, boya kurutma alanında projeye özel mühendislik tasarımı yapıyoruz.')])
E_BORU = ekle([basli('Toleranslar', 'Dikişli paslanmaz boru.',
        tablo('Dış çap toleransı', ['Dış çap', 'Tolerans'], [['Ø10 mm\'ye kadar', '±0,07 mm'], ['Ø10,1-16 mm', '±0,08 mm'], ['Ø16,1-25 mm', '±0,10 mm'], ['Et kalınlığı', '±%10']]) +
        tablo('Boy toleransı', ['Boy', 'Tolerans'], [['300-3000 mm', '±1,0 mm'], ['3000-4300 mm', '±1,5 mm'], ['4300-6000 mm', '±5,0 mm'], ['6000-10.000 mm', '±10,0 mm']]) +
        '<p class="tablo-not">Ø25 mm üstü çapların toleransı teklifte bildirilir.</p>'),
    basli('Malzeme', 'Kullanım yerine göre paslanmaz alaşım.', tablo('Paslanmaz alaşımlar', ['Kalite', 'EN', 'Kullanım'], [
        ['AISI 304', '1.4301', 'Gıda ve genel endüstri'], ['AISI 304L', '1.4307', 'Çamaşır makinesi rezistansı'], ['AISI 321', '1.4541', 'Çamaşır makinesi ve pişirici rezistansı'],
        ['AISI 316L', '1.4404', 'Korozif ve ıslak ortam, gıda'], ['AISI 316Ti', '1.4571', 'Korozif ortam, titanyum katkılı'], ['AISI 309', '1.4828', 'Fırın ve rezistans imalatı'],
        ['AISI 310S', '1.4845', 'Yüksek sıcaklık: fırın, buhar kazanı'], ['AISI 430', '1.4016', 'Ev gereçleri; nikelsizdir, mıknatıs tutar'], ['Incoloy 800', '1.4876', 'Yüksek sıcaklık ve mekanik dayanım']])),
    basli('Oval boru kesitleri', 'Yassı rezistans imalatı için.', tablo('Oval kesitler', ['Kesit (mm)', 'Et kalınlığı'], [['5,5 x 12', '0,50 mm'], ['6,5 x 16', '0,50 mm'], ['6,5 x 24', '0,50 mm'], ['8,5 x 10,8', '0,50 mm'], ['10 x 14,2', '0,50 mm'], ['11 x 18,8', '0,70 mm']])),
    bolum('<h2>Kangal ve paketleme</h2><ul><li>Kangal boyu, başka bir istek yoksa 100-400 metredir.</li><li>Tavlı borunun sertliği 160 ±15 HV\'dir.</li><li>Ø12 mm\'ye kadar kangal paketi 800 x 800 x 1000 mm, daha büyük çaplarda 1200 x 1200 x 1000 mm\'dir.</li><li>Borunun üzerinde malzeme kalitesi, çap, et kalınlığı ve üretim tarihi yazar.</li></ul>'
        '<h2>Kalite kontrol</h2><p>Hat üzerinde sürekli eddy akımı kontrolü yapılır. Laboratuvarda patlatma, düzleştirme, sertlik, mikroskop ve XRF malzeme analizi uygulanır.</p>', 'prose')],
    [('Paslanmaz boru hangi çaplarda üretiliyor?', 'Ø6 ile Ø42 mm arası çapta, 0,35 ile 2 mm arası et kalınlığında dikişli paslanmaz boru üretiyoruz.'),
     ('Kangal paslanmaz boru kaç metre olur?', 'Standart kangal boyu 100 ile 400 metre arasındadır. Farklı boy sipariş sırasında belirlenir.'),
     ('Dikişli boru nasıl üretiliyor?', 'Paslanmaz şerit soğuk şekillendirmeyle yuvarlatılır ve koruyucu gaz altında TIG kaynağıyla birleştirilir. Tavlama da koruyucu gaz altında yapılır.'),
     ('Rezistans imalatı için hangi paslanmaz seçilir?', 'Genel kullanımda AISI 304 ve 321, korozif sıvılarda 316L, yüksek sıcaklıkta 309, 310S ve Incoloy 800 tercih edilir. Son seçim ısıtılacak ortama göre yapılır.')])

sizes = []

# ---------------- 8 ISIŞAH alt-kategori sayfası ----------------
sizes.append(build_cat('sanayi-tipi-rezistans.html', 'isisah_rezistans',
    'Sanayi Tipi Rezistans Üreticisi · Flanşlı, Daldırma | ISIŞAH',
    '1982\'den beri Bursa DOSAB\'da sanayi tipi rezistans: flanşlı, daldırma, boru tipi, özel tip flanş ve proses rezistansları. ISO 9001:2015, yerli üretim.',
    'ISIŞAH ENDÜSTRİYEL · Ürün Gamı', 'Sanayi Tipi Rezistans',
    'Endüstriyel mutfaktan proses hatlarına: flanşlı, daldırma ve boru tipi rezistanslar. DOSAB Bursa\'da tasarım ve üretim.',
    'ISIŞAH, 1982\'den beri Bursa DOSAB\'da sanayi tipi rezistans üretir. Flanşlı, daldırma ve boru tipi ısıtıcı elemanlar; endüstriyel mutfak, fırın ve proses hatları için tasarlanır. Tüm gam ISO 9001:2015 kalite yönetim sistemi altında, yerli üretimle çıkar.',
    ISISAH, ['rezistans','izgara','fritoz','bulasik','makarna','defrost','firinrez','ocak','proses'],
    'isisah-endustriyel.html','ISIŞAH ENDÜSTRİYEL',
    'assets/products/rezistans.webp','Sanayi tipi flanş rezistansı · ISIŞAH',
    **E_SANAYI))

sizes.append(build_cat('endustriyel-mutfak-isiticilari.html', 'isisah_mutfak',
    'Endüstriyel Mutfak Rezistansı · Fritöz, Bulaşık | ISIŞAH',
    'Konveksiyonel fırın, fritöz, bulaşık makinesi ve makarna haşlama rezistansları. Mutfak ekipmanı üreticileri için ISIŞAH, Bursa DOSAB üretimi.',
    'ISIŞAH ENDÜSTRİYEL · Ürün Gamı', 'Endüstriyel Mutfak Isıtıcıları',
    'Fritöz, konveksiyonel fırın, bulaşık makinesi ve makarna haşlama ünitesi rezistansları.',
    'Endüstriyel mutfak ekipmanı üreticileri için konveksiyonel fırın, fritöz, bulaşık makinesi ve makarna haşlama ünitelerinin ısıtıcı elemanlarını üretiyoruz. Daldırma ve boyler tipi rezistanslar.',
    ISISAH, ['izgara','fritoz','bulasik','makarna'],
    'isisah-endustriyel.html','ISIŞAH ENDÜSTRİYEL',
    'assets/products/izgara.webp','Konveksiyonel fırın rezistansı · ISIŞAH',
    **E_MUTFAK))

sizes.append(build_cat('beyaz-esya-isiticilari.html', 'isisah_beyaz',
    'Beyaz Eşya Rezistansı · Kurutma, Ocak, Defrost | ISIŞAH',
    'Kurutma makinesi, defrost, spiral ocak, disk ve fırın rezistansları. Arçelik ve Vestel kurutma makineleri için ISIŞAH beyaz eşya ısıtıcıları, Bursa.',
    'ISIŞAH ENDÜSTRİYEL · Ürün Gamı', 'Beyaz Eşya Isıtıcı Elemanları',
    'Arçelik ve Vestel kurutma makinesinden ev tipi fırına: beyaz eşya markalarının ısıtıcı tedarikçisi.',
    'Kurutma makinesi, elektrikli ocak, ev tipi fırın ve küçük ev aletleri için ısıtıcı elemanlar. Arçelik ve Vestel kurutma makineleri dahil, spiral, disk ve turbo rezistans formlarında üretim.',
    ISISAH, ['beyaz','defrost','ocak','disk','firinrez'],
    'isisah-endustriyel.html','ISIŞAH ENDÜSTRİYEL',
    'assets/products/beyaz.webp','Kurutma makinesi ısıtıcısı · ISIŞAH',
    **E_BEYAZ))

sizes.append(build_cat('agir-sanayi-isiticilari.html', 'isisah_agir',
    'Fabrika ve Ağır Sanayi Isıtıcıları · Fırın, Proses | ISIŞAH',
    'Fabrika ısıtma için mobil fanlı ısıtıcı, kontrol panelli ısıl işlem fırını ve flanşlı proses ısıtıcı ünitesi. Bursa DOSAB üretimi.',
    'ISIŞAH ENDÜSTRİYEL · Ürün Gamı', 'Ağır Sanayi Isıtıcı Üniteleri',
    'Isıl işlem fırını, Uğur Böceği mobil ısıtıcı ve flanşlı proses ısıtıcı ünitesi.',
    'Kontrol panelli sanayi tipi ısıl işlem fırınları, taşınabilir fanlı ısıtıcılar (Uğur Böceği serisi) ve flanşlı proses ısıtıcı üniteleri.',
    ISISAH, ['rezistans','firin','mobil','proses'],
    'isisah-endustriyel.html','ISIŞAH ENDÜSTRİYEL',
    'assets/products/firin.webp','Endüstriyel fırın · ISIŞAH',
    **E_AGIR))

sizes.append(build_cat('endustriyel-isitma-klima-santrali.html', 'isisah_hvac',
    'Kanal Tipi Hava Isıtıcı · Klima Santrali, Fan-Coil | ISIŞAH',
    'Havalandırma ve klima santrali (AHU) için kanatlı rezistanslı kanal tipi ısıtıcı, fan-coil ve silindirik kanal fan ısıtıcısı. ISIŞAH, Bursa DOSAB.',
    'ISIŞAH ENDÜSTRİYEL · Ürün Gamı', 'Endüstriyel Isıtma & Klima Santrali',
    'Kanal, fan-coil ve klima santrali (AHU) için ısıtıcı elemanlar.',
    'Havalandırma ve iklimlendirme sistemleri için kanatlı rezistanslı kanal ısıtıcıları, fan-coil ünitesi ısıtıcıları ve klima santrali (AHU) ısıtıcı grupları. Dikdörtgen, yuvarlak ve silindirik gövde seçenekleri.',
    ISISAH, ['kanal','fincoil','panel','duct'],
    'isisah-endustriyel.html','ISIŞAH ENDÜSTRİYEL',
    'assets/products/kanal.webp','Kanal tipi ısıtıcı · ISIŞAH',
    **E_HVAC))

sizes.append(build_cat('demiryolu-isiticilari.html', 'isisah_rayli',
    'Demiryolu Isıtıcıları · Tren, Tramvay, Ray Makas | ISIŞAH',
    '1986\'dan beri TÜVASAŞ, TÜLOMSAŞ (bugün TÜRASAŞ) ve metro projelerine tren, tramvay, ray makas ve kabin ısıtıcıları. Şok, vibrasyon, yüksek gerilim testli.',
    'ISIŞAH · DEMİRYOLU', 'Demiryolu Isıtıcıları',
    "80'lerin sonundan beri raylı sisteme: araç, makas ve personel kabini ısıtıcıları.",
    "1980'lerin sonundan beri demiryolu sanayine tedarik: TÜVASAŞ ve TÜLOMSAŞ (bugün TÜRASAŞ) için raylı araç ısıtıcıları, metro/tramvay klima ısıtıcıları, ray & makas donma önleyici ısıtıcılar ve personel kabini ısıtıcıları. Şok/vibrasyon testli, yüksek gerilim izolasyonlu üretim.",
    ISISAH, ['tren','railcar','makas','personel'],
    'isisah-endustriyel.html','ISIŞAH ENDÜSTRİYEL',
    'assets/products/tren.webp','Demiryolu iklimlendirme çözümü · ISIŞAH',
    extra_body=E_RAY['extra_body'], head_extra=HREFLANG_RAYLI + E_RAY['head_extra']))

sizes.append(build_cat('savunma-sanayi-isitma-sistemleri.html', 'isisah_savunma',
    'Savunma Sanayi Isıtma · Gemi Blast Heater | ISIŞAH',
    'TCG Anadolu ve MİLGEM sınıfı gemiler için blast heater, baseboard konvektör ısıtıcı ve NBC uyumlu klima santrali entegrasyonu. ISIŞAH, Bursa DOSAB.',
    'ISIŞAH · SAVUNMA', 'Savunma Sanayi Isıtma Sistemleri',
    'TCG Anadolu ve MİLGEM sınıfı platformlar için gemi ısıtma ve iklimlendirme.',
    'Askeri gemi ve savunma platformları için ısıtıcılar: TCG Anadolu (L400) dahil amfibi hücum gemileri, MİLGEM sınıfı fanlı blast heater ve NBC uyumlu klima santrali entegrasyonu, gemi tipi baseboard konvektör ısıtıcılar.',
    ISISAH, ['gemi','blast','baseboard'],
    'isisah-endustriyel.html','ISIŞAH ENDÜSTRİYEL',
    'assets/products/gemi.webp','Askeri gemi iklimlendirme çözümü · ISIŞAH'))

sizes.append(build_cat('boya-kurutma-firini.html', 'isisah_otomotiv',
    'Boya Kurutma Makinesi · İnfrared BOYKUR | ISIŞAH',
    'BOYKUR: Tofaş Ar-Ge işbirliğiyle geliştirilen, bilgisayar kontrollü, mobil infrared oto boya kurutma makinesi. Oto servis ve karoser atölyeleri için.',
    'ISIŞAH · OTOMOTİV', 'Boya Kurutma Fırını · BOYKUR',
    'Tofaş Ar-Ge işbirliğiyle geliştirilen infrared oto boya kurutma.',
    'BOYKUR, Türkiye\'de ilk yerli imalat patentli infrared teknolojili oto boya kurutma ünitesidir. Tofaş Ar-Ge işbirliğiyle geliştirilmiştir. Bilgisayar kontrollü, mobil gövdeli sistem oto servis ve karoser atölyeleri için tasarlanmıştır.',
    ISISAH, ['boykur'],
    'isisah-endustriyel.html','ISIŞAH ENDÜSTRİYEL',
    'assets/products/boykur.webp','BOYKUR infrared boya kurutma · ISIŞAH',
    **E_BOYKUR))

# ---------------- SALMEX (marka = kategori, tek gam) ----------------
sizes.append(build_cat('salmex-isi-esanjoru.html', 'salmex',
    'Isı Eşanjörü Üreticisi · Kombi ve Kazan Eşanjörü | SALMEX',
    'Yoğuşmalı kombi eşanjörü, kazan tipi eşanjör, premix hücre, helisel boru ve spiral serpantin. Kombi ve kazan üreticileri için Bursa\'da üretilir.',
    'SALMEX · Isı Eşanjörleri', 'Isı Eşanjörü Üreticisi · SALMEX',
    '',
    'SALMEX, kombi ve kazan üreticileri için paslanmaz çelik ısı eşanjörleri üretir: yoğuşmalı kombi eşanjörü, elektrikli kombi eşanjörü, kanatlı ana eşanjör, kazan tipi yoğuşmalı eşanjör, helisel boru eşanjörü ve premix yoğuşmalı eşanjör hücresi. Alüminyum döküm ve paslanmaz gövde seçenekleriyle komple ünite olarak da tedarik edilir.',
    SALMEX, ['salmex','condhex','ehex','bitermik','kazan','boyler','helis','serpantin','hucre','emodul'],
    'index.html#markalar','SALMEX',
    'assets/img/salmex-hat.webp','SALMEX robotlu eşanjör üretim hattı',
    after_intro=(ROOT/'tools/partials/salmex-patlatma.html').read_text(encoding='utf-8'),
    og_image='assets/img/salmex-hucre-patlatma.webp'))

# ---------------- BORŞAH (marka = kategori, tek gam) ----------------
sizes.append(build_cat('paslanmaz-celik-boru-ureticisi.html', 'borsah',
    'Paslanmaz Çelik Boru Üreticisi · Ø6-42 mm, Kangal | BORŞAH',
    'Ø6-42 mm dikişli paslanmaz boru, oval profil, tavlı ve kangal boru. 70-300 bar test basıncı, 9 kalite kontrol adımı. Rezistans ve sanayi için, Bursa.',
    'BORŞAH BORU · Paslanmaz Çelik Boru', 'Paslanmaz Çelik Boru Üreticisi · BORŞAH',
    'Ø6-42 mm dikişli, oval ve kangal paslanmaz boru · rezistans imalatından sanayiye.',
    'BORŞAH BORU, Ø6-42 mm çap aralığında dikişli paslanmaz çelik boru üretir: standart borular 70-300 bar test basıncında 9 kalite kontrol adımından geçer; tavlı ve kangal borular 100-400 m kangal halinde, 100 bar test ile tedarik edilir. Oval kesitli profiller rezistans imalatı ve mobilya sektörü için üretilir.',
    BORSAH, ['boru','oval','kangal'],
    'index.html#markalar','BORŞAH BORU',
    'assets/products/boru.webp','Paslanmaz çelik boru · BORŞAH',
    **E_BORU))

# ---------------- ISIŞAH ENDÜSTRİYEL marka hub'ı (8 alt-kategoriyi bağlar) ----------------
sizes.append(build_hub('isisah-endustriyel.html',
    'Endüstriyel Rezistans ve Isıtıcı Üreticisi, Bursa | ISIŞAH',
    '1982\'den beri Bursa DOSAB\'da endüstriyel rezistans: mutfak, beyaz eşya, HVAC, ağır sanayi, demiryolu, savunma ve otomotiv için 8 ürün gamı.',
    'ISIŞAH GROUP · Marka', 'ISIŞAH ENDÜSTRİYEL',
    '8 ürün gamı, tek marka: mutfaktan savunma sanayine ısıtma elemanları.',
    'ISIŞAH ENDÜSTRİYEL, 1982\'den beri Bursa DOSAB\'da sanayi tipi rezistans ve ısıtma sistemleri üretir. Ürün gamı endüstriyel mutfak, beyaz eşya, ağır sanayi, iklimlendirme (HVAC), demiryolu, savunma sanayi ve otomotiv sektörlerine uzanır; sekiz farklı uygulama alanında, tek marka altında.',
    [('sanayi-tipi-rezistans.html','Sanayi Tipi Rezistans','Flanşlı, daldırma, boru tipi ve proses rezistansları'),
     ('endustriyel-mutfak-isiticilari.html','Endüstriyel Mutfak','Izgara, fritöz, bulaşık ve haşlama rezistansları'),
     ('beyaz-esya-isiticilari.html','Beyaz Eşya & Ev Aletleri','Kurutma, defrost, ocak, fırın ve disk ısıtıcıları'),
     ('agir-sanayi-isiticilari.html','Ağır Sanayi','Proses üniteleri, endüstriyel fırın ve mobil ısıtıcılar'),
     ('endustriyel-isitma-klima-santrali.html','İklimlendirme (HVAC)','Kanal tipi, fan-coil ve klima santrali ısıtıcıları'),
     ('demiryolu-isiticilari.html','Raylı Sistemler','Araç, makas ve personel ısıtıcıları'),
     ('savunma-sanayi-isitma-sistemleri.html','Savunma Sanayi','Askeri gemi ısıtma ve iklimlendirme'),
     ('boya-kurutma-firini.html','Otomotiv (BOYKUR)','İnfrared oto boya kurutma, Tofaş Ar-Ge')],
    'isisah','assets/catalog/logo-isisah.webp',
    'assets/products/fritoz.webp','ISIŞAH ENDÜSTRİYEL boru tipi rezistans'))

for t, d in sizes:
    print(f'title={t}kr desc={d}kr' + ('  !! title uzun' if t>62 else '') + ('  !! desc uzun' if d>158 else ''))
print(len(sizes), 'sayfa üretildi')
