# ISISAH eski WordPress kilidi (3 Eki 2026). Hiçbir şey silmez; sadece izin değiştirir.
# python3 server/lock.py lock    -> eski izinleri lock-state.json a yazar, hepsini 000 yapar
# python3 server/lock.py unlock  -> lock-state.json daki eski izinleri geri yükler
import os
import ftplib, netrc, json, sys, re
n = netrc.netrc(os.path.expanduser('~/.isisah-ftp.netrc'))
user, _, pw = n.authenticators('ftp.isisah.com.tr')
f = ftplib.FTP_TLS(timeout=60, encoding='latin-1'); f.connect('clpl2.birhost.net'); f.login(user, pw); f.prot_p()
MODE = sys.argv[1]  # 'lock' or 'unlock'
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lock-state.json')
def perms(dirpath, name):
    lines = []; f.retrlines(f'LIST -a {dirpath}', lines.append)
    for l in lines:
        parts = l.split(None, 8)
        if len(parts) == 9 and parts[8] == name: return parts[0]
    return None
def octal(p):
    v = 0
    for i, c in enumerate(p[1:10]):
        if c != '-': v |= 1 << (8 - i)
    return format(v, '03o')
if MODE == 'lock':
    # ikinci kez kilitlemek eski izinleri 000 ile ezer ve geri dönüşü imkânsız kılar
    if os.path.exists(STATE): sys.exit('lock-state.json zaten var: önce unlock çalıştır (ya da dosyayı bilerek taşı).')
    dirs = ['wp-admin', 'wp-includes', 'wp-content', 'english', 'yedek', 'tr', 'market', 'ebulten', 'endustriyel', 'turkish', 'isisah.com.tr']
    lines = []; f.retrlines('LIST -a /httpdocs', lines.append)
    files = [l.split(None, 8)[8] for l in lines if l.startswith('-') and re.search(r'\.php$|^(isisah|boru)\.zip$|^error_log$|^readme\.html$|^license\.txt$', l.split(None, 8)[8])]
    targets = [('/httpdocs', d) for d in dirs] + [('/httpdocs', x) for x in files] + [('/', 'system_.php')]
    state = []
    for d, name in targets:
        p = perms(d, name)
        if not p: print('skip (missing)', d, name); continue
        old = octal(p); path = f'{d.rstrip("/")}/{name}'
        f.sendcmd(f'SITE CHMOD 000 {path}')
        state.append({'path': path, 'old': old}); print('locked', path, old, '-> 000')
    json.dump(state, open(STATE, 'w'), indent=1)
else:
    for s in json.load(open(STATE)):
        f.sendcmd(f"SITE CHMOD {s['old']} {s['path']}"); print('restored', s['path'], s['old'])
f.quit()
