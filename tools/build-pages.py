#!/usr/bin/env python3
# Kurumsal alt sayfaları (hakkimizda.html, vizyon-misyon.html) — ortak iskelet: tools/pagegen.py
# index.html'in CSS'i değişince yeniden çalıştır: python3 tools/build-pages.py
import pathlib
from pagegen import ROOT, page, ORG

# ---------------- HAKKIMIZDA ----------------
hak_body = '''

<section class="pad">
  <div class="wrap two">
    <div class="prose">
      <h2>Kuruluş ve gelişim</h2>
      <p>ISIŞAH markası, 1982 yılında çeşitli endüstri kolları için sanayi tipi rezistansların üretimini ve satışını yapmak amacıyla kurulmuştur. 1995 yılında kurduğu entegre tesis ile elektrikli ev aletleri için seri üretime başlamıştır. 2003 yılında sanayi tipi endüstriyel üretim için ayrı bir tesis oluşturulmuş; seri üretimden tamamen bağımsız, özel üretime yönelik çalışmalar yürütülmüştür.</p>
      <p>2011 yılı itibariyle ISIŞAH GROUP çatısı altında yeniden yapılanan grup, bugün <b>ISIŞAH ENDÜSTRİYEL</b> (sanayi tipi rezistans ve ısıtma sistemleri), <b>BORŞAH BORU</b> (paslanmaz çelik boru) ve <b>SALMEX</b> (ısı eşanjörleri) markalarıyla üretim yapmaktadır.</p>
      <p>Türkiye'nin köklü ısıtma üreticilerinden biri olarak ISIŞAH, elektrikli ev aletlerine yönelik ve çeşitli endüstri grupları için ısıtma sistemlerini ISO 9001:2015 kalite yönetim sistemi altında üretmeyi kendine prensip edinmiştir.</p>
      <div class="badges">
        <span>Kuruluş<b>1982</b></span><span>Merkez<b>DOSAB · Bursa</b></span><span>Kalite<b>ISO 9001:2015</b></span><span>Marka<b>3</b></span>
      </div>
    </div>
    <div >
      <h2>Tarihçe</h2>
      <div class="about"><div class="time">
        <div class="row"><span class="yr">1982</span><span class="tx">Sanayi tipi rezistans üretimi için kuruluş.</span></div>
        <div class="row"><span class="yr">1986</span><span class="tx">İlk demiryolu projesi: TÜVASAŞ yolcu vagonu ısıtma üniteleri.</span></div>
        <div class="row"><span class="yr">1988</span><span class="tx">TSE · Türk Standartlarına Uygunluk Belgesi.</span></div>
        <div class="row"><span class="yr">1995</span><span class="tx">Entegre tesis; elektrikli ev aletleri için seri üretime geçiş.</span></div>
        <div class="row"><span class="yr">1997</span><span class="tx">VDE · DIN EN normlarına uygunluk sertifikaları (Almanya).</span></div>
        <div class="row"><span class="yr">2003</span><span class="tx">Sanayi tipi özel üretim için ayrı tesis.</span></div>
        <div class="row"><span class="yr">2004</span><span class="tx">TS EN ISO 9001 kalite sistem belgesi.</span></div>
        <div class="row"><span class="yr">2010</span><span class="tx">UL · ABD standartlarına uygunluk sertifikası.</span></div>
        <div class="row"><span class="yr">2011</span><span class="tx">ISIŞAH GROUP çatısı altında yeniden yapılanma.</span></div>
      </div></div>
    </div>
  </div>
</section>

<section class="pad">
  <div class="wrap">
    <div class="sec-head"><h2>Üretimden kareler</h2><p>DOSAB Bursa tesislerimizden: robotlu eşanjör hattı, profil hattı ve test istasyonu.</p></div>
    <div class="kareler">
      <figure><img src="assets/img/uretim-k1.webp" alt="Robotlu üretim hücresi" loading="lazy" decoding="async" width="1200" height="675"><figcaption>Robotlu hat</figcaption></figure>
      <figure><img src="assets/img/uretim-k2.webp" alt="Profil şekillendirme hattı" loading="lazy" decoding="async" width="1200" height="675"><figcaption>Şekillendirme</figcaption></figure>
      <figure><img src="assets/img/uretim-k3.webp" alt="Sızdırmazlık test istasyonu" loading="lazy" decoding="async" width="1200" height="675"><figcaption>Test istasyonu</figcaption></figure>
    </div>
    <div class="pgcta"><a class="btn ghost" href="fabrika.html">Fabrika turuna çık</a></div>
  </div>
</section>

<section class="pad">
  <div class="wrap">
    <div class="two">
      <div class="prose">
        <h2>Yönetimden</h2>
        <p>ISIŞAH A.Ş., 1982 yılında çeşitli endüstri kolları için sanayi tipi rezistansların üretimini ve pazarlamasını yapmak için kurulmuştur.</p>
        <div class="quote">Şirketimiz bugün sahip olduğu gücünü kalite sisteminin varlığına, sektördeki tecrübe ve birikimine, yerel sermaye ile kurulmuş köklü bir üretici olmasına, müşterilerimizde oluşmuş marka güvenine, insan ve sisteme dayalı düşünce yapımıza, köklü geçmişimize, piyasadaki itibarımıza, yüksek kaliteli makine parkımıza, gelişmiş altyapı ve donanımımıza borçludur.
          <footer>Mehmet Şahin · Yönetim Kurulu Başkanı</footer></div>
      </div>
      <div class="prose">
        <h2>İnovasyon ve Ar-Ge</h2>
        <p><b>Tasarım politikamız:</b> Müşterilerin ihtiyaç ve beklentilerine göre özgün, fonksiyonel modelleri kendi tasarım ekibimizle tasarlamak.</p>
        <p><b>Ar-Ge politikamız:</b></p>
        <ul>
          <li>Modelleri CAD sistemiyle üretime hazırlamak.</li>
          <li>Müşterilerden gelen istek ve talepleri, teknik ekibimizle sahada sistem analizi yaparak çözüme dönüştürmek.</li>
        </ul>
        <p><b>Ar-Ge çalışmaları:</b> Türkiye'de ilk defa mobil elektrikli ısıtma ünitelerinde patentli ürünler üretilmiştir. Türkiye'de ilk defa yerli imalat olarak patentli infrared teknolojili oto boya kurutma ünitesi (BOYKUR) üretilmiştir.</p>
      </div>
    </div>
  </div>
</section>

<section class="pad">
  <div class="wrap">
    <div class="sec-head"><h2>Belgelerimiz</h2><p>ISIŞAH GROUP, 2004\'ten bu yana ISO 9001 (bugün TS EN ISO 9001:2015) kalite yönetim sistemi belgesine; ürünlerinde TSE (1988), VDE / DIN EN (Almanya, 1997), UL (ABD, 2010) ve CE (EN 60204-1) uygunluk belgelerine sahiptir ve RoHS uyumlu malzeme kullanır.</p></div>
    <div class="railcols">
      <div class="railbox"><h3>Sistem standardı</h3><ul>
        <li>TS EN ISO 9001:2015 Kalite Yönetim Sistemi (ISO 9001 belgeli: 2004'ten beri)</li>
        <li>Entegre Kalite, Çevre ve İş Sağlığı-Güvenliği yönetim sistemi politikası</li>
      </ul></div>
      <div class="railbox"><h3>Ürün standardı</h3><ul>
        <li>TSE · Türk Standartlarına Uygunluk Belgesi (1988'den beri)</li>
        <li>CE · Avrupa Birliği uygunluğu; EN 60204-1 uygunluk</li>
        <li>VDE · DIN EN normlarına uygunluk sertifikaları, Almanya (1997'den beri)</li>
        <li>UL · ABD UL standartlarına uygunluk sertifikası (2010'dan beri)</li>
        <li>RoHS uyumlu malzeme kullanımı</li>
      </ul></div>
    </div>
    <div class="pgcta">
      <a class="btn" href="vizyon-misyon.html">Vizyonumuz ve misyonumuz</a>
      <a class="btn ghost" href="urunler.html">3B showroom</a>
      <a class="btn ghost" href="fabrika.html">Fabrika turu</a>
      <a class="btn ghost" href="index.html#iletisim">İletişim</a>
    </div>
  </div>
</section>
'''
hak_ld = '{"@context":"https://schema.org","@type":"AboutPage","name":"Hakkımızda · ISIŞAH GROUP","url":"https://isisah.com.tr/hakkimizda.html","mainEntity":'+ORG+'}'
(ROOT/'hakkimizda.html').write_text(page('hakkimizda.html',
    'Hakkımızda: 1982\'den Bugüne Bursa\'da Isıtma Üretimi | ISIŞAH',
    'ISIŞAH GROUP: 1982 kuruluş, 1995 entegre tesis, 2011 grup yapısı. Rezistans, paslanmaz boru ve eşanjör markaları; TSE, VDE, UL ve ISO 9001:2015 belgeleri.',
    'ISIŞAH GROUP · 1982\'den bugüne', 'Hakkımızda.',
    '1982\'den beri Bursa DOSAB\'da: ISIŞAH (rezistans), BORŞAH (paslanmaz boru) ve SALMEX (ısı eşanjörü).',
    hak_body, hak_ld,
    '<img src="assets/img/fabrika-genel.webp" alt="ISIŞAH GROUP üretim tesisi, DOSAB Bursa" width="1400" height="788" fetchpriority="high">'), encoding='utf-8')

# ---------------- VİZYON & MİSYON ----------------
viz_body = '''
<section class="pad">
  <div class="wrap two">
    <div class="vmbox">
      <h2>Vizyonumuz</h2>
      <p>Müşterilerimizi, çalışanlarımızı ve bayilerimizi memnun eden global bir şirket olmak.</p>
    </div>
    <div class="vmbox">
      <h2>Misyonumuz</h2>
      <p>Elektrikli ev aletleri ve çeşitli endüstri grupları için ısıtma sistemlerini ISO 9001:2015 kalite yönetim sistemi altında üretmek; müşterimize şirket ortağımız gibi davranmak.</p>
    </div>
  </div>
</section>

<section class="pad">
  <div class="wrap">
    <div class="sec-head"><h2>Markalarımız</h2></div>
    <div class="logorow">
      <a data-b="isisah" href="index.html#marka=isisah"><img src="assets/img/logo-isisah.svg" alt="ISIŞAH ENDÜSTRİYEL" width="172" height="64"><span>Rezistans ve ısıtma sistemleri</span></a>
      <a data-b="borsah" href="index.html#marka=borsah"><img src="assets/img/logo-borsah.svg" alt="BORŞAH BORU" width="138" height="64"><span>Paslanmaz çelik boru</span></a>
      <a data-b="salmex" href="index.html#marka=salmex"><img src="assets/img/logo-salmex-koyu.webp" alt="SALMEX" width="224" height="64"><span>Isı eşanjörleri</span></a>
    </div>
  </div>
</section>

<section class="pad">
  <div class="wrap">
    <div class="prose">
      <h2>Kalite, İSG ve Çevre Politikamız</h2>
      <ul>
        <li>Süreçlerimizde TS EN ISO 9001:2015 kalite yönetim sistemine, iş sağlığı-güvenliği ve çevre mevzuatına uyarız.</li>
        <li>Çalışanlarımıza kalite, çevre ve iş sağlığı-güvenliği eğitimleri düzenleriz.</li>
      </ul>
      <h3 class="arabas">Politikanın üründeki karşılığı</h3>
      <ul>
        <li><span><b>BORŞAH paslanmaz boru:</b> Ø6-42 mm çap, 0,35-2 mm et kalınlığı; standart borular 70-300 bar test basıncında 9 kalite kontrol adımından geçer. Tavlı ve kangal borular 100-400 m kangal hâlinde, 100 bar testle teslim edilir.</span></li>
        <li><span><b>SALMEX sarmal eşanjör:</b> borular DOSAB'daki robotlu hatta işlenir; her ünite hat çıkışında sızdırmazlık testinden geçer.</span></li>
        <li><span><b>Demiryolu ısıtıcıları:</b> AISI 304 / AISI 316 paslanmaz sac, cam elyaf izoleli alev geciktirici 3GKW / 4GKW kablo, her ünitede çift kademeli termostat koruması; şok ve vibrasyon testli, yüksek gerilim izolasyonlu.</span></li>
        <li><span><b>Ray ve makas ısıtıcısı:</b> 1000 W / 230 V; karlı ve düşük sıcaklıkta makasın donmasını önler.</span></li>
        <li><span><b>Uygunluk:</b> ürünlerde CE (EN 60204-1) uygunluğu ve RoHS uyumlu malzeme.</span></li>
      </ul>
      <div class="pgcta">
        <a class="btn" href="hakkimizda.html">Hakkımızda</a>
        <a class="btn ghost" href="urunler.html">3B showroom</a>
        <a class="btn ghost" href="index.html#iletisim">İletişim</a>
      </div>
    </div>
  </div>
</section>
'''
viz_ld = '{"@context":"https://schema.org","@type":"WebPage","name":"Vizyonumuz ve Misyonumuz · ISIŞAH GROUP","url":"https://isisah.com.tr/vizyon-misyon.html","about":'+ORG+'}'
(ROOT/'vizyon-misyon.html').write_text(page('vizyon-misyon.html',
    'Vizyon, Misyon ve Kalite Politikası | ISIŞAH GROUP Bursa',
    'ISIŞAH GROUP vizyon, misyon ve kalite-İSG-çevre politikası: rezistans, paslanmaz boru ve ısı eşanjörü üretimi, ISO 9001:2015 belgeli, Bursa DOSAB.',
    'ISIŞAH GROUP · Kurumsal', 'Vizyonumuz ve<br>Misyonumuz.',
    '1982\'den beri Bursa DOSAB\'da, ISO 9001:2015 belgeli üretim.',
    viz_body, viz_ld,
    '<img src="assets/img/salmex-hat.webp" alt="SALMEX robotlu eşanjör üretim hattı" loading="eager" width="1800" height="1013">'), encoding='utf-8')
print('hakkimizda.html', (ROOT/'hakkimizda.html').stat().st_size//1024, 'KB |', 'vizyon-misyon.html', (ROOT/'vizyon-misyon.html').stat().st_size//1024, 'KB')
