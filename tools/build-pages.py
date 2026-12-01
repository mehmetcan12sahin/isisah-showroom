#!/usr/bin/env python3
# Kurumsal alt sayfaları (hakkimizda.html, vizyon-misyon.html) — ortak iskelet: tools/pagegen.py
# index.html'in CSS'i değişince yeniden çalıştır: python3 tools/build-pages.py
import pathlib
from pagegen import ROOT, page, ORG

# ---------------- HAKKIMIZDA ----------------
hak_body = '''
<section class="stats" style="margin-top:30px">
  <div class="wrap">
    <div class="stat reveal"><div class="n grad-text" data-count="44" data-suffix=" yıl">44 yıl</div><div class="k">Kesintisiz Üretim</div></div>
    <div class="stat reveal" data-d="1"><div class="n grad-text" data-count="3" data-suffix=" marka">3 marka</div><div class="k">Tek Çatı Altında</div></div>
    <div class="stat reveal" data-d="2"><div class="n grad-text" data-count="8">8</div><div class="k">Ürün Gamı · Mutfaktan Savunmaya</div></div>
    <div class="stat reveal" data-d="3"><div class="n grad-text">DOSAB</div><div class="k">Türkiye'de Üretim</div></div>
  </div>
</section>

<section class="pad" style="padding-top:90px">
  <div class="wrap two">
    <div class="prose reveal">
      <h2>Kuruluş ve gelişim</h2>
      <p>ISIŞAH markası, 1982 yılında çeşitli endüstri kolları için sanayi tipi rezistansların üretimini ve satışını yapmak amacıyla kurulmuştur. 1995 yılında kurduğu entegre tesis ile elektrikli ev aletleri için seri üretime başlamıştır. 2003 yılında sanayi tipi endüstriyel üretim için ayrı bir tesis oluşturulmuş; seri üretimden tamamen bağımsız, özel üretime yönelik çalışmalar yürütülmüştür.</p>
      <p>2011 yılı itibariyle ISIŞAH GROUP çatısı altında yeniden yapılanan grup, bugün <b>ISIŞAH ENDÜSTRİYEL</b> (sanayi tipi rezistans ve ısıtma sistemleri), <b>BORŞAH BORU</b> (paslanmaz çelik boru) ve <b>SALMEX</b> (ısı eşanjörleri) markalarıyla üretim yapmaktadır.</p>
      <p>Türkiye'nin köklü ısıtma üreticilerinden biri olarak ISIŞAH, elektrikli ev aletlerine yönelik ve çeşitli endüstri grupları için ısıtma sistemlerini ISO 9001:2015 kalite yönetim sistemi altında üretmeyi kendine prensip edinmiştir.</p>
      <div class="badges">
        <span>Kuruluş<b>1982</b></span><span>Merkez<b>DOSAB · Bursa</b></span><span>Kalite<b>ISO 9001:2015</b></span><span>Marka<b>3</b></span>
      </div>
    </div>
    <div class="reveal" data-d="2">
      <h2 style="font-size:1.6rem;margin-bottom:10px">Tarihçe</h2>
      <div class="about" style="display:block"><div class="time">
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

<section class="pad" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head reveal"><h2>Üretimden kareler.</h2><p>DOSAB Bursa tesislerimizden · robotlu eşanjör hattı, profil hattı ve test istasyonu.</p></div>
    <div class="kareler reveal">
      <figure><img src="assets/img/uretim-k1.webp" alt="Robotlu üretim hücresi" loading="lazy" decoding="async" width="1200" height="675"><figcaption>Robotlu Hat</figcaption></figure>
      <figure><img src="assets/img/uretim-k2.webp" alt="Profil şekillendirme hattı" loading="lazy" decoding="async" width="1200" height="675"><figcaption>Şekillendirme</figcaption></figure>
      <figure><img src="assets/img/uretim-k3.webp" alt="Sızdırmazlık test istasyonu" loading="lazy" decoding="async" width="1200" height="675"><figcaption>Test İstasyonu</figcaption></figure>
    </div>
    <div class="pgcta reveal" style="margin-top:22px"><a class="btn ghost" href="fabrika.html">Fabrika turuna çık <span>→</span></a></div>
  </div>
</section>

<section class="pad" style="padding-top:0">
  <div class="wrap">
    <div class="two">
      <div class="prose reveal">
        <h2>Yönetimden</h2>
        <p>ISIŞAH A.Ş., 1982 yılında çeşitli endüstri kolları için sanayi tipi rezistansların üretimini ve pazarlamasını yapmak için kurulmuştur.</p>
        <div class="quote">Şirketimiz bugün sahip olduğu gücünü kalite sisteminin varlığına, sektördeki tecrübe ve birikimine, yerel sermaye ile kurulmuş köklü bir üretici olmasına, müşterilerimizde oluşmuş marka güvenine, insan ve sisteme dayalı düşünce yapımıza, köklü geçmişimize, piyasadaki itibarımıza, yüksek kaliteli makine parkımıza, gelişmiş altyapı ve donanımımıza borçludur.
          <footer>Mehmet Şahin · Yönetim Kurulu Başkanı</footer></div>
      </div>
      <div class="prose reveal" data-d="2">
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

<section class="pad" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head reveal"><h2>Belgelerimiz.</h2><p>ISIŞAH GROUP, 2004\'ten bu yana ISO 9001 (bugün TS EN ISO 9001:2015) kalite yönetim sistemi belgesine; ürünlerinde TSE (1988), VDE / DIN EN (Almanya, 1997), UL (ABD, 2010) ve CE (EN 60204-1) uygunluk belgelerine sahiptir ve RoHS uyumlu malzeme kullanır.</p></div>
    <div class="railcols reveal" style="margin-top:0">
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
    <div class="pgcta reveal">
      <a class="btn" href="vizyon-misyon.html">Vizyonumuz &amp; Misyonumuz <span>→</span></a>
      <a class="btn ghost" href="urunler.html">3B Showroom</a>
      <a class="btn ghost" href="fabrika.html">Fabrika Turu</a>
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
    '<img src="assets/img/bina-gece-3marka.webp" alt="ISIŞAH GROUP merkez binası · üç marka, DOSAB Bursa" width="1600" height="905" fetchpriority="high"><span class="tag">ISIŞAH GROUP · DOSAB Bursa</span>'), encoding='utf-8')

# ---------------- VİZYON & MİSYON ----------------
viz_body = '''
<section class="pad" style="padding-top:40px">
  <div class="wrap two">
    <div class="vmbox reveal" style="--bc:var(--emb1)">
      <h2>Vizyonumuz</h2>
      <p>Müşterilerimizi, çalışanlarımızı ve bayilerimizi memnun eden global bir şirket olmak.</p>
    </div>
    <div class="vmbox reveal" data-d="2" style="--bc:var(--ele1)">
      <h2>Misyonumuz</h2>
      <p>Elektrikli ev aletleri ve çeşitli endüstri grupları için ısıtma sistemlerini ISO 9001:2015 kalite yönetim sistemi altında üretmek; müşterimize şirket ortağımız gibi davranmak.</p>
    </div>
  </div>
</section>

<section class="pad" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head reveal"><h2>Markalarımız.</h2></div>
    <div class="logorow reveal">
      <a data-b="isisah" href="index.html#marka=isisah"><img src="assets/catalog/logo-isisah.webp" alt="ISIŞAH ENDÜSTRİYEL"><span>Rezistans &amp; Isıtma Sistemleri</span></a>
      <a data-b="borsah" href="index.html#marka=borsah"><img src="assets/catalog/logo-borsah.webp" alt="BORŞAH BORU"><span>Paslanmaz Çelik Boru</span></a>
      <a data-b="salmex" href="index.html#marka=salmex"><img src="assets/catalog/logo-salmex.webp" alt="SALMEX"><span>Isı Eşanjörleri</span></a>
    </div>
  </div>
</section>

<section class="pad" style="padding-top:0">
  <div class="wrap">
    <div class="prose reveal" style="max-width:900px;margin:0 auto">
      <h2>Kalite, İSG ve Çevre Politikamız</h2>
      <ul>
        <li>Süreçlerimizde TS EN ISO 9001:2015 kalite yönetim sistemine, iş sağlığı-güvenliği ve çevre mevzuatına uyarız.</li>
        <li>Çalışanlarımıza kalite, çevre ve iş sağlığı-güvenliği eğitimleri düzenleriz.</li>
      </ul>
      <h3 style="margin-top:30px">Politikanın üründeki karşılığı</h3>
      <ul>
        <li><span><b>BORŞAH paslanmaz boru:</b> Ø6-42 mm çap, 0,35-2 mm et kalınlığı; standart borular 70-300 bar test basıncında 9 kalite kontrol adımından geçer. Tavlı ve kangal borular 100-400 m kangal hâlinde, 100 bar testle teslim edilir.</span></li>
        <li><span><b>SALMEX sarmal eşanjör:</b> borular DOSAB'daki robotlu hatta işlenir; her ünite hat çıkışında sızdırmazlık testinden geçer.</span></li>
        <li><span><b>Demiryolu ısıtıcıları:</b> AISI 304 / AISI 316 paslanmaz sac, cam elyaf izoleli alev geciktirici 3GKW / 4GKW kablo, her ünitede çift kademeli termostat koruması; şok ve vibrasyon testli, yüksek gerilim izolasyonlu.</span></li>
        <li><span><b>Ray ve makas ısıtıcısı:</b> 1000 W / 230 V; karlı ve düşük sıcaklıkta makasın donmasını önler.</span></li>
        <li><span><b>Uygunluk:</b> ürünlerde CE (EN 60204-1) uygunluğu ve RoHS uyumlu malzeme.</span></li>
      </ul>
      <div class="pgcta">
        <a class="btn" href="hakkimizda.html">Hakkımızda <span>→</span></a>
        <a class="btn ghost" href="urunler.html">3B Showroom</a>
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
    'ISIŞAH GROUP · Kurumsal', 'Vizyonumuz &amp;<br>Misyonumuz.',
    '1982\'den beri Bursa DOSAB\'da, ISO 9001:2015 belgeli üretim.',
    viz_body, viz_ld,
    '<img src="assets/img/salmex-hat.webp" alt="SALMEX robotlu eşanjör üretim hattı" loading="eager" width="1800" height="1013"><span class="tag">DOSAB Bursa · Robotlu Hat</span>'), encoding='utf-8')
print('hakkimizda.html', (ROOT/'hakkimizda.html').stat().st_size//1024, 'KB |', 'vizyon-misyon.html', (ROOT/'vizyon-misyon.html').stat().st_size//1024, 'KB')
