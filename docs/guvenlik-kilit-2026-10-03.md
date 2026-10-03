# isisah.com.tr — eski WordPress kilidi (3 Ekim 2026)

Canlı site statik HTML. 2018'den kalan WordPress (PHP 5.6) ve eski siteler **silinmedi, kilitlendi**.

## İki katman

1. **`httpdocs/.htaccess`** (repo: `server/htaccess`): `httpdocs` altında hiçbir PHP/CGI/script çalışmaz;
   zip, sql, log, yedek, gizli (`.` ile başlayan) dosyalar indirilemez; `wp-admin`, `wp-includes`,
   `wp-content`, `wp-json`, `yedek`, `cgi-bin` 404 verir; `/english` ana sayfaya yönlenir.
2. **İzin 000** (`server/lock.py`): `.htaccess` atlatılsa bile PHP bu dosyaları okuyamaz.
   Kilitli 32 öğe ve eski izinleri: `server/lock-state.json`. Ev dizinindeki 2008 tarihli spam-mailer
   arka kapısı `/system_.php` da (web'e açık değildi) 000 yapıldı.

Geri alma: `python3 server/lock.py unlock` (eski izinleri geri yükler), `.htaccess` için
`server/htaccess.orig-2026-10-02`. `lock` iki kez çalıştırılamaz (kaydı ezmesin diye).

## Doğrulama (3 Ekim)

- Sitenin 71 URL'si 200.
- 49 saldırı yolu: 403 ×34, 404 ×4, 401 ×5 (Plesk şifreli dizinler, içerik zaten 000),
  307 ×3 (wp-login → Imunify360 captcha), 400 ×1; `?rest_route` statik ana sayfayı döner.
- `httpdocs` dışında da kilitlenmemiş script yok (FTP ağacı, 9.657 kayıt).
- Dışarıdan kapalı portlar: 22, 3306, 5432, 2083, 10000. Açık: 21 (FTP), 8443/8880 (Plesk, host yönetir).

## Log incelemesi (Haziran–3 Ekim)

xmlrpc kaba kuvvet denemeleri var. Başarılı wp-login (POST 302) ya da oturumlu wp-admin erişimi yok.
Tek tuhaf kayıt: 3 Ağu, 191.102.165.79, xmlrpc POST 796 bayt; ardından bir şey yok.

## Deploy artık FTPS

`tools/deploy-ftp.sh` ve GitHub Actions `--ssl-reqd` ile `clpl2.birhost.net`'e bağlanır (sertifika bu adla
geçerli). `~/.isisah-ftp.netrc`'de `machine clpl2.birhost.net` satırı olmalı.

## İnsan yapmalı

- FTP şifresini değiştir (yıllarca düz FTP ile gitti). Sonra netrc + GitHub secret `FTP_PASS` güncelle.
- Plesk/Birhost paneli ve Microsoft 365 için iki adımlı doğrulama.
- DNS kayıtları: `docs/dns-eposta-duzeltme-2026-10-02.md`.
