// SALMEX premix yoğuşmalı eşanjör hücresi — kaydırmayla parçalarına ayrılan foto-gerçekçi görünüm.
// Kaynak: ChatGPT (GPT Image) ile üretilmiş patlatılmış görsel, 7 saydam katmana kesildi (assets/img/xpl/).
// Katmanlar 1672×941'lik "dünya" koordinatında durur; birleşik hâlde iç içe geçer, kaydırdıkça ayrılır.
// Geniş ekranda ilerlemeyi kaydırma verir. Dokunmatik ve dar ekranda sabitleme yok: hücre bir kez kendiliğinden
// ayrılır, sonra çubukla açılıp kapanır; durunca çizim de durur (iPhone Safari sabitli sahnede takılıyor).
// İlerleme p (0..1): 0–0.12 birleşik, 0.12–0.62 ayrılma, 0.66–0.86 ısı yolu, sonrası CTA.

const sec = document.getElementById('patlatma');
const stage = sec.querySelector('.xpl-stage');
const host = document.getElementById('xplFoto');
const labelsEl = document.getElementById('xplLabels');
const linesEl = document.getElementById('xplLines');
const kol = document.getElementById('xplKol');
const barEl = document.getElementById('xplBar');
const ctaEl = sec.querySelector('.xpl-cta');
const steps = [...sec.querySelectorAll('.xpl-steps li')];
const REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches;
const DAR = matchMedia('(max-width:900px),(hover:none),(pointer:coarse)');

// x,y,w,h: katmanın ayrılmış hâldeki yeri (kaynak görsel pikseli); dy: birleşik hâlde aşağı kayma;
// a: etiket çizgisinin değdiği nokta. Çizim sırası LAYERS'ta.
const PARTS = [
  { id: 'elektrot',  t: 'Ateşleme elektrodu',                d: 'Kıvılcımı çakar ve alevin varlığını denetler.',                     x: 797, y: 4,   w: 67,  h: 104, dy: 460, delay: 0.00, a: [846, 38] },
  { id: 'kapak',     t: 'Alüminyum döküm brülör kapağı',     d: 'Fan girişinden gelen gaz-hava karışımını hücreye dağıtır.',         x: 670, y: 108, w: 345, h: 129, dy: 380, delay: 0.06, a: [984, 168] },
  { id: 'conta',     t: 'Sızdırmazlık contası',              d: 'Kapak ile gövde arasını gaz sızdırmaz kapatır.',                    x: 694, y: 237, w: 272, h: 47,  dy: 320, delay: 0.12, a: [962, 262] },
  { id: 'brulor',    t: 'Silindirik premix brülör',          d: 'Delikli paslanmaz yüzeyde alev eşit dağılır.',                      x: 753, y: 286, w: 154, h: 118, dy: 280, delay: 0.18, a: [878, 362] },
  { id: 'serpantin', t: 'Paslanmaz çelik helisel serpantin', d: 'Su borunun içinden, sıcak gaz turların arasından geçer.',            x: 727, y: 405, w: 229, h: 155, dy: 170, delay: 0.24, a: [924, 486] },
  { id: 'govde',     t: 'Kompozit gövde',                    d: 'Hafif, korozyona dayanıklı; su giriş-çıkış bağlantıları üzerinde.', x: 661, y: 560, w: 353, h: 201, dy: 0,   z: 4, delay: 0.30, a: [992, 640] },
  { id: 'tava',      t: 'Yoğuşma tavası',                    d: 'Yoğuşan suyu tahliyeye yönlendirir.',                               x: 668, y: 765, w: 320, h: 121, dy: -78, delay: 0.30, a: [972, 806] },
];
// Gövde, serpantin ve tava ağız elipsinden ön/arka yarıya bölündü: iç parça ikisinin arasına çizilir,
// böylece serpantin gövdenin, brülör serpantinin içinden çıkıyor görünür.
const LAYERS = [
  ['tava', 'tava-arka'], ['govde', 'govde-arka'],
  ['serpantin', 'serpantin-arka'], ['serpantin', 'serpantin-arka', 'xpl-warm'],
  ['brulor', 'glow'], ['brulor', 'brulor'], ['brulor', 'brulor', 'xpl-hot'],
  ['serpantin', 'serpantin-on'], ['serpantin', 'serpantin-on', 'xpl-warm'],
  ['govde', 'govde-on'], ['tava', 'tava-on'],
  ['conta', 'conta'], ['elektrot', 'elektrot'], ['kapak', 'kapak'],
];
// sahnenin kapladığı alan (kaynak pikseli): birleşik ve ayrılmış hâl
const BOX_A = { x0: 661, x1: 1015, y0: 464, y1: 808 };


const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const smooth = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
const lerp = (a, b, t) => a + (b - a) * t;
const byId = Object.fromEntries(PARTS.map((p) => [p.id, p]));

// ---- dünya: katmanlar + ısı katmanları ----
const world = document.createElement('div');
world.className = 'xpl-world';
host.appendChild(world);

function layer(src, x, y, w, h, z, cls) {
  const im = new Image();
  im.src = src; im.alt = ''; im.decoding = 'async'; im.draggable = false;
  im.width = w; im.height = h;
  im.className = cls || '';
  im.style.cssText = `left:${x}px;top:${y}px;width:${w}px;height:${h}px;z-index:${z}`;
  world.appendChild(im);
  return im;
}
const loads = [];
const tv = byId.tava, sp = byId.serpantin;
const floor = document.createElement('div');
floor.className = 'xpl-floor';
floor.style.cssText = `left:${tv.x - 170}px;top:${tv.y + tv.h - 70}px;width:${tv.w + 340}px;height:150px;z-index:1`;
world.appendChild(floor);
const heatEls = { hot: [], warm: [], glow: [] };
for (const [i, [pid, src, cls]] of LAYERS.entries()) {
  const p = byId[pid], z = (i + 1) * 10;
  let el;
  if (src === 'glow') {
    el = document.createElement('div');
    el.className = 'xpl-glow';
    el.style.cssText = `left:${p.x - 120}px;top:${p.y - 70}px;width:${p.w + 240}px;height:${p.h + 140}px;z-index:${z}`;
    world.appendChild(el);
    heatEls.glow.push(el);
  } else {
    el = layer(new URL(`../img/xpl/${src}.webp`, import.meta.url).href, p.x, p.y, p.w, p.h, z, cls);
    if (!cls) loads.push(el.decode().catch(() => {}));
    else heatEls[cls === 'xpl-hot' ? 'hot' : 'warm'].push(el);
  }
  (p.els ||= []).push(el);
}
(tv.els ||= []).push(floor);

// ---- etiketler (masaüstü) ----
for (const p of PARTS) {
  const el = document.createElement('div');
  el.className = 'xpl-lab';
  el.innerHTML = `<b>${p.t}</b><span>${p.d}</span>`;
  labelsEl.appendChild(el); p.el = el;
  const path = document.createElementNS('http://www.w3.org/2000/svg', 'path'); linesEl.appendChild(path); p.path = path;
  const dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle'); dot.setAttribute('r', '3'); linesEl.appendChild(dot); p.dot = dot;
}

let W = 1, H = 1, desktop = !DAR.matches, compact = false;
function resize() {
  desktop = !DAR.matches;
  sec.classList.toggle('dokun', !desktop);
  W = host.clientWidth; H = host.clientHeight; compact = H < 860;
  sec.classList.toggle('compact', compact);
  linesEl.setAttribute('viewBox', `0 0 ${W} ${H}`);
  frame(performance.now(), true);
}

let pSm = REDUCED ? 0.58 : 0;
let hedef = REDUCED ? 0.58 : 0, elle = false; // dokunmatik: çubuğun yeri; elle = kişi çubuğa dokundu
function progress() {
  if (!desktop) return hedef;
  if (REDUCED) return 0.58;
  const r = sec.querySelector('.xpl-track').getBoundingClientRect();
  return clamp(-r.top / Math.max(1, r.height - innerHeight));
}

function frame(now, force) {
  const p = progress();
  pSm = force ? p : pSm + (p - pSm) * (desktop ? 0.12 : 0.24);
  const t = now / 1000;
  const e = smooth((pSm - 0.12) / 0.5);
  const heat = REDUCED && desktop ? 0 : smooth((pSm - 0.66) / 0.2);

  // parça konumları
  for (const part of PARTS) {
    part.k = ease(clamp((e - part.delay) / 0.64));
    part.off = part.dy * (1 - part.k);
    const tf = `translate3d(0,${part.off.toFixed(2)}px,0)`;
    for (const el of part.els) el.style.transform = tf;
  }

  // ısı yolu
  const flick = desktop ? 0.88 + 0.12 * Math.sin(t * 9) * Math.sin(t * 5.3) : 0.94;
  for (const el of heatEls.hot) el.style.opacity = (heat * flick).toFixed(3);
  for (const el of heatEls.glow) el.style.opacity = (heat * (0.75 + 0.25 * flick)).toFixed(3);
  for (const el of heatEls.warm) el.style.opacity = (heat * 0.55).toFixed(3);

  // kamera: parçaların o anki gerçek kapladığı alanı kullanılabilir alana sığdır
  const bx0 = BOX_A.x0, bx1 = BOX_A.x1;
  let by0 = Infinity, by1 = -Infinity;
  for (const part of PARTS) { by0 = Math.min(by0, part.y + part.off); by1 = Math.max(by1, part.y + part.h + part.off); }
  const top = desktop ? 104 : 14, bottom = desktop ? H - 62 : H - 18;
  const availH = Math.max(120, bottom - top), availW = desktop ? Math.min(W * 0.42, 640) : W * 0.84;
  const sCap = desktop ? 1.2 : 1.05;
  const s = Math.min(availH / (by1 - by0), availW / (bx1 - bx0), sCap);
  const cx = desktop ? W * 0.5 + Math.min(W * 0.08, 120) : W * 0.5;
  const cy = (top + bottom) / 2 + (REDUCED || !desktop ? 0 : Math.sin(t * 0.6) * 3);
  const tx = cx - ((bx0 + bx1) / 2) * s, ty = cy - ((by0 + by1) / 2) * s;
  world.style.transform = `translate3d(${tx.toFixed(2)}px,${ty.toFixed(2)}px,0) scale(${s.toFixed(4)})`;

  // etiketler
  if (desktop) {
    const items = [];
    for (const part of PARTS) {
      const kRef = part.id === 'govde' ? sp.k : part.k;
      let vis = smooth((kRef - 0.55) / 0.35);
      if (part.id !== 'serpantin' && part.id !== 'brulor') vis *= 1 - 0.6 * heat;
      const ax = tx + part.a[0] * s, ay = ty + (part.a[1] + part.off) * s;
      items.push({ part, ax, ay, ly: ay, vis });
    }
    const lx = clamp(tx + bx1 * s + 64, W * 0.55, W - 320);
    const sorted = [...items].sort((a, b) => a.ly - b.ly);
    const GAP = compact ? 46 : 74;
    for (let i = 1; i < sorted.length; i++) sorted[i].ly = Math.max(sorted[i].ly, sorted[i - 1].ly + GAP);
    const over = sorted[sorted.length - 1].ly - (H - 50);
    if (over > 0) for (const o of sorted) o.ly -= over;
    const under = 124 - sorted[0].ly; // başlık çubuğu ve sağ üst künyenin altında kalsın
    if (under > 0) for (const o of sorted) o.ly += under;
    for (const o of items) {
      const { part } = o;
      part.el.style.transform = `translate(${lx}px, ${o.ly}px) translateY(-50%)`;
      part.el.style.opacity = o.vis.toFixed(3);
      part.path.setAttribute('d', `M${o.ax.toFixed(1)},${o.ay.toFixed(1)} L${(lx - 34).toFixed(1)},${o.ly.toFixed(1)} L${(lx - 10).toFixed(1)},${o.ly.toFixed(1)}`);
      part.path.style.opacity = part.dot.style.opacity = o.vis.toFixed(3);
      part.dot.setAttribute('cx', o.ax.toFixed(1)); part.dot.setAttribute('cy', o.ay.toFixed(1));
    }
  }

  // adımlar, çubuk, CTA
  const st = pSm < 0.15 ? 0 : pSm < 0.64 ? 1 : 2;
  if (!REDUCED) steps.forEach((li, i) => li.classList.toggle('on', i === st));
  barEl.style.transform = `scaleX(${pSm.toFixed(4)})`;
  ctaEl.classList.toggle('show', REDUCED || pSm > 0.84);
}

function start() {
  sec.classList.add('ready');
  if (REDUCED) sec.classList.add('still');
  addEventListener('resize', resize);
  DAR.addEventListener('change', resize);
  resize();
  // yalnız görünürken çiz
  let running = false, raf = 0, gorunur = false, ilk = 0;
  const yaz = () => { kol.value = hedef * 100; kol.style.setProperty('--v', `${(hedef * 100).toFixed(1)}%`); };
  const loop = (now) => {
    if (!desktop && !elle && !REDUCED) {
      ilk ||= now;
      hedef = clamp((now - ilk - 450) / 3800);
      yaz();
    }
    frame(now);
    if (!desktop && Math.abs(hedef - pSm) < 0.0006 && (elle || REDUCED || hedef === 1)) { running = false; return; }
    raf = requestAnimationFrame(loop);
  };
  const uyan = () => { if (gorunur && !running) { running = true; raf = requestAnimationFrame(loop); } };
  kol.addEventListener('input', () => { elle = true; hedef = kol.value / 100; yaz(); uyan(); });
  yaz();
  new IntersectionObserver((ents) => {
    const en = ents[ents.length - 1];
    gorunur = desktop ? en.isIntersecting : en.intersectionRatio > 0.45;
    if (REDUCED && desktop) return;
    if (gorunur) uyan();
    else if (!en.isIntersecting && running) { running = false; cancelAnimationFrame(raf); }
  }, { threshold: [0, 0.46] }).observe(host);
}

// katmanlar ekrana yaklaşınca yüklenmiş olsun; hazır olunca sahneyi aç
const io = new IntersectionObserver((ents) => {
  if (ents.some((en) => en.isIntersecting)) { io.disconnect(); Promise.all(loads).then(start); }
}, { rootMargin: '600px 0px' });
io.observe(sec);
