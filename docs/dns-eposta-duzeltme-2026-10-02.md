# isisah.com.tr — DNS ve e-posta düzeltmeleri (2 Ekim 2026)

## Yapıldı (sunucu tarafı, FTP ile)

- **HTTP → HTTPS 301** canlıda. `httpdocs/.htaccess` başına kural eklendi (repo: `server/htaccess`).
  Eski dosyanın yedeği sunucuda `httpdocs/.htaccess.bak-2026-10-02`, repoda `server/htaccess.orig-2026-10-02`.
  Geri alma: yedeği `.htaccess` adıyla geri yükle.
- Aynı kural **www → isisah.com.tr** yönlendirmesini de yapıyor. Sunucu www'yi zaten tanıyor ve SSL
  sertifikası `*.isisah.com.tr` olduğu için www'yi kapsıyor. Eksik olan yalnızca DNS kaydı (aşağıda).

## DNS paneline eklenecek 3 kayıt

DNS Birhost'ta (NS: uludag/yildirim.birhost.net). Plesk → Domains → isisah.com.tr → **DNS Settings**,
ya da Birhost müşteri paneli. Panele erişim yoksa en alttaki destek metnini Birhost'a gönder.

| Tür | Ad (host) | Değer | TTL |
|---|---|---|---|
| CNAME | `www` | `isisah.com.tr.` | 3600 |
| TXT | `_dmarc` | `v=DMARC1; p=none; rua=mailto:info@isisah.com.tr; fo=1` | 3600 |
| CNAME ×2 | `selector1._domainkey`, `selector2._domainkey` | Microsoft 365'in verdiği değerler (aşağıdaki adım) | 3600 |

Dokunulmayacaklar: MX (`isisah-com-tr.mail.protection.outlook.com`), SPF (`v=spf1 include:spf.protection.outlook.com -all`),
`autodiscover`, `MS=` ve `google-site-verification` TXT kayıtları. Bunlar doğru.

### DKIM değerlerini almak (Microsoft 365 yöneticisi yapar)

1. https://security.microsoft.com/authentication?viewid=DKIM adresine yönetici hesabıyla gir.
2. Listeden **isisah.com.tr**'yi seç.
3. "Create DKIM keys" (veya "DKIM anahtarları oluştur") → ekranda iki CNAME çıkar. Bunları DNS'e ekle.
4. DNS yayıldıktan sonra (birkaç saat) aynı ekranda **"Sign messages for this domain with DKIM signatures"** anahtarını **Aç**.

### DMARC'ı sıkılaştırmak (4 hafta sonra)

İlk ay `p=none` kalır; sadece rapor toplar, hiçbir maili engellemez. Raporlar info@ adresine XML ek olarak gelir.
DKIM açıldıktan ~4 hafta sonra raporlarda yabancı gönderen yoksa kaydı şuna çevir:
`v=DMARC1; p=quarantine; rua=mailto:info@isisah.com.tr; fo=1`

## Kontrol

```bash
dig +short www.isisah.com.tr
dig +short TXT _dmarc.isisah.com.tr
dig +short CNAME selector1._domainkey.isisah.com.tr
curl -sI http://www.isisah.com.tr/ | grep -i location
```

## Birhost destek talebi (kopyala-gönder)

> Konu: isisah.com.tr DNS kaydı ekleme talebi
>
> Merhaba, isisah.com.tr alan adımızın DNS bölgesine aşağıdaki kayıtların eklenmesini rica ederiz:
>
> 1. CNAME — www → isisah.com.tr.
> 2. TXT — _dmarc → v=DMARC1; p=none; rua=mailto:info@isisah.com.tr; fo=1
> 3. CNAME — selector1._domainkey → (Microsoft 365 değeri)
> 4. CNAME — selector2._domainkey → (Microsoft 365 değeri)
>
> Mevcut MX, SPF ve autodiscover kayıtlarına dokunulmamasını rica ederiz. Ayrıca DNS panelimize
> (Plesk DNS Settings) erişim bilgilerini de iletebilirseniz sonraki değişiklikleri kendimiz yapabiliriz.
> Teşekkürler.

(3. ve 4. satırdaki değerleri Microsoft 365 ekranından alıp metne yapıştır; yoksa önce 1 ve 2'yi gönder.)
