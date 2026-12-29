#!/usr/bin/env python3
# Ürün sayfaları: defrost, flanşlı/daldırma, çubuk, kanal tipi, fabrika ısıtıcısı, ray-makas, rezistans çeşitleri + İngilizce karşılığı.
# Ölçüler assets/data/katalog-olculer.json'dan (basılı katalog), ortak parçalar tools/katalog.py'den gelir.
# Çalıştır: python3 tools/build-product-pages.py
from katalog import (ROOT, SITE, OLCU, tablo, boy_guc, raf, sss, bolum, basli, liste, cta, yaz)
from pagegen import raf_dizi

SANAYI = ('Sanayi Tipi Rezistans', 'sanayi-tipi-rezistans.html')
boyut = []


def kaydet(slug, sonuc):
    s, b = sonuc
    (ROOT/slug).write_text(s, encoding='utf-8')
    boyut.append(b)


def ilgili(baslik, items):
    """Sayfa sonu: ilgili ürün sayfaları çelik rafta."""
    return bolum(f'<div class="sec-head"><h2>{baslik}</h2></div>\n' + raf(items, 3))


R = {  # ilgili sayfa kartları
    'defrost': ('defrost', 'Defrost rezistansı', 'Soğutma sistemleri için düz, U ve çift çubuklu.', 'defrost-rezistansi.html', 'Kablolu defrost rezistansları'),
    'flans': ('ucgen-flans', 'Flanşlı ve daldırma', '1"-2" kafalı ve üçgen flanşlı, 275 W ile 10 kW arası.', 'flansli-daldirma-rezistans.html', 'Üçgen flanşlı üç elemanlı daldırma rezistansı'),
    'cubuk': ('cubuk', 'Çubuk rezistans', 'Ø6,25-11,2 mm, 400 mm ile 6 metre arası.', 'cubuk-rezistans.html', 'Farklı bağlantı uçlu çubuk rezistanslar'),
    'kanal': ('kanal', 'Kanal tipi ısıtıcı', 'Kanatlı rezistanslı santral ve kanal ısıtıcıları.', 'kanal-tipi-elektrikli-isitici.html', 'Kanal tipi elektrikli ısıtıcı'),
    'mobil': ('mobil', 'Fabrika ısıtıcısı', '3-30 kW taşınabilir fanlı elektrikli ısıtıcılar.', 'elektrikli-fabrika-isitici.html', 'Taşınabilir fanlı elektrikli ısıtıcılar'),
    'makas': ('makas', 'Ray ve makas ısıtıcısı', 'Makasın donmasını önler, 1000 W / 230 V.', 'ray-makas-isiticisi.html', 'Ray üzerine takılmış makas ısıtıcısı'),
    'mutfak': ('mutfak-halka', 'Endüstriyel mutfak', 'Fırın, fritöz ve haşlama rezistansları, 35 ölçü.', 'endustriyel-mutfak-isiticilari.html', 'Halka tipi fırın rezistansı'),
    'cesit': ('rezistans', 'Rezistans çeşitleri', 'Hangi iş için hangi rezistans, tek sayfada.', 'rezistans-cesitleri.html', 'Farklı tip sanayi rezistansları'),
}

# ------------------------------------------------------------------ 1) DEFROST
S = 'defrost-rezistansi.html'; H = 'Defrost Rezistansı'
q = [('Defrost rezistansı ne işe yarar?', 'Soğutma sisteminin evaporatöründe biriken karı ve buzu eritir. Buz, hava geçişini kapatıp soğutmayı düşürdüğü için rezistans belirli aralıklarla devreye girer, buz eriyince kapanır.'),
     ('Defrost rezistansı kaç watt olmalı?', 'Güç, rezistansın boyuna göre seçilir. Kataloğumuzdaki düz defrost rezistansları metre başına yaklaşık 500 W verir: 1 metre 500 W, 2 metre 1000 W, 4 metre 2000 W. Cihaz üreticisinin verdiği bir değer varsa o esas alınır.'),
     ('Defrost rezistansının ölçüsü nasıl alınır?', 'Metal borunun iki ucu arasındaki boy (L1) milimetre olarak ölçülür, kablo boyu ayrıca yazılır. Çap için borunun dış çapı kumpasla ölçülür. U biçimli rezistansta kolların boyu ve iki kol arasındaki mesafe de gerekir.'),
     ('Tek uçtan kablolu defrost rezistansı üretiyor musunuz?', 'Evet. Kablonun iki ucunun da aynı taraftan çıktığı tek çıkışlı seri Ø8,2 mm çapta, 400 ile 1500 mm arasında 12 boydadır.'),
     ('Rezistansın arızalı olduğu nasıl anlaşılır?', 'Elektrik kesikken uçlar arasındaki direnç ölçülür. Sonsuz direnç, telin koptuğunu gösterir. 220 V ve 1000 W için beklenen direnç yaklaşık 48 ohmdur (gerilimin karesi bölü güç). Gövde ile uç arasında kaçak da olmamalıdır. Ölçümü yetkili bir elektrikçi yapmalıdır.')]
g = basli('Dört tip', 'Hepsi 220 V. Kablo boyu 600 mm.', raf([
    ('defrost-duz', 'Düz, iki uçtan kablolu', 'Ø6,25, Ø8,2 ve Ø11,2 mm çap. 400-4000 mm boy, 220-2000 W.', None, 'Düz defrost rezistansı, iki ucunda kablo'),
    ('defrost-tek-uc', 'Tek çıkışlı', 'Ø8,2 mm. 400-1500 mm boy, 220-750 W. Kablolar aynı uçtan çıkar.', None, 'Tek çıkışlı defrost rezistansı, kablolar aynı uçta'),
    ('defrost-cift', 'Çift çubuklu', 'Ø8,2 mm. 400-4000 mm boy, 2x220 W ile 2x2000 W arası.', None, 'Çift çubuklu defrost rezistansı'),
    ('defrost-u', 'U tipi', 'Ø8,2 mm. 500-1500 mm boy, 500-1550 W.', None, 'U bükümlü defrost rezistansı')], 4))
g += basli('Boya göre güç', 'Düz tipte boy 500 mm ile 4000 mm arasında 100 mm adımla artar.',
    boy_guc('Düz defrost rezistansı, 220 V', OLCU['defrost'][1:]) +
    '<p class="tablo-not">Liste üç çapta da (Ø6,25, Ø8,2 ve Ø11,2 mm) aynıdır. En kısa model 220 W\'tır: Ø6,25 mm çapta 460 mm, Ø8,2 ve Ø11,2 mm çapta 400 mm. Çift çubuklu tipte değerler çubuk başınadır.</p>' +
    boy_guc('U tipi defrost rezistansı, Ø8,2 mm, 220 V', [(500,500),(600,650),(700,750),(800,850),(900,950),(1000,1050),(1100,1150),(1200,1250),(1300,1350),(1400,1450),(1500,1550)], 3))
g += bolum('<h2>Teklif için gerekenler</h2>' + liste(['Tip: düz, tek çıkışlı, çift çubuklu ya da U', 'Boru çapı ve boyu (mm)', 'Güç (W) ve gerilim (V)', 'Kablo boyu ve uç bağlantısı', 'Adet; varsa eski rezistansın fotoğrafı ya da çizimi']), 'prose')
kaydet(S, yaz(S, 'Defrost Rezistansı Üreticisi, Ölçü ve Watt Tablosu | ISIŞAH',
    'Defrost rezistansı: Ø6,25-11,2 mm çap, 400-4000 mm boy, 220-2000 W. Düz, tek çıkışlı, çift çubuklu ve U tipi ölçü tablosu. Bursa üretimi.', H,
    'Soğutma sistemlerinde buzu eriten kablolu boru rezistans. Çap, boy ve güç tablosu bu sayfada.',
    ['Defrost rezistansı, soğutucularda evaporatör üzerinde biriken buzu eriten boru tipi ısıtıcıdır. ISIŞAH defrost rezistanslarını Bursa DOSAB\'da üretir: 220 V, Ø6,25 ile Ø11,2 mm arası çap, 400 ile 4000 mm arası boy ve 220 ile 2000 W arası güç.',
     'Rezistans metre başına yaklaşık 500 W verir. Doğru modeli seçmek için borunun çapını, boyunu ve kablo çıkış yönünü bilmek yeterlidir.'],
    g, q, 'assets/products/defrost.webp', 'Kablolu defrost rezistansları, ISIŞAH', SANAYI, 'defrost',
    son_adim=ilgili('İlgili ürünler', [R['cubuk'], R['flans'], R['cesit']])))

# ------------------------------------------------------------------ 2) FLANŞLI / DALDIRMA
S = 'flansli-daldirma-rezistans.html'; H = 'Flanşlı ve Daldırma Rezistans'
kaf = OLCU['kaf']
q = [('Daldırma rezistans nedir?', 'Doğrudan sıvının içine giren rezistanstır. Isı aracı yüzey olmadan suya ya da yağa geçer. Tanka dişli kafa (manşon) ya da flanşla bağlanır, elektrik bağlantısı dışarıda kalır.'),
     ('Su ısıtmak için kaç kW rezistans gerekir?', 'Güç (kW) = litre x sıcaklık farkı (°C) x 1,163 / 1000 / saat. Örnek: 100 litre suyu 15 °C\'den 60 °C\'ye 1 saatte çıkarmak için 100 x 45 x 1,163 / 1000 = 5,2 kW gerekir. Tankın ısı kaybı için üzerine pay eklenir.'),
     ('Manşonlu ile flanşlı arasındaki fark nedir?', 'Manşonlu (kafalı) rezistans, 1" ile 2" arası dişli kafasıyla tanka vidalanır. Flanşlı rezistans ise cıvatalı bir plakayla bağlanır.'),
     ('Trifaze (380 V) rezistans var mı?', 'Evet. 1 1/2" ve 2" üç elemanlı modeller ile üçgen flanşlı modeller 380 V\'tur; güçleri 3000 W ile 10.000 W arasındadır.'),
     ('Rezistans susuz çalışır mı?', 'Hayır. Daldırma rezistansın ısıtan kısmı çalışırken her zaman sıvının içinde kalmalıdır. Seviye düşerse rezistans aşırı ısınır ve kısa sürede yanar; bu yüzden seviye koruması ve termostat önerilir.')]
g = basli('Bağlantı tipleri', 'Tank ağzındaki dişe ya da flanşa göre seçilir.', raf([
    ('kafali-1', '1" kafalı', 'Tek elemanlı, Ø6,25 mm boru. 275 W, 220 V.', None, '1 inç pirinç kafalı daldırma rezistansı'),
    ('kafali-termowat', '1 1/4" termowat', 'Termostat yuvalı, soketli. 1500, 2000 ve 2500 W, 220 V.', None, '1 1/4 inç termowat rezistans'),
    ('kafali-bukumlu', '1 1/4" ve 1 1/2" bükümlü', 'Geri bükümlü eleman. 1500-3000 W, 220 V.', None, 'Bükümlü pot rezistansı, pirinç kafalı'),
    ('kafali-uclu', '1 1/2" ve 2" üç elemanlı', '3000-10.000 W, 380 V. Su ve yağ için.', None, 'Üç elemanlı dişli kafalı daldırma rezistansı'),
    ('ucgen-flans', 'Üçgen flanşlı', 'Küçük ve büyük flanş. 4500-9000 W, 380 V.', None, 'Üçgen flanşlı üç elemanlı rezistans'),
    ('rezistans', 'Özel tip flanşlı', 'Flanş, boru ve büküm uygulamaya göre tasarlanır.', 'urunler.html#urun=rezistans', 'Özel tip flanş rezistansları')], 3))
g += basli('Ölçü tablosu', 'A, kafadan uca daldırma boyudur.',
    tablo('Manşonlu rezistanslar', ['Kod', 'Tip', 'Boru', 'Güç (W)', 'Gerilim (V)', 'A (mm)', 'B (mm)'], kaf[:14]) +
    tablo('Flanşlı rezistanslar', ['Kod', 'Tip', 'Boru', 'Güç (W)', 'Gerilim (V)', 'A (mm)', 'B (mm)'], kaf[14:19]) +
    '<p class="tablo-not">B, bükümlü elemanın kolları arasındaki ölçüdür. Bulaşık makinesi rezistansı KAF.020 (2040 W, 230 V) <a href="endustriyel-mutfak-isiticilari.html">endüstriyel mutfak sayfasındadır</a>.</p>')
g += bolum('<h2>Kovanlı ısıtma üniteleri</h2><p>Demir çelik, kimya ve petrokimya gibi sektörlerde akan sıvıyı ya da gazı proses şartına getirmek için kullanılır. Rezistans grubu, akışkanın geçtiği kapalı bir gövdenin içindedir. Ölçü ve güç projeye göre belirlenir. Flanşlı, kanal gövdeli modeli <a href="urunler.html#urun=proses">proses ısıtıcı ünitesi</a> olarak 3B showroom\'da görebilirsiniz.</p>'
    '<h2>Teklif için gerekenler</h2>' + liste(['Isıtılacak akışkan: su, yağ ya da başka bir sıvı', 'Tank hacmi, başlangıç ve hedef sıcaklık, istenen süre', 'Bağlantı: diş ölçüsü ya da flanş çizimi', 'Güç (kW), gerilim ve faz', 'Tankın içindeki en fazla daldırma boyu (mm)', 'Adet']), 'prose')
kaydet(S, yaz(S, 'Flanşlı ve Daldırma Rezistans, Ölçü Tablosu | ISIŞAH',
    'Su ve yağ için daldırma rezistans: 1", 1 1/4", 1 1/2", 2" kafalı ve üçgen flanşlı, 275 W ile 10 kW arası, 220 V ve 380 V. Ölçü tablosu ve kW hesabı.', H,
    'Su ve yağ ısıtmak için dişli kafalı ve flanşlı rezistanslar. 275 W\'tan 10 kW\'a, 220 V ve 380 V.',
    ['Daldırma rezistans, tankın içine girip suyu ya da yağı doğrudan ısıtan boru tipi ısıtıcıdır. ISIŞAH kataloğunda 1", 1 1/4", 1 1/2" ve 2" dişli kafalı 14 model ile büyük ve küçük üçgen flanşlı 5 model bulunur. Güçler 275 W ile 10.000 W arasındadır.',
     'Katalog dışındaki flanş, boy ve güçler için özel tip flanş rezistansı tasarlıyoruz.'],
    g, q, 'assets/products/bulasik.webp', 'Flanşlı daldırma rezistansı, ISIŞAH', SANAYI, 'rezistans',
    son_adim=ilgili('İlgili ürünler', [R['cubuk'], R['mutfak'], R['cesit']])))

# ------------------------------------------------------------------ 3) ÇUBUK
S = 'cubuk-rezistans.html'; H = 'Çubuk Rezistans'
q = [('Çubuk rezistans nerede kullanılır?', 'Fırın, kurutma ve hava ısıtma gibi düz bir ısıtıcının yeterli olduğu yerlerde kullanılır. Aynı boru rezistans bükülerek U, S ya da halka biçimine de getirilir.'),
     ('Çubuk rezistansın watt değeri nasıl seçilir?', 'Kataloğumuzda Ø8,2 ve Ø11,2 mm çubuklar metre başına 1000 W verir: 500 mm boy 500 W, 2000 mm boy 2000 W, 6000 mm boy 6000 W. Ø6,25 mm çubukta güç biraz daha düşüktür; değerler tablodadır.'),
     ('Çubuk rezistansın bağlantısı nasıldır?', 'Standart modellerde iki uçta M4 diş vardır. Fotoğraftaki gibi farklı uç tipleri de yapılır; uç tipini teklif isterken yazın.'),
     ('Boru malzemesi nedir?', 'Katalog modellerinde boru krom nikel (CrNi) paslanmaz çeliktir. Boruyu grup markamız <a href="paslanmaz-celik-boru-ureticisi.html">BORŞAH BORU</a> üretir.'),
     ('En uzun çubuk rezistans kaç metredir?', 'Katalogda en uzun boy üç çapta da 6 metredir (6000 mm).')]
u8 = [(n, n) for n in range(500, 6001, 500)]
g = basli('Üç çap', 'Hepsi 220 V ve M4 bağlantılı.', tablo('Çubuk rezistans serileri', ['Boru çapı', 'Boy (mm)', 'Güç (W)', 'Adım', 'Model sayısı'], [
    ['Ø6,25 mm', '400-6000', '300-5800', '100 mm', '57'], ['Ø8,2 mm', '500-6000', '500-6000', '100 mm, 100 W', '56'], ['Ø11,2 mm', '500-6000', '500-6000', '100 mm, 100 W', '56']]) +
    boy_guc('Ø6,25 mm çubuk rezistans, 220 V', OLCU['cubuk625'], 5) +
    '<p class="tablo-not">Ø8,2 ve Ø11,2 mm çubuklarda watt değeri milimetre cinsinden boya eşittir: 700 mm boy 700 W, 3400 mm boy 3400 W.</p>')
g += basli('Biçimler', 'Aynı borudan, uygulamaya göre bükülür.', raf([
    ('cubuk', 'Düz çubuk', 'İki ucu M4 dişli ya da farklı bağlantı uçlu.', None, 'Farklı bağlantı uçlu düz çubuk rezistanslar'),
    ('mutfak-duz', 'Bükümlü', 'U, S ve ızgara biçimleri; <a href="endustriyel-mutfak-isiticilari.html">mutfak rezistansları</a>.', None, 'Bükümlü boru rezistans'),
    ('kanatli-duz', 'Kanatlı', 'Hava ısıtma için paslanmaz kanat sarılı; <a href="kanal-tipi-elektrikli-isitici.html">ölçüler</a>.', None, 'Kanatlı düz rezistans')], 3))
g += bolum('<h2>Teklif için gerekenler</h2>' + liste(['Boru çapı ve toplam boy (mm)', 'Güç (W) ve gerilim (V)', 'Isıtmayan uç boyu, varsa büküm çizimi', 'Bağlantı ucu tipi', 'Çalışacağı ortam: hava, sıvı ya da metal yüzey', 'Adet']), 'prose')
kaydet(S, yaz(S, 'Çubuk Rezistans Üreticisi, Boy ve Watt Tablosu | ISIŞAH',
    'Çubuk rezistans: Ø6,25, Ø8,2 ve Ø11,2 mm çap, 400-6000 mm boy, 300-6000 W, 220 V, M4 bağlantı. 169 ölçünün boy ve watt tablosu. Bursa üretimi.', H,
    'Ø6,25, Ø8,2 ve Ø11,2 mm çapta, 400 mm\'den 6 metreye kadar düz boru rezistans.',
    ['Çubuk rezistans, paslanmaz boru içine yerleştirilmiş dirençli telden oluşan düz ısıtıcıdır. ISIŞAH kataloğunda üç çapta 169 standart ölçü vardır: 400 ile 6000 mm arası boy, 300 ile 6000 W arası güç, 220 V.',
     'Rezistans borusunu grubumuzdaki BORŞAH BORU ürettiği için borudan bitmiş ısıtıcıya kadar bütün adımlar Bursa\'da, aynı grubun içindedir.'],
    g, q, 'assets/products/cubuk.webp', 'Farklı bağlantı uçlu çubuk rezistanslar, ISIŞAH', SANAYI, None,
    son_adim=ilgili('İlgili ürünler', [R['defrost'], R['flans'], R['kanal']])))

# ------------------------------------------------------------------ 4) KANAL TİPİ
S = 'kanal-tipi-elektrikli-isitici.html'; H = 'Kanal Tipi Elektrikli Isıtıcı'
q = [('Kanal tipi ısıtıcı kaç kW olmalı?', 'Güç (W) = 0,34 x hava debisi (m³/h) x sıcaklık artışı (°C). Örnek: 1000 m³/h havayı 20 °C ısıtmak için 0,34 x 1000 x 20 = 6800 W, yani yaklaşık 7 kW gerekir.'),
     ('Kanatlı rezistans neden kullanılır?', 'Kanatlar havaya değen yüzeyi büyütür. Aynı güçte rezistansın yüzeyi daha serin kalır, ısı havaya daha hızlı geçer.'),
     ('Kanal ısıtıcısı hangi kesitlerde üretiliyor?', 'Klima santrali için panel tip, dikdörtgen kanal ve yuvarlak kanal için gövdeli modeller üretiyoruz. Kendi fanı olan silindirik model de vardır.'),
     ('Isıtıcı hava akışı olmadan çalışır mı?', 'Çalışmamalıdır. Fan durduğunda ısıtıcının da kapanması için hava akış anahtarı ya da fan kilidi, ayrıca aşırı ısınma termostatı kullanılmalıdır.'),
     ('Kanatlı rezistansı tek başına satın alabilir miyim?', 'Evet. Düz, U, S, spiral ve lamelli kanatlı rezistansların ölçüleri bu sayfadaki tablodadır.')]
g = basli('Gövde tipleri', 'Santral, kanal ve ortam ısıtması için.', raf([
    ('kanal', 'Dikdörtgen kanal', 'Kanatlı rezistanslı, kanal arasına giren gövde.', 'urunler.html#urun=kanal', 'Dikdörtgen kanal tipi elektrikli ısıtıcı'),
    ('duct', 'Silindirik, fanlı', 'Yuvarlak kanal için paslanmaz gövde.', 'urunler.html#urun=duct', 'Silindirik kanal fan ısıtıcısı'),
    ('panel', 'Klima santrali (AHU)', 'Santral içine giren paslanmaz ısıtıcı ünite.', 'urunler.html#urun=panel', 'Klima santrali elektrikli ısıtıcı ünitesi'),
    ('fincoil', 'Fan-coil', 'Dik finli paslanmaz ısıtıcı, fan-coil ve ortam için.', 'urunler.html#urun=fincoil', 'Fan-coil elektrikli ısıtıcısı')], 4))
g += basli('Kanatlı rezistanslar', 'Kanal ısıtıcısının içindeki eleman. Ayrıca da satılır.', raf([
    ('kanatli-duz', 'Düz', '1100 W, 820 mm.', None, 'Düz kanatlı rezistans'),
    ('kanatli-u', 'U bükümlü', '400, 666 ve 750 W.', None, 'U bükümlü kanatlı rezistans'),
    ('kanatli-s', 'S bükümlü', '2000 W, 230 V.', None, 'S bükümlü kanatlı rezistans'),
    ('kanatli-lamel', 'Lamelli', '700-3000 W.', None, 'Dikdörtgen lamelli kanatlı rezistans')], 4) +
    tablo('Kanatlı (serpantinli) rezistans ölçüleri', ['Kod', 'Biçim', 'Boru', 'Güç (W)', 'Gerilim (V)', 'A (mm)', 'B (mm)'], OLCU['ser']) +
    '<p class="tablo-not">A boy, B genişlik ölçüsüdür. Kanal ısıtıcısında rezistans sayısı ve dizilişi, kanal kesitine ve hava debisine göre belirlenir.</p>')
g += bolum('<h2>Güç hesabı</h2><p>Isıtıcının gücü iki sayıya bağlıdır: saatte geçen hava ve istenen sıcaklık artışı.</p><p><b>Güç (W) = 0,34 x debi (m³/h) x sıcaklık artışı (°C)</b></p><p>500 m³/h havayı 15 °C ısıtmak 2,6 kW, 2000 m³/h havayı 25 °C ısıtmak 17 kW ister. Seçimden önce kanaldaki gerçek debiyi ölçmek ya da fan verisinden okumak gerekir.</p>'
    '<h2>Teklif için gerekenler</h2>' + liste(['Kanal kesiti: en x boy ya da çap (mm)', 'Hava debisi (m³/h) ya da kanaldaki hava hızı', 'Giriş ve istenen çıkış sıcaklığı', 'Gerilim, faz ve istenen kademe sayısı', 'Ortam: iç mekân, dış mekân, nemli ya da tozlu hava', 'Adet']), 'prose')
kaydet(S, yaz(S, 'Kanal Tipi Elektrikli Isıtıcı ve Kanatlı Rezistans | ISIŞAH',
    'Dikdörtgen ve yuvarlak kanal, klima santrali ve fan-coil için elektrikli ısıtıcı. Kanatlı rezistans ölçü tablosu ve debiye göre kW hesabı. Bursa.', H,
    'Havalandırma kanalı, klima santrali ve fan-coil için kanatlı rezistanslı ısıtıcılar.',
    ['Kanal tipi elektrikli ısıtıcı, havalandırma kanalından geçen havayı kanatlı rezistanslarla ısıtır. ISIŞAH dikdörtgen ve yuvarlak kanal ısıtıcılarını, klima santrali (AHU) ünitelerini ve fan-coil ısıtıcılarını Bursa DOSAB\'da üretir.',
     'Gereken güç hava debisinden bulunur: her 1000 m³/h havayı 10 °C ısıtmak yaklaşık 3,4 kW ister.'],
    g, q, 'assets/products/kanal.webp', 'Kanal tipi elektrikli ısıtıcı, ISIŞAH', ('Endüstriyel Isıtma ve Klima Santrali', 'endustriyel-isitma-klima-santrali.html'), 'kanal',
    son_adim=ilgili('İlgili ürünler', [R['mobil'], R['cubuk'], R['cesit']])))

# ------------------------------------------------------------------ 5) FABRİKA ISITMA
S = 'elektrikli-fabrika-isitici.html'; H = 'Elektrikli Fabrika Isıtıcısı'
mb = OLCU['mobil']
q = [('Bir atölyeyi ısıtmak için kaç kW gerekir?', 'Güç (W) = hacim (m³) x yalıtım değeri x sıcaklık farkı (°C) x 1,16. Örnek: 100 m² alan ve 2,8 m tavan 280 m³ eder. Yalıtım değeri 2 ve fark 19 °C ise 280 x 2 x 19 x 1,16 = 12.342 W, yani yaklaşık 12 kW gerekir.'),
     ('Yalıtım değeri kaç alınır?', 'İyi yalıtılmış yeni binada 1,2, ortalama binada 2,2, eski binada 3,0, yalıtımsız yapıda 4,0 alınır.'),
     ('Elektrikli ısıtıcı oksijen tüketir mi?', 'Hayır. Yakıt yakmadığı için ortamdaki oksijeni tüketmez ve egzoz gazı çıkarmaz.'),
     ('Isıtıcı devrilirse ne olur?', 'A ve U serisinde emniyet termostatı vardır; devrilme gibi durumlarda aşırı ısınmayı önler.'),
     ('30 kW\'tan büyük ısıtıcı yapıyor musunuz?', 'Evet. 250 kW\'a kadar özel tasarım ısıtıcı üretiyoruz.'),
     ('Hangi modeller 220 V prizde çalışır?', 'A1, U1 ve PRO 3 modelleri 3 kW, A2 ve U2 modelleri 4,6 kW gücündedir ve 230 V ile çalışır. 4,6 kW model 20 A çektiği için ayrı bir hat ister. 9 kW ve üstü modeller trifazedir.')]
hesap = '''<div class="hesap" id="hesap">
<label>Alan (m²)<input type="number" id="hAlan" min="1" max="100000" value="100" inputmode="decimal"></label>
<label>Tavan yüksekliği (m)<input type="number" id="hTavan" min="1" max="30" step="0.1" value="2.8" inputmode="decimal"></label>
<label>Yalıtım<select id="hU"><option value="1.2">İyi, yeni bina</option><option value="2.2" selected>Ortalama</option><option value="3">Kötü, eski bina</option><option value="4">Yalıtım yok</option></select></label>
<label>Sıcaklık farkı (°C)<input type="number" id="hFark" min="1" max="80" value="19" inputmode="decimal"></label>
<output id="hSonuc" for="hAlan hTavan hU hFark">13,6 kW<small>280 m³ hacim için. En yakın üst model: 15 kW.</small></output>
</div>
<p class="tablo-not">Formül: hacim x yalıtım değeri x sıcaklık farkı x 1,16. Sonuç ön seçim içindir; kapı açıklığı, havalandırma ve makine ısısı hesaba katılmaz.</p>
<script>(function(){
  var g=function(i){return document.getElementById(i)},M=[3,4.6,9,12,15,18,22,25,30];
  function yaz(){
    var a=+g('hAlan').value,t=+g('hTavan').value,u=+g('hU').value,f=+g('hFark').value,o=g('hSonuc');
    if(!(a>0&&t>0&&f>0)){o.textContent='Alan, tavan ve sıcaklık farkını girin.';return}
    var v=a*t,k=v*u*f*1.16/1000,m=M.filter(function(x){return x>=k})[0],n=Math.ceil(k/30);
    var tr=function(x){return x.toLocaleString('tr-TR',{maximumFractionDigits:1})};
    o.textContent=tr(k)+' kW';
    var s=document.createElement('small');
    s.textContent=tr(v)+' m³ hacim için. '+(m?'En yakın üst model: '+tr(m)+' kW.':k<=250?n+' adet 30 kW ısıtıcı ya da tek bir özel tasarım ünite.':'Birden fazla özel tasarım ünite gerekir; bize yazın.');
    o.appendChild(s);
  }
  ['hAlan','hTavan','hU','hFark'].forEach(function(i){g(i).addEventListener('input',yaz)});yaz();
})();</script>'''
g = basli('Kaç kW gerekir?', 'Ölçülerinizi yazın, gücü hesaplayalım.', hesap)
g += basli('Üç seri', 'Hepsi fanlı ve IP44 korumalı.',
    tablo('U serisi: tekerlekli ya da tekerleksiz, çift cidarlı', ['Model'] + mb['U']['bas'], mb['U']['satir']) +
    tablo('A serisi: küçük ve orta alanlar', ['Model'] + mb['A']['bas'], mb['A']['satir']) +
    tablo('PRO serisi: ağır koşullar, sıcak hava hortumu bağlanabilir', ['Model'] + mb['PRO']['bas'], mb['PRO']['satir']))
g += bolum('<h2>Nerede hangisi?</h2>' + liste(['<b>Küçük atölye, ofis, çadır:</b> A1, A2, U1 ve U2', '<b>Fabrika, sera, fuar alanı, depo:</b> A3, A4, U3, U4 ve U5', '<b>Şantiye, tersane, maden, büyük atölye:</b> PRO serisi', '<b>İnşaat kurutma:</b> PRO serisi, nem alma cihazıyla birlikte kurutmayı hızlandırır']) +
    '<p>22, 25 ve 30 kW modellerde fan devri ayarlanır. U3, U4 ve U5 borulu rezistansla da üretilebilir.</p><h2>Teklif için gerekenler</h2>' + liste(['Alan, tavan yüksekliği ve yalıtım durumu', 'En düşük dış sıcaklık ve istenen iç sıcaklık', 'Elektrik hattı: monofaze ya da trifaze, sigorta değeri', 'Sabit mi taşınabilir mi kullanılacağı', 'Adet']), 'prose')
kaydet(S, yaz(S, 'Elektrikli Fabrika ve Atölye Isıtıcısı, kW Hesabı | ISIŞAH',
    'Fabrika, atölye, sera ve şantiye için 3-30 kW taşınabilir fanlı elektrikli ısıtıcılar. kW hesaplayıcı ve A, U, PRO serisi teknik tabloları. Bursa.', H,
    'Atölye, depo, sera ve şantiye için 3 ile 30 kW arası taşınabilir fanlı ısıtıcılar. 250 kW\'a kadar özel tasarım.',
    ['Elektrikli fabrika ısıtıcısı, rezistansta üretilen ısıyı bir fanla ortama dağıtır. Yakıt, baca ve egzoz gerektirmez. ISIŞAH, 3 ile 30 kW arasında üç seri üretir: A, U ve PRO.',
     'Doğru modeli hacim belirler. 100 m² taban ve 2,8 m tavanlı, orta yalıtımlı bir atölyeyi 19 °C ısıtmak yaklaşık 13,6 kW ister.'],
    g, q, 'assets/products/mobil.webp', 'Taşınabilir fanlı elektrikli fabrika ısıtıcıları, ISIŞAH', ('Ağır Sanayi Isıtıcı Üniteleri', 'agir-sanayi-isiticilari.html'), 'mobil',
    son_adim=ilgili('İlgili ürünler', [R['kanal'], R['flans'], R['cesit']])))

# ------------------------------------------------------------------ 6) RAY VE MAKAS
S = 'ray-makas-isiticisi.html'; H = 'Ray ve Makas Isıtıcısı'
q = [('Makas ısıtıcısı ne işe yarar?', 'Karlı ve düşük sıcaklıkta makas dilinin raya donarak yapışmasını, araya kar ve buz sıkışmasını önler. Böylece makas kışın da hareket eder.'),
     ('Makas ısıtıcısının gücü nedir?', 'Kataloğumuzdaki ray ve makas ısıtıcısı 1000 W gücündedir ve 230 V ile çalışır.'),
     ('Isıtıcı raya nasıl takılır?', 'Boru tipi ısıtıcı, rayın tabanı boyunca kelepçelerle sabitlenir ve ısıyı doğrudan raya verir.'),
     ('Daha önce hangi projelere üretildi?', '2018\'deki Samsun projesi için ray ve makas ısıtıcısı ürettik. 2011\'den beri makas ve ray ısıtıcıları düzenli üretim gamımızdadır.')]
g = basli('Teknik bilgi', 'Standart model.', tablo('Ray ve makas ısıtıcısı', ['Özellik', 'Değer'], [['Güç', '1000 W'], ['Gerilim', '230 V'], ['Tip', 'Boru tipi elektrikli ısıtıcı'], ['Yeri', 'Ray tabanı, makas dili boyunca'], ['Görevi', 'Makasın donmasını ve kar sıkışmasını önlemek']]))
g += bolum('''<div class="sec-head"><h2>Raylı sistem geçmişi</h2><p>1986'dan beri demiryolu için üretiyoruz.</p></div>
<div class="railtime">
<div class="row"><span class="yr">1986</span><span class="tx"><b>TÜVASAŞ:</b> yolcu vagonları için pencere altı ısıtma üniteleri, ilk demiryolu projemiz.</span></div>
<div class="row"><span class="yr">2011-26</span><span class="tx"><b>Makas ve ray ısıtıcıları:</b> personel ısıtıcılarıyla birlikte sürekli üretim.</span></div>
<div class="row"><span class="yr">2018</span><span class="tx"><b>Samsun:</b> ray ve makas ısıtıcıları.</span></div>
</div><div class="pgcta"><a class="btn ghost sc" href="demiryolu-isiticilari.html">Bütün demiryolu projeleri</a></div>''')
g += bolum('<h2>Teklif için gerekenler</h2>' + liste(['Ray tipi ve makas ölçüsü ya da çizimi', 'Makas başına ısıtıcı sayısı ve boyu', 'Gerilim ve pano bilgisi', 'Bölgenin en düşük kış sıcaklığı', 'Adet ve proje takvimi']), 'prose')
kaydet(S, yaz(S, 'Ray ve Makas Isıtıcısı, 1000 W / 230 V | ISIŞAH',
    'Tren ve tramvay makaslarının donmasını önleyen elektrikli ray ve makas ısıtıcısı, 1000 W / 230 V. 1986\'dan beri demiryolu için üretim, Bursa DOSAB.', H,
    'Kar ve donda makasın çalışır kalmasını sağlayan elektrikli ısıtıcı. 1000 W, 230 V.',
    ['Ray ve makas ısıtıcısı, kışın makas dilinin donmasını ve araya kar sıkışmasını önleyen elektrikli ısıtıcıdır. ISIŞAH bu ısıtıcıyı tren, metro ve tramvay hatları için Bursa DOSAB\'da üretir; standart model 1000 W gücünde ve 230 V\'tur.'],
    g, q, 'assets/products/makas.webp', 'Ray üzerine takılmış elektrikli makas ısıtıcısı, ISIŞAH', ('Demiryolu Isıtıcıları', 'demiryolu-isiticilari.html'), 'makas',
    son_adim=ilgili('İlgili ürünler', [R['cubuk'], R['mobil'], R['cesit']])))

# ------------------------------------------------------------------ 7) REZİSTANS ÇEŞİTLERİ + İngilizce karşılığı
S = 'rezistans-cesitleri.html'; H = 'Rezistans Çeşitleri'
E = 'industrial-heating-elements.html'; EH = 'Industrial Heating Elements'
HREF = ''.join(f'\n<link rel="alternate" hreflang="{d}" href="{SITE}{f}" />' for d, f in (('tr', S), ('en', E), ('x-default', S)))
q = [('Rezistans nedir?', 'Elektrik enerjisini ısıya çeviren ısıtıcı elemandır. Sanayide en yaygın tipi boru rezistanstır: metal borunun ortasında dirençli bir tel, telin çevresinde ısıyı ileten ama elektriği yalıtan bir dolgu bulunur.'),
     ('En doğru rezistans nasıl seçilir?', 'Önce neyin ısıtılacağına bakılır: sıvı için daldırma, hava için kanatlı, soğutucu için defrost, metal kalıp için fişek ya da kelepçe rezistans seçilir. Sonra güç, gerilim ve ölçü belirlenir.'),
     ('Rezistansın gücü nasıl hesaplanır?', 'Su için: litre x sıcaklık farkı x 1,163 / 1000 / saat = kW. Kanaldaki hava için: 0,34 x debi (m³/h) x sıcaklık artışı = W. Kapalı mekân için: hacim x yalıtım değeri x sıcaklık farkı x 1,16 = W.'),
     ('Rezistansın direnci kaç ohm olmalı?', 'Direnç, gerilimin karesinin güce bölünmesiyle bulunur. 220 V ve 1000 W için 48,4 ohm, 220 V ve 2000 W için 24,2 ohm eder.'),
     ('ISIŞAH hangi rezistansları üretiyor?', 'Flanşlı, daldırma, çubuk, kanatlı, defrost, fırın, fritöz, bulaşık makinesi, haşlama, ocak ve demiryolu rezistansları. Üretim 1982\'den beri Bursa\'dadır ve ISO 9001:2015 kalite sistemi altındadır.')]
hangi = [['Su ya da yağ tankı', 'Daldırma: dişli kafalı ya da flanşlı', '275 W - 10 kW', '<a href="flansli-daldirma-rezistans.html">Ölçüler</a>'],
         ['Havalandırma kanalı, santral', 'Kanatlı rezistans, kanal ısıtıcısı', '400 W - 3 kW (eleman)', '<a href="kanal-tipi-elektrikli-isitici.html">Ölçüler</a>'],
         ['Soğutucu, evaporatör', 'Defrost rezistansı', '220 W - 2 kW', '<a href="defrost-rezistansi.html">Ölçüler</a>'],
         ['Fırın, kurutma, genel hava', 'Çubuk rezistans', '300 W - 6 kW', '<a href="cubuk-rezistans.html">Ölçüler</a>'],
         ['Fritöz, konveksiyonel fırın, haşlama', 'Bükümlü mutfak rezistansı', '800 W - 3x3333 W', '<a href="endustriyel-mutfak-isiticilari.html">Ölçüler</a>'],
         ['Atölye, fabrika, sera', 'Fanlı elektrikli ısıtıcı', '3 - 30 kW', '<a href="elektrikli-fabrika-isitici.html">Hesaplayıcı</a>'],
         ['Demiryolu makası', 'Ray ve makas ısıtıcısı', '1 kW', '<a href="ray-makas-isiticisi.html">Bilgi</a>']]
g = basli('Ne ısıtacaksınız?', 'İşinize göre tip ve güç aralığı.', tablo('Uygulamaya göre rezistans seçimi', ['Isıtılacak yer', 'Uygun tip', 'Katalog gücü', 'Sayfa'], hangi))
g += basli('Başlıca tipler', 'Her tipin ölçü tablosu kendi sayfasında.', raf([R['flans'], R['cubuk'], R['defrost'],
    ('kanatli-u', 'Kanatlı rezistans', 'Hava ısıtma için; düz, U, S, spiral ve lamelli.', 'kanal-tipi-elektrikli-isitici.html', 'U bükümlü kanatlı rezistans'), R['mutfak'],
    ('kelepce', 'Kelepçe ve fişek', 'Katalogda ayrıca plaka, çene, PTC, quartz ve kablo rezistans vardır.', None, 'Kelepçe rezistanslar')], 3))
kaydet(S, yaz(S, 'Rezistans Çeşitleri: Hangi İş İçin Hangi Rezistans? | ISIŞAH',
    'Daldırma, çubuk, kanatlı, defrost, kelepçe ve fişek rezistans: farkları, güç aralıkları ve watt hesabı. İşinize uygun tipi tabloda bulun.', H,
    'Sıvı, hava, soğutucu ya da fırın: hangi iş için hangi rezistansın seçileceği tek tabloda.',
    ['Sanayide kullanılan başlıca rezistans tipleri daldırma, çubuk, kanatlı, defrost, kelepçe ve fişek rezistanstır. Doğru tipi, neyin ısıtılacağı belirler: sıvıya daldırma, akan havaya kanatlı, soğutucuya defrost rezistansı gerekir.',
     'Bu sayfa 1982\'den beri Bursa\'da rezistans üreten ISIŞAH\'ın katalog ölçülerine dayanır.'],
    g, q, 'assets/products/rezistans.webp', 'Farklı tip sanayi rezistansları, ISIŞAH', SANAYI, 'rezistans', head_extra=HREF,
    son_adim=ilgili('Diğer ürünler', [R['kanal'], R['mobil'], R['makas']])))

TIP = {'1" kafalı': '1" screw plug', '1 1/4" termowat, soketli': '1 1/4" with thermostat pocket', '1 1/4" bükümlü': '1 1/4" folded', '1 1/2" pot': '1 1/2" folded', '1 1/2" çift elemanlı': '1 1/2", 2 elements', '1 1/2" üç elemanlı': '1 1/2", 3 elements',
       '2" çift elemanlı': '2", 2 elements', '2" üç elemanlı': '2", 3 elements', 'Büyük üçgen flanşlı': 'Large triangular flange', 'Küçük üçgen flanşlı': 'Small triangular flange'}
BIC = {'Düz': 'Straight', 'U bükümlü': 'U shape', 'S bükümlü': 'S shape', 'Spiral': 'Spiral', 'U bükümlü, askılı': 'U shape with bracket', 'Lamelli, U': 'Plate fins, U', 'Lamelli, çift': 'Plate fins, double', 'Lamelli, tek yön': 'Plate fins, one-side terminals'}
nk = lambda x: x.replace(',', '.') if ',' in x else x.replace('10.000', '10,000')
ek = [[r[0], TIP[r[1]]] + [nk(x) for x in r[2:]] for r in kaf[:19]]
es = [[r[0], BIC[r[1]]] + [nk(x) for x in r[2:]] for r in OLCU['ser']]
qe = [('Who makes these heating elements?', 'ISIŞAH GROUP, a manufacturer in Bursa, Turkey, founded in 1982. Production runs under ISO 9001:2015. The stainless tube comes from the group\'s own brand, BORŞAH BORU.'),
      ('How do I size an immersion heater for water?', 'Power (kW) = litres x temperature rise (°C) x 1.163 / 1000 / hours. Heating 100 litres from 15 to 60 °C in one hour takes about 5.2 kW, plus tank losses.'),
      ('How do I size a duct heater?', 'Power (W) = 0.34 x air flow (m³/h) x temperature rise (°C). Heating 1000 m³/h by 20 °C takes about 6.8 kW.'),
      ('Do you make custom heating elements?', 'Yes. Flanged heaters, sleeve heating units and heating systems are designed to the project. Send a drawing or the medium, power, voltage and dimensions.'),
      ('What do you need for a quote?', 'The medium to be heated, power and voltage, tube diameter and length, connection type, and quantity. A photo or drawing of the existing part helps.')]
ge = basli('Main types', 'Standard range, with custom versions on request.', raf([
    ('ucgen-flans', 'Flanged and immersion', '1" to 2" screw plug and triangular flange, 275 W to 10 kW, 220 V and 380 V.', None, 'Immersion heater with triangular flange'),
    ('cubuk', 'Tubular (rod)', 'Ø6.25, Ø8.2 and Ø11.2 mm, 400-6000 mm, 300-6000 W, 220 V, M4 terminals.', None, 'Tubular rod heating elements'),
    ('kanatli-u', 'Finned', 'For air heating: straight, U, S, spiral and plate fin.', None, 'U shaped finned heating element'),
    ('defrost', 'Defrost', 'Ø6.25-11.2 mm, 400-4000 mm, 220-2000 W, 220 V, 600 mm cable.', None, 'Defrost heating elements with cable'),
    ('mutfak-halka', 'Commercial kitchen', 'Convection oven, fryer, dishwasher and pasta cooker elements.', None, 'Ring heating element for convection ovens'),
    ('kanal', 'Duct heaters', 'Finned elements in rectangular, round and AHU casings.', None, 'Electric duct heater')], 3))
ge += basli('Dimensions', 'Standard catalogue models.',
    tablo('Immersion heaters', ['Code', 'Type', 'Tube', 'Power (W)', 'Voltage (V)', 'A (mm)', 'B (mm)'], ek) +
    tablo('Finned heating elements', ['Code', 'Shape', 'Tube', 'Power (W)', 'Voltage (V)', 'A (mm)', 'B (mm)'], es) +
    '<p class="tablo-not">A is the immersed or overall length, B the width. Defrost elements give about 500 W per metre; Ø8.2 and Ø11.2 mm rod elements give 1000 W per metre.</p>')
sonE = bolum('<div class="pgcta"><a class="btn ghost sc" href="electric-heater-manufacturer-turkey.html">About ISIŞAH GROUP</a><a class="btn ghost sc" href="railway-heaters.html">Railway heaters</a></div>')
s, b = yaz(E, 'Industrial Heating Elements Manufacturer, Turkey | ISIŞAH',
    'Immersion, tubular, finned and defrost heating elements made in Bursa, Turkey since 1982. Dimension tables, power and voltage ranges, sizing formulas.', EH,
    'Immersion, tubular, finned and defrost heating elements, with dimension tables. Made in Bursa since 1982.',
    ['ISIŞAH makes industrial heating elements in Bursa, Turkey. The standard range covers immersion heaters from 275 W to 10 kW, tubular rod elements up to 6 metres, finned elements for air heating and defrost elements for refrigeration.',
     'This page lists standard dimensions and the formulas used to size a heater. Custom versions are designed to the project.'],
    ge, qe, 'assets/products/rezistans.webp', 'Industrial heating elements made by ISIŞAH', ('Heater manufacturer in Turkey', 'electric-heater-manufacturer-turkey.html'), head_extra=HREF, dil='en', son_adim=sonE)
from importlib import util as _u
_sp = _u.spec_from_file_location('en', ROOT/'tools/build-en-pages.py'); _en = _u.module_from_spec(_sp); _sp.loader.exec_module(_en)
(ROOT/E).write_text(_en.to_en(s), encoding='utf-8'); boyut.append(b)

for slug, t, d in boyut:
    print(f'{slug}: title={t} desc={d}' + ('  !! title uzun' if t > 62 else '') + ('  !! desc uzun' if d > 158 else ''))
