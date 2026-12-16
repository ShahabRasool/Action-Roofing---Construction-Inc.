
(() => {
'use strict';
/* ============================ CONFIG ============================
   CHAT_API: optional URL of your own backend (e.g. /api/chat) that calls an
   AI model with the knowledge base as context. It receives
   {messages:[{role,content}], context:"..."} and must return {reply:"..."}.
   Leave empty to use the built-in knowledge-base assistant.
   FORM_API: optional endpoint that receives the estimate form as JSON
   (Formspree, your CRM webhook, a PHP mailer...).                       */
const CHAT_API = '';
const FORM_API = '';
const PHONE = '(512) 844.1802', TEL = 'tel:+15128441802';
const ADDRESS = '7200 Ranch Road 2243, Georgetown, TX 78628';
const SITE = 'https://actionroofingaustin.com';
const SP = 'https://sp-ao.shortpixel.ai/client/to_auto,q_glossy,ret_img/https://actionroofingaustin.com/wp-content/uploads/2022/03/';

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const FINE = matchMedia('(hover: hover) and (pointer: fine)').matches;
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const store = (() => { try { const k = '__t'; sessionStorage.setItem(k, 1); sessionStorage.removeItem(k); return sessionStorage; } catch { return null; } })();
$('#yr').textContent = new Date().getFullYear();

/* ============================ PRELOADER ============================ */
const pre = $('#pre'), t0 = performance.now();
const hidePre = () => setTimeout(() => { pre.classList.add('done'); startIntro(); }, Math.max(0, 650 - (performance.now() - t0)));
if (document.readyState === 'complete') hidePre(); else addEventListener('load', hidePre, {once:true});
setTimeout(() => { if (!pre.classList.contains('done')) { pre.classList.add('done'); startIntro(); } }, 2600);
let introDone = false;
function startIntro() { if (introDone) return; introDone = true; $('#h1').classList.add('in'); $$('.hero .rv').forEach((el, i) => setTimeout(() => el.classList.add('in'), 250 + i * 110)); }

/* ============================ SPLIT HEADING ============================ */
const splitWords = el => {
  let i = 0;
  const walk = node => [...node.childNodes].forEach(n => {
    if (n.nodeType === 3) {
      const frag = document.createDocumentFragment();
      n.textContent.split(/(\s+)/).forEach(part => {
        if (!part) return;
        if (/^\s+$/.test(part)) { frag.append(' '); return; }
        const w = document.createElement('span'); w.className = 'w';
        const s = document.createElement('span'); s.textContent = part; s.style.transitionDelay = (i++ * 90) + 'ms';
        w.append(s); frag.append(w);
      });
      n.replaceWith(frag);
    } else if (n.nodeType === 1) walk(n);
  });
  walk(el);
};
splitWords($('#h1'));

/* ============================ HEADER / PROGRESS / SCROLLSPY ============================ */
const hdr = $('#hdr'), prog = $('#progress'), totop = $('#totop'), ring = $('.totop .rg circle'), mbar = $('#mbar');
const navLinks = $$('.menu a[href^="#"]:not(.btn)');
const spySections = navLinks.map(a => $(a.getAttribute('href'))).filter(Boolean);
let ticking = false;
const onScroll = () => {
  const y = scrollY, max = document.documentElement.scrollHeight - innerHeight, p = max > 0 ? y / max : 0;
  hdr.classList.toggle('sh', y > 20);
  prog.style.transform = `scaleX(${p})`;
  totop.classList.toggle('show', y > 700);
  ring.style.strokeDashoffset = 157 - 157 * p;
  mbar.classList.toggle('show', y > 500);
  let cur = null;
  spySections.forEach(s => { if (s.getBoundingClientRect().top < innerHeight * .4) cur = s; });
  navLinks.forEach(a => a.classList.toggle('act', cur && a.getAttribute('href') === '#' + cur.id));
  timeline(); parallax();
  ticking = false;
};
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, {passive:true});
addEventListener('resize', () => requestAnimationFrame(onScroll));
totop.addEventListener('click', () => scrollTo({top:0, behavior: RM ? 'auto' : 'smooth'}));

/* Mobile menu */
const menu = $('#menu'), burger = $('#burger');
const setMenu = o => { menu.classList.toggle('open', o); burger.setAttribute('aria-expanded', o); burger.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); document.body.style.overflow = o ? 'hidden' : ''; $$('a', menu).forEach((a, i) => a.style.transitionDelay = o ? (120 + i * 45) + 'ms' : '0ms'); };
burger.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
$$('a', menu).forEach(a => a.addEventListener('click', () => setMenu(false)));

/* ============================ TYPEWRITER ============================ */
const typeEl = $('#type');
const words = ['residential roofing.', 'commercial roofing.', 'storm damage repair.', 'metal roofing.', 'emergency roof repair.', 'insurance claim help.'];
if (!RM) {
  let wi = 0, ci = words[0].length, del = true;
  const tick = () => {
    const w = words[wi];
    if (del) { ci--; if (ci <= 0) { del = false; wi = (wi + 1) % words.length; } }
    else { ci++; if (ci >= words[wi].length) { del = true; typeEl.textContent = words[wi]; return setTimeout(tick, 2200); } }
    typeEl.textContent = (del ? w : words[wi]).slice(0, Math.max(ci, 0)) || '​';
    setTimeout(tick, del ? 32 : 65);
  };
  setTimeout(tick, 3200);
} else typeEl.textContent = words[0];

/* ============================ RAIN + LIGHTNING ============================ */
const cv = $('#rainC'), ctx = cv.getContext('2d'), flash = $('#flash'), hero = $('.hero');
let drops = [], bolt = null, heroVis = true, W = 0, H = 0;
const sizeCv = () => {
  const dpr = Math.min(devicePixelRatio || 1, 2); W = hero.offsetWidth; H = hero.offsetHeight;
  cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  const n = Math.round(Math.min(160, W / 9));
  drops = Array.from({length:n}, () => ({x: Math.random() * W * 1.2, y: Math.random() * H, l: 10 + Math.random() * 18, v: 9 + Math.random() * 9, a: .08 + Math.random() * .22}));
};
const makeBolt = () => {
  let x = W * (.55 + Math.random() * .4), y = 0; const pts = [[x, y]];
  while (y < H * (.35 + Math.random() * .25)) { x += (Math.random() - .5) * 60; y += 18 + Math.random() * 30; pts.push([x, y]); }
  return {pts, life: 1};
};
const drawRain = () => {
  ctx.clearRect(0, 0, W, H);
  ctx.lineCap = 'round'; ctx.lineWidth = 1.2;
  for (const d of drops) {
    ctx.strokeStyle = `rgba(190,205,230,${d.a})`;
    ctx.beginPath(); ctx.moveTo(d.x, d.y); ctx.lineTo(d.x - d.l * .28, d.y + d.l); ctx.stroke();
    d.y += d.v; d.x -= d.v * .28;
    if (d.y > H) { d.y = -20; d.x = Math.random() * W * 1.2; }
  }
  if (bolt) {
    ctx.strokeStyle = `rgba(255,248,220,${bolt.life})`; ctx.lineWidth = 2.4; ctx.shadowColor = 'rgba(200,215,255,.9)'; ctx.shadowBlur = 18;
    ctx.beginPath(); bolt.pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke();
    ctx.shadowBlur = 0; bolt.life -= .045; if (bolt.life <= 0) bolt = null;
  }
};
const loop = () => { if (heroVis && !document.hidden) drawRain(); requestAnimationFrame(loop); };
const strike = () => { if (heroVis && !document.hidden) { bolt = makeBolt(); flash.classList.remove('on'); void flash.offsetWidth; flash.classList.add('on'); } setTimeout(strike, 6000 + Math.random() * 7000); };
if (!RM) {
  sizeCv(); addEventListener('resize', sizeCv);
  new IntersectionObserver(([e]) => heroVis = e.isIntersecting).observe(hero);
  requestAnimationFrame(loop); setTimeout(strike, 3500);
}

/* ============================ BRANDS ============================ */
const brands = [['1200px-Owens_Corning_logo.svg_-300x300.png','Owens Corning'],['tamko-logo-png-transparent-300x130.png','TAMKO'],['certainteed-logo-square-copy.png','CertainTeed'],['1024px-GAF_logo.svg_-300x300.png','GAF']];
const brandSet = brands.map(([f, n]) => `<div class="bl"><img src="${SP + f}" alt="${n} logo" loading="lazy" onerror="this.classList.add('x')"><span>${n}</span></div>`).join('');
$('#track').innerHTML = brandSet.repeat(6);

/* ============================ REVEAL + COUNTERS ============================ */
const countUp = el => {
  const end = +el.dataset.n, dec = +(el.dataset.d || 0), from = el.dataset.from ? +el.dataset.from : 0, suf = el.dataset.suf || '';
  if (RM) { el.textContent = end.toFixed(dec) + suf; return; }
  const s = performance.now();
  const f = t => { const p = Math.min(1, (t - s) / 1800), v = from + (end - from) * (1 - Math.pow(1 - p, 4)); el.textContent = v.toFixed(dec) + (p === 1 ? suf : ''); if (p < 1) requestAnimationFrame(f); };
  requestAnimationFrame(f);
};
const io = new IntersectionObserver(es => es.forEach(en => {
  if (!en.isIntersecting) return;
  en.target.classList.add('in');
  $$('[data-n]', en.target).forEach(countUp);
  io.unobserve(en.target);
}), {threshold:.14, rootMargin:'0px 0px -40px 0px'});
const io2 = new IntersectionObserver(es => es.forEach(en => { if (!en.isIntersecting) return; $$(':scope > .clip', en.target).forEach((c, i) => setTimeout(() => c.classList.add('in'), i * 160)); io2.unobserve(en.target); }), {threshold:.1});
new Set($$('.clip').map(c => c.parentElement)).forEach(p => io2.observe(p));
const staggerGroups = new Map();
$$('.rv').forEach(el => {
  if (el.closest('.hero')) return;
  const p = el.parentElement, k = staggerGroups.get(p) || 0; staggerGroups.set(p, k + 1);
  el.style.transitionDelay = Math.min(k, 5) * 110 + 'ms';
  io.observe(el);
});

/* ============================ TILT / SPOTLIGHT / MAGNETIC ============================ */
if (FINE && !RM) {
  $$('.tilt').forEach(el => {
    const max = +el.dataset.tilt || 5;
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      el.style.setProperty('--mx', x * 100 + '%'); el.style.setProperty('--my', y * 100 + '%');
      el.style.transform = `perspective(1000px) rotateX(${(.5 - y) * max}deg) rotateY(${(x - .5) * max}deg) translateY(-6px)`;
    });
    el.addEventListener('pointerleave', () => el.style.transform = '');
  });
  $$('.mag').forEach(el => {
    el.addEventListener('pointermove', e => { const r = el.getBoundingClientRect(); el.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * .18}px,${(e.clientY - r.top - r.height / 2) * .25}px)`; });
    el.addEventListener('pointerleave', () => el.style.transform = '');
  });
  const vis = $('.hero-vis');
  hero.addEventListener('pointermove', e => { const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5; $$('.float', vis).forEach((f, i) => f.style.translate = `${x * (14 + i * 8)}px ${y * (14 + i * 8)}px`); });
}

/* ============================ TIMELINE + PARALLAX ============================ */
const tl = $('#tl'), tlFill = $('#tlFill'), steps = $$('.stp', tl);
function timeline() {
  const r = tl.getBoundingClientRect(), mid = innerHeight * .6;
  const p = Math.max(0, Math.min(1, (mid - r.top) / r.height));
  tlFill.style.transform = `scaleY(${p})`;
  steps.forEach(s => s.classList.toggle('on', s.getBoundingClientRect().top < mid));
}
const parEls = $$('[data-par]');
function parallax() {
  if (RM) return;
  parEls.forEach(el => { const r = el.parentElement.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return; el.style.transform = `translate3d(0,${(r.top + r.height / 2 - innerHeight / 2) * -(+el.dataset.par)}px,0)`; });
  const img = $('.frame img'); if (img && scrollY < innerHeight) img.style.transform = `scale(1.08) translateY(${scrollY * .06}px)`;
}

/* ============================ REVIEWS ============================ */
const reviews = [
  ['David Sheehan','Family-owned, experienced and very responsive — a team you can count on.'],
  ['Adam Aguirre','Helped with our insurance claim, then replaced the roof with upgraded shingles and new gutters.'],
  ['Gil Elsass','Repeat customer — after earlier repairs, we had the whole roof replaced and chose solar shingles.'],
  ['Charlie T','They handled the insurance paperwork for us. Top-notch from start to finish.'],
  ['Misty Lack','Got a fair price for wind damage that insurance didn\'t cover.'],
  ['Peggy Audino','So easy to work with on our hail damage repairs.']
];
const slider = $('#slider'), dots = $('#dots');
slider.innerHTML = reviews.map(([n, t]) => `<article class="rc"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><p>“${esc(t)}”</p><div class="who"><div class="av">${n.split(' ').map(w => w[0]).join('').slice(0, 2)}</div><div><strong>${esc(n)}</strong><br><small>Google review</small></div></div></article>`).join('');
dots.innerHTML = reviews.map((_, i) => `<button aria-label="Go to review ${i + 1}"></button>`).join('');
const cardW = () => slider.querySelector('.rc').offsetWidth + 22;
const goTo = i => slider.scrollTo({left: i * cardW()});
const syncDots = () => { const i = Math.round(slider.scrollLeft / cardW()); $$('button', dots).forEach((b, j) => b.classList.toggle('on', j === Math.min(i, reviews.length - 1))); };
slider.addEventListener('scroll', () => requestAnimationFrame(syncDots), {passive:true}); syncDots();
$$('button', dots).forEach((b, i) => b.addEventListener('click', () => { goTo(i); stopAuto(); }));
$('#prev').addEventListener('click', () => { slider.scrollBy({left: -cardW()}); stopAuto(); });
$('#next').addEventListener('click', () => { slider.scrollBy({left: cardW()}); stopAuto(); });
slider.addEventListener('keydown', e => { if (e.key === 'ArrowRight') slider.scrollBy({left: cardW()}); if (e.key === 'ArrowLeft') slider.scrollBy({left: -cardW()}); });
let auto = RM ? null : setInterval(() => { if (slider.scrollLeft + slider.clientWidth >= slider.scrollWidth - 8) slider.scrollTo({left:0}); else slider.scrollBy({left: cardW()}); }, 5200);
const stopAuto = () => { clearInterval(auto); auto = null; };
slider.addEventListener('pointerenter', stopAuto); slider.addEventListener('focusin', stopAuto);

/* ============================ SERVICE AREA MAP ============================ */
// [name, slug, lat, lon, label side]
const CITIES = [
  ['Georgetown','georgetown-tx',30.633,-97.677,'r'], ['Austin','austin-tx',30.267,-97.743,'r'], ['Belton','belton-tx',31.056,-97.464,'l'],
  ['Cedar Park','cedar-park-tx',30.505,-97.820,'l'], ['Killeen','killeen-tx',31.117,-97.728,'l'], ['Lakeway','lakeway-tx',30.364,-97.980,'r'],
  ['Leander','leander-tx',30.579,-97.853,'l'], ['Liberty Hill','liberty-hill-tx',30.665,-97.922,'l'], ['Pflugerville','pflugerville-tx',30.439,-97.620,'r'],
  ['Round Rock','round-rock-tx',30.508,-97.679,'r'], ['Salado','salado-tx',30.947,-97.539,'r'], ['Temple','temple-tx',31.098,-97.343,'r']
];
const cities = CITIES.map(c => c[0]);
(() => {
  const S = 640, PAD = 70, minLon = -97.98, maxLat = 31.117, k = Math.cos(30.7 * Math.PI / 180);
  const P = (lat, lon) => [PAD + (lon - minLon) * k * S, PAD + (maxLat - lat) * S];
  const Wm = PAD * 2 + (-97.343 - minLon) * k * S, Hm = PAD * 2 + (maxLat - 30.267) * S;
  const [gx, gy] = P(30.633, -97.677);
  const i35 = [[30.20,-97.76],[30.267,-97.735],[30.44,-97.665],[30.508,-97.675],[30.633,-97.670],[30.80,-97.60],[30.947,-97.535],[31.05,-97.47],[31.098,-97.36],[31.16,-97.30]].map(([a, b]) => P(a, b).map(n => n.toFixed(1)).join(',')).join(' ');
  let svg = `<polyline class="road" points="${i35}"/><text class="lbl35" x="${P(30.80,-97.60)[0] + 12}" y="${P(30.80,-97.60)[1]}">I-35</text>`;
  svg += [0, 1, 2].map(() => `<circle class="ring" cx="${gx}" cy="${gy}" r="${S * .55}" style="--o:${gx}px ${gy}px"/>`).join('');
  CITIES.forEach(([n, , la, lo]) => { if (n === 'Georgetown') return; const [x, y] = P(la, lo); svg += `<line class="ray" x1="${gx}" y1="${gy}" x2="${x.toFixed(1)}" y2="${y.toFixed(1)}"/>`; });
  CITIES.forEach(([n, , la, lo, side], i) => {
    const [x, y] = P(la, lo), hq = i === 0, tx = side === 'l' ? x - 13 : x + 13;
    svg += `<g class="city${hq ? ' hq' : ''}" data-c="${n}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${hq ? 9 : 6}"/><text x="${tx.toFixed(1)}" y="${(y + 4).toFixed(1)}" text-anchor="${side === 'l' ? 'end' : 'start'}">${n}${hq ? ' · HQ' : ''}</text></g>`;
  });
  const m = $('#mapSvg'); m.setAttribute('viewBox', `0 0 ${Wm.toFixed(0)} ${Hm.toFixed(0)}`); m.innerHTML = svg;
  $('#chips').innerHTML = CITIES.map(([n, s], i) => `<a class="chip${i ? '' : ' hq'}" data-c="${n}" href="${SITE}/locations/${s}/"><svg class="ic"><use href="#i-pin"/></svg>${n}</a>`).join('');
  const hl = (n, on) => $$(`[data-c="${n}"]`).forEach(el => el.classList.toggle('on', on));
  $$('.chip, .city').forEach(el => { const n = el.dataset.c; el.addEventListener('pointerenter', () => hl(n, true)); el.addEventListener('pointerleave', () => hl(n, false)); el.addEventListener('focus', () => hl(n, true)); el.addEventListener('blur', () => hl(n, false)); });
})();

/* ============================ FAQ ============================ */
const FAQ = [
  ['Why hire a local roofing company over a national one?','Local roofers know Central Texas weather and building codes, and they usually respond faster. We\'ve been based in Georgetown since 2005.'],
  ['What are the advantages of metal roofing?','Metal roofs can last 50+ years, resist wind and fire, and need little maintenance.'],
  ['When should I get a roof inspection?','About every three years, after major storms, and before buying or selling a home.'],
  ['What are the signs I need roof repair?','Water stains, shingle granules in your gutters, hail or ice damage, and pest nests near flashing.'],
  ['Do I need a professional to fix a roof leak?','Usually yes — DIY roof repairs can be unsafe and often don\'t last.'],
  ['How much does hail storm roof repair cost?','Minor fixes can run a few hundred dollars, while extensive work can reach $10,000 or more. Homeowner\'s insurance may cover part of it.'],
  ['How long do I have to file an insurance claim?','Typically one to three years depending on the state, but many policies require prompt reporting — so call soon after a storm.'],
  ['How can I tell if my roof has hail damage?','Look for dents, dings, splatter marks, cracked or missing shingle pieces, and exposed substrate.'],
  ['What is the average cost of a metal roof in Austin?','Roughly $6,200 to $34,000 total, or about $6 to $12 per square foot, depending on size and material.'],
  ['How can I prevent storm damage?','Inspect regularly, trim nearby trees, clean gutters, and consider added storm protection.'],
  ['What should I look for when hiring a roofer?','A valid license, liability insurance, knowledge of local codes, good reviews, warranties, and clear communication. Compare several quotes.'],
  ['Who should I call for emergency roof repair?','A licensed, experienced, insured contractor with a good reputation — call us at (512) 844.1802.']
];
const faqBox = $('#faqs'), fq = $('#fq'), nores = $('#nores');
const renderFaq = (term = '') => {
  const t = term.trim().toLowerCase();
  const rx = t ? new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi') : null;
  const mk = s => rx ? esc(s).replace(rx, '<mark>$1</mark>') : esc(s);
  const list = FAQ.map((f, i) => [f, i]).filter(([[q, a]]) => !t || (q + ' ' + a).toLowerCase().includes(t));
  faqBox.innerHTML = list.map(([[q, a], i], j) => `<div class="qa${(!t && j === 0) || (t && j === 0) ? ' open' : ''}"><button type="button" aria-expanded="${j === 0}" aria-controls="fa${i}" id="fb${i}">${mk(q)}<span class="pm" aria-hidden="true"></span></button><div class="ans" id="fa${i}" role="region" aria-labelledby="fb${i}"><div><p>${mk(a)}</p></div></div></div>`).join('');
  nores.style.display = list.length ? 'none' : 'block';
};
renderFaq();
faqBox.addEventListener('click', e => { const b = e.target.closest('.qa button'); if (!b) return; const qa = b.parentElement, o = !qa.classList.contains('open'); $$('.qa', faqBox).forEach(x => { x.classList.remove('open'); $('button', x).setAttribute('aria-expanded', 'false'); }); qa.classList.toggle('open', o); b.setAttribute('aria-expanded', o); });
fq.addEventListener('input', () => renderFaq(fq.value));

/* ============================ ESTIMATE FORM ============================ */
const form = $('#form'), ok = $('#ok'), okT = $('#okT');
const phoneOk = v => v.replace(/\D/g, '').length >= 10;
const fmtPhone = v => { const d = v.replace(/\D/g, '').replace(/^1(?=\d{10})/, ''); return d.length === 10 ? `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}` : v; };
$('#fPhone').addEventListener('input', e => {
  const d = e.target.value.replace(/\D/g, '').replace(/^1/, '').slice(0, 10);
  e.target.value = d.length > 6 ? `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}` : d.length > 3 ? `(${d.slice(0, 3)}) ${d.slice(3)}` : d;
  e.target.parentElement.classList.remove('bad');
});
$('#fName').addEventListener('input', e => e.target.parentElement.classList.remove('bad'));
form.addEventListener('submit', async e => {
  e.preventDefault();
  const data = Object.fromEntries(new FormData(form));
  let bad = false;
  if (!data.name.trim()) { $('#fName').parentElement.classList.add('bad'); bad = true; }
  if (!phoneOk(data.phone)) { $('#fPhone').parentElement.classList.add('bad'); bad = true; }
  if (bad) { okT.textContent = ''; ok.classList.remove('show'); form.querySelector('.bad input').focus(); return; }
  const btn = form.querySelector('[type=submit]'); btn.disabled = true;
  let msg;
  if (FORM_API) {
    try { const r = await fetch(FORM_API, {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(data)}); if (!r.ok) throw 0; msg = `Thanks ${data.name}! Your estimate request was received — we'll contact you soon.`; form.reset(); }
    catch { msg = `Sorry, the request didn't go through. Please call ${PHONE}.`; }
  } else msg = `Thanks ${data.name}! For the fastest response, please call us at ${PHONE}.`;
  btn.disabled = false; okT.textContent = msg; ok.classList.remove('show'); void ok.offsetWidth; ok.classList.add('show');
});

/* =================================================================
   AI ROOFING ASSISTANT
   Intent matching with fuzzy keywords + phrases, city detection,
   contextual follow-ups, guided estimate booking, voice input,
   session memory, and an optional AI backend (CHAT_API).
   ================================================================= */
const L = (href, text, close) => `<a href="${href}"${close ? ' data-close' : ''}>${text}</a>`;
const CALL = L(TEL, PHONE), EST = L('#estimate', 'free estimate', 1);
const KB = [
  {id:'greet', k:['hi','hello','hey','hola','howdy','salam','assalam','good morning','good afternoon','good evening','sup'], a:`Hi there! 👋 I'm the Action Roofing assistant. I can help with roof repair, replacement, storm & hail damage, insurance claims, costs and service areas — or book your free inspection.`, f:['Book free inspection','Storm damage','Service areas']},
  {id:'book', k:['book','schedule','appointment','set up','come out','send someone','get started','sign up','request inspection','book inspection','book free inspection','free inspection'], a:'__BOOK__'},
  {id:'phone', k:['phone','call','number','contact','reach','talk','speak','human','person','agent','representative','someone real'], a:`You can call our team at ${CALL}. Our office is at ${ADDRESS}.`, f:['Book free inspection','Office address']},
  {id:'address', k:['address','location','located','office','where are you','directions','office address'], a:`We're at <strong>${ADDRESS}</strong> and serve Williamson County and all of Central Texas. ${L('https://maps.google.com/?q=7200+Ranch+Road+2243+Georgetown+TX+78628','Open in Google Maps')}`, f:['Service areas','Call the office']},
  {id:'hours', k:['hour','open','closed','close today','timing','weekend','saturday','sunday','holiday'], a:`For current office hours, please call ${CALL}. For roof emergencies call right away — we offer emergency service and quick response.`, f:['Emergency leak','Book free inspection']},
  {id:'estimate', k:['estimate','quote','free','price quote','inspection','inspect','assessment','evaluate'], a:`Yes — estimates are <strong>free</strong>, including a free all-home inspection to see how your exterior is holding up. Want me to set it up now?`, f:['Book free inspection','How much does a roof cost?']},
  {id:'emergency', k:['emergency','urgent','leak','leaking','water coming','dripping','tarp','asap','right now','hole in roof','ceiling'], a:`Roof leak or emergency? 🚨 Call us now at ${CALL} — we offer emergency roofing and quick response.<ul><li>Move valuables away from the leak and catch water with a bucket</li><li>Don't go on the roof yourself — it's unsafe, especially when wet</li><li>Take photos for your insurance claim</li></ul>`, f:['Insurance claims','Book free inspection']},
  {id:'storm', k:['storm','hail','hailstorm','wind','tornado','damage','tree fell','branch','severe weather'], a:`Throughout Central Texas, we're no stranger to severe weather. From roof hail damage to gutter repair and even interior & exterior paint, we're your one-stop shop for storm damage repairs.<br>Signs of hail damage: dents, splatter marks, cracked or missing shingle pieces and exposed substrate.`, f:['Insurance claims','Book free inspection','Hail repair cost']},
  {id:'insurance', k:['insurance','claim','adjuster','deductible','paperwork','policy','covered','coverage'], a:`We help homeowners through insurance claims and paperwork — customers mention it often in reviews. Claim deadlines are typically 1–3 years depending on the state, but many policies require <strong>prompt reporting</strong>, so it's best to call soon after a storm: ${CALL}.`, f:['Book free inspection','Signs of hail damage']},
  {id:'metal', w:1.6, k:['metal','standing seam','steel','tin roof','metal roof cost'], a:`We install and repair metal roofing for homes and businesses. Metal roofs can last <strong>50+ years</strong>, resist wind and fire, and need little maintenance. In Austin they typically run about <strong>$6–$12 per sq ft</strong> (roughly $6,200–$34,000 total).`, f:['Book free inspection','Residential roofing',`${'Metal'} vs shingles`]},
  {id:'vs', k:['vs','versus','compare','better','metal vs shingles','asphalt','shingles or metal'], a:`Both are great choices. <strong>Metal</strong> lasts longer (50+ years), sheds hail and wind well and needs little maintenance, but costs more up front. <strong>Shingles</strong> (Owens Corning, GAF, CertainTeed, Tamko) cost less and come in many styles — we share the shingle used on each project in our ${L(SITE + '/roofing-project-gallery/','project gallery')}.`, f:['Metal roof cost','Book free inspection']},
  {id:'cost', k:['cost','price','pricing','how much','expensive','cheap','budget','afford','rate','charge','hail repair cost','how much does a roof cost'], a:`Every roof is different — size, pitch, material and damage all matter. As a guide:<ul><li>Minor hail repairs: a few hundred dollars</li><li>Extensive storm work: $10,000+</li><li>Metal roofs in Austin: ~$6–$12 / sq ft</li></ul>Insurance may cover storm damage. For an exact number, get a ${EST} — it's free.`, f:['Book free inspection','Insurance claims']},
  {id:'financing', k:['financing','finance','payment plan','monthly','loan','credit'], a:`Please ask our office about payment options — call ${CALL}. If your damage is from a storm, your homeowner's insurance may cover part of the cost.`, f:['Insurance claims','Call the office']},
  {id:'residential', k:['residential','home','house','shingle','replace','replacement','new roof','reroof','roof replacement','residential roofing'], a:`For homes we handle roof replacement, roof repair, metal roofing, emergency roofing and roof warranty work. We've installed and repaired thousands of residential roofing systems in Texas. ${L(SITE + '/services/residential/','Residential roofing →')}`, f:['Book free inspection','Brands you install','Project gallery']},
  {id:'commercial', k:['commercial','business','building','warehouse','multi family','apartment','church','retail','office building','flat roof'], a:`Commercial projects need an experienced roofer who knows when to repair, restore or replace. We provide individualized recommendations, strategic planning and ongoing support — replacement, repair and commercial metal roofing. ${L(SITE + '/services/commercial/','Commercial roofing →')}`, f:['Book free inspection','Call the office']},
  {id:'repair', k:['repair','fix','broken','missing shingle','granule','stain','sagging','flashing','patch'], a:`Common signs you need a roof repair: water stains, shingle granules in your gutters, hail or ice damage, and pest nests near flashing. We'll take a look for free — want to book an inspection?`, f:['Book free inspection','Emergency leak']},
  {id:'extras', k:['gutter','paint','painting','siding','window','exterior','interior','fascia','soffit'], a:`Along with roofing, our storm restoration covers gutters plus interior and exterior paint — one contractor for the whole job. Ask us about other exterior work at ${CALL}.`, f:['Storm damage','Book free inspection']},
  {id:'brands', k:['brand','material','owens','corning','gaf','certainteed','tamko','solar shingle','solar','manufacturer','brands you install'], a:`We install trusted brands including <strong>Owens Corning, GAF, CertainTeed and Tamko</strong>. One of our repeat customers even chose solar shingles for their replacement — ask us about options.`, f:['Metal vs shingles','Project gallery']},
  {id:'warranty', k:['warranty','guarantee','warrantee'], a:`We offer roof warranty service and stand behind our work. Details depend on the project and materials — see ${L(SITE + '/services/residential/roof-warranty/','roof warranty')} or call ${CALL}.`, f:['Brands you install','Book free inspection']},
  {id:'licensed', k:['insured','license','licensed','certified','legit','bonded','trust','reliable'], a:`We're <strong>fully insured for your protection</strong> and a member of the Georgetown TX Chamber of Commerce. Whoever you hire, always check their license, liability insurance and knowledge of local codes.`, f:['Reviews','About the company']},
  {id:'about', k:['owner','about','history','family','who are you','company','mike','smola','since','experience','years','team','about the company'], a:`Action Roofing & Construction is a local, family-owned company that has served Central Texas since 2005. Owner <strong>Mike Smola</strong> has worked in construction since 1975 — his father Don started a roofing company in 1960. Our values: <strong>Performance, Precision and Pride</strong>.`, f:['Reviews','Service areas']},
  {id:'reviews', k:['review','rating','google','testimonial','stars','feedback','reputation','reviews'], a:`We're rated <strong>4.9★ from 321 Google reviews</strong>. Customers often mention help with insurance claims, punctual crews and clean job sites. ${L('#reviews','See reviews', 1)}`, f:['Book free inspection','About the company']},
  {id:'areas', k:['area','serve','service area','service areas','cover','near me','city','county','williamson','travel','locations'], a:`We serve Williamson County and Central Texas: <strong>${cities.join(', ')}</strong> — and surrounding towns like Hutto. Not sure about yours? Call ${CALL}.`, f:['Book free inspection','Office address']},
  {id:'gallery', k:['gallery','photos','pictures','projects','portfolio','examples','past work','project gallery'], a:`Take a look at our roof replacements across Central Texas — from Hutto and Killeen to Georgetown and Austin. We share the shingle used on each house! ${L(SITE + '/roofing-project-gallery/','View roofing projects →')}`, f:['Brands you install','Book free inspection']},
  {id:'referral', k:['referral','refer','reward','friend','bonus'], a:`We have a referral rewards program for customers who send friends and neighbors our way. ${L(SITE + '/referral-rewards/','Referral rewards →')}`, f:['Reviews','Call the office']},
  {id:'inspectfreq', k:['how often','when should','regular inspection','maintenance','check my roof'], a:`Get your roof inspected about every <strong>three years</strong>, after any major storm, and before buying or selling a home.`, f:['Book free inspection','Prevent storm damage']},
  {id:'lifespan', k:['lifespan','how long last','last','old roof','age','years old'], a:`Lifespan depends on the material and Texas weather exposure. Metal roofs can last 50+ years; shingle roofs vary by product and how well they've weathered storms. A free inspection will tell you how much life your roof has left.`, f:['Book free inspection','Metal vs shingles']},
  {id:'duration', k:['how long take','how long does','timeline','duration','how many days','how fast'], a:`It depends on the roof's size, materials and weather. We're known for quick response and punctual crews — we'll give you a timeline with your ${EST}.`, f:['Book free inspection','Call the office']},
  {id:'prevent', k:['prevent','protect','prepare','before storm','avoid damage','prevent storm damage'], a:`To reduce storm damage: inspect regularly, trim nearby trees, keep gutters clean and consider added storm protection.`, f:['Book free inspection','Storm damage']},
  {id:'hire', k:['hiring','choose','pick','what to look','good roofer','best roofer','local','national'], a:`Look for a valid license, liability insurance, knowledge of local codes, strong reviews, warranties and clear communication — and compare quotes. A local roofer knows Central Texas weather and responds faster. We've been based in Georgetown since 2005 with 4.9★ on Google.`, f:['Reviews','Book free inspection']},
  {id:'diy', k:['diy','myself','do it myself','own repair'], a:`We don't recommend it — DIY roof repairs can be unsafe and often don't last. Let a pro take a look, free: ${EST}.`, f:['Book free inspection']},
  {id:'thanks', k:['thank','thanks','thx','great','awesome','perfect','appreciate','cool'], a:`You're welcome! 😊 Anything else I can help with? You can always reach us at ${CALL}.`, f:['Book free inspection','Service areas']},
  {id:'bye', k:['bye','goodbye','see you','later','that is all','no thanks'], a:`Thanks for chatting with Action Roofing! Have a great day — we're here whenever you need us at ${CALL}.`}
];
FAQ.forEach(([q, a]) => KB.push({id:'faq', k:[q.toLowerCase().replace(/[?']/g, '')], a, w:1}));
const FOLLOW_MAP = {'Book free inspection':'__BOOK__','Call the office':'How can I contact you?','Office address':'Where are you located?','Emergency leak':'I have an emergency leak','Storm damage':'Storm damage','Service areas':'Service areas','Insurance claims':'Insurance claims','Hail repair cost':'How much does hail storm roof repair cost?','Signs of hail damage':'How can I tell if my roof has hail damage?','Metal roof cost':'Metal roof cost','Metal vs shingles':'metal vs shingles','How much does a roof cost?':'How much does a roof cost?','Residential roofing':'residential roofing','Brands you install':'brands you install','Project gallery':'project gallery','Reviews':'reviews','About the company':'about the company','Prevent storm damage':'prevent storm damage'};

const STOP = new Set('a an the is are am do does did i im my me you your we our us to of for in on at it its can could how what whats when where why which with and or be been have has had will would should this that there please about any get got need want just so if then than also really very much some'.split(' '));
const lev = (a, b) => { if (Math.abs(a.length - b.length) > 1) return 2; const m = a.length, n = b.length; let prev = Array.from({length:n + 1}, (_, j) => j); for (let i = 1; i <= m; i++) { const cur = [i]; for (let j = 1; j <= n; j++) cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); prev = cur; } return prev[n]; };
const norm = s => s.toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9\s]/g, ' ').replace(/\s+/g, ' ').trim();
const tokMatch = (t, k) => t === k || (k.length >= 4 && t.startsWith(k)) || (k.length >= 5 && t.length >= 5 && lev(t, k) <= 1);
const score = (text, toks, it) => {
  let s = 0;
  for (const k of it.k) {
    if (k.includes(' ')) {
      if (it.id === 'faq') { const kw = k.split(' ').filter(w => w.length > 3 && !STOP.has(w)); const hit = kw.filter(w => toks.some(t => tokMatch(t, w))).length; if (kw.length && hit / kw.length >= .6) s += hit * 1.1; }
      else if ((' ' + text + ' ').includes(' ' + k + ' ')) s += 3.2;
      else { const parts = k.split(' ').filter(w => !STOP.has(w)); if (parts.length > 1 && parts.every(p => toks.some(t => tokMatch(t, p)))) s += 2.4; }
    } else if (toks.some(t => tokMatch(t, k))) s += k.length > 4 ? 2 : 1.5;
  }
  return s * (it.w || 1);
};
const findCity = text => {
  const t = ' ' + text + ' ';
  const c = cities.find(c => t.includes(' ' + c.toLowerCase() + ' ')) || (t.includes(' plugerville ') ? 'Pflugerville' : null);
  if (c) return {name: c, known: true};
  const other = ['hutto','taylor','jarrell','florence','bartlett','granger','thrall','manor','kyle','buda','san marcos','dripping springs','bee cave','marble falls','burnet','lampasas','harker heights','copperas cove','nolanville','west lake hills','west lake','sun city','brushy creek','jonestown','lago vista','elgin','bastrop'].find(c => t.includes(' ' + c + ' '));
  return other ? {name: other.replace(/\b\w/g, m => m.toUpperCase()), known: false} : null;
};
const answer = q => {
  const text = norm(q), toks = text.split(' ').filter(w => w && !STOP.has(w));
  const city = findCity(text);
  const ranked = KB.map(it => [it, score(text, toks, it)]).filter(([, s]) => s > 0).sort((a, b) => b[1] - a[1]);
  const [best, bs] = ranked[0] || [null, 0];
  if (city && (!best || bs < 3 || best.id === 'areas')) {
    return city.known
      ? {a:`Yes! 🎉 We serve <strong>${esc(city.name)}</strong> and the rest of Central Texas. ${L(`${SITE}/locations/${CITIES.find(c => c[0] === city.name)[1]}/`, `Roofing in ${esc(city.name)} →`)}`, f:['Book free inspection','Storm damage']}
      : {a:`${esc(city.name)} is in our Central Texas region — we very likely cover it. Call ${CALL} to confirm, or I can book a free inspection request now.`, f:['Book free inspection','Service areas']};
  }
  if (best && bs >= 1.5) {
    if (best.a === '__BOOK__') return {book:true};
    const second = ranked[1];
    let a = best.a;
    if (second && second[1] >= 3 && second[1] >= bs * .85 && second[0].id !== best.id && second[0].a !== '__BOOK__' && !['greet','thanks','bye'].includes(second[0].id) && !['greet','thanks','bye'].includes(best.id)) a += `<br><br>${second[0].a}`;
    return {a, f: best.f || ['Book free inspection','Call the office']};
  }
  return {a:`Good question! I don't have a specific answer for that one, but our team can help — call ${CALL} or request a ${EST}. You can also ask me about storm damage, insurance claims, metal roofs, costs or service areas.`, f:['Book free inspection','Storm damage','Service areas']};
};

/* ---------- Chat UI ---------- */
const cb = $('#cb'), cbM = $('#cbM'), cbI = $('#cbI'), cbBtn = $('#cbBtn'), tip = $('#cbTip'), badge = $('#cbBadge'), status = $('#cbStatus');
const BOT_AV = '<span class="mav"><svg viewBox="0 0 64 64"><path d="M6 42 30 14l12 13" fill="none" stroke="#ef3a44" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><rect x="22" y="34" width="13" height="13" fill="#fff"/></svg></span>';
const now = () => new Date().toLocaleTimeString([], {hour:'numeric', minute:'2-digit'});
let log = []; const apiHistory = [];
const save = () => store && store.setItem('ar_chat', JSON.stringify(log.slice(-40)));
const scrollDown = () => requestAnimationFrame(() => cbM.scrollTop = cbM.scrollHeight);
const clearSugg = () => $$('.sugg', cbM).forEach(s => s.remove());
const addMsg = (html, who, time = now(), persist = true) => {
  const row = document.createElement('div'); row.className = 'row ' + who;
  row.innerHTML = (who === 'b' ? BOT_AV : '') + `<div class="bub">${who === 'u' ? esc(html) : html}<span class="time">${time}</span></div>`;
  cbM.append(row); scrollDown();
  if (persist) { log.push({who, html, time}); save(); }
  return row;
};
const addSugg = list => {
  if (!list || !list.length) return;
  const d = document.createElement('div'); d.className = 'sugg';
  d.innerHTML = list.map(s => `<button type="button">${esc(s)}</button>`).join('');
  cbM.append(d); scrollDown();
};
const typing = () => { const r = document.createElement('div'); r.className = 'row b'; r.innerHTML = BOT_AV + '<div class="bub"><span class="typing"><i></i><i></i><i></i></span></div>'; cbM.append(r); scrollDown(); status.textContent = 'Typing…'; return r; };
const botSay = async (html, f, delay) => {
  const ty = typing();
  await new Promise(r => setTimeout(r, RM ? 150 : (delay ?? Math.min(1500, 450 + html.replace(/<[^>]+>/g, '').length * 6))));
  ty.remove(); status.textContent = 'Online · replies instantly';
  addMsg(html, 'b'); addSugg(f);
  apiHistory.push({role:'assistant', content: html.replace(/<[^>]+>/g, ' ')});
};
const welcome = () => {
  const w = document.createElement('div'); w.className = 'welcome';
  w.innerHTML = `<p>Popular questions</p>` + [['i-cal','Book free inspection'],['i-storm','Storm / hail damage'],['i-doc','Insurance claims'],['i-dollar','How much does a roof cost?'],['i-pin','Service areas'],['i-bolt','Emergency leak']].map(([ic, t]) => `<button type="button" data-q="${t}"><svg class="ic"><use href="#${ic}"/></svg>${t}</button>`).join('');
  cbM.append(w); scrollDown();
};
const greet = async () => { await botSay(`Hi there! 👋 Welcome to <strong>Action Roofing &amp; Construction</strong>. I can answer questions about roofing, storm damage, insurance claims and costs — or book your <strong>free inspection</strong> right here.`, null, 600); welcome(); };

/* ---------- Guided booking flow ---------- */
let flow = null;
const SERVICES = ['Roof repair','Roof replacement','Storm / hail damage','Metal roofing','Commercial roofing','Emergency leak'];
const startBook = async () => { flow = {step:'name', d:{}}; await botSay(`Great — let's book your <strong>free inspection</strong>. It takes about 30 seconds.<br>First, what's your name?`, ['Cancel']); };
const flowStep = async v => {
  const t = v.trim();
  if (/^(cancel|stop|quit|exit|never ?mind)$/i.test(t)) { flow = null; return botSay(`No problem — booking cancelled. Anything else I can help with?`, ['Book free inspection','Storm damage','Service areas']); }
  const d = flow.d;
  switch (flow.step) {
    case 'name':
      if (t.length < 2) return botSay(`Could you share your name?`, ['Cancel']);
      d.name = t.replace(/^(my name is|i am|im|it's|its|this is)\s+/i, '').slice(0, 60); flow.step = 'phone';
      return botSay(`Nice to meet you, <strong>${esc(d.name)}</strong>! What's the best phone number to reach you?`, ['Cancel']);
    case 'phone':
      if (!phoneOk(t)) return botSay(`Hmm, that doesn't look like a full phone number. Please enter a 10-digit number, e.g. 512-555-0123.`, ['Cancel']);
      d.phone = fmtPhone(t); flow.step = 'city';
      return botSay(`Thanks! Which city is the property in?`, ['Georgetown','Austin','Round Rock','Cedar Park','Leander','Other']);
    case 'city':
      d.city = t.slice(0, 60); flow.step = 'svc';
      return botSay(`Got it — ${esc(d.city)}. What do you need help with?`, SERVICES);
    case 'svc':
      d.service = t.slice(0, 60); flow.step = 'confirm';
      return botSay(`Here's your request:<div class="sum"><span><b>Name:</b> ${esc(d.name)}</span><span><b>Phone:</b> ${esc(d.phone)}</span><span><b>City:</b> ${esc(d.city)}</span><span><b>Service:</b> ${esc(d.service)}</span></div>Shall I send it?`, ['Yes, send it','Start over','Cancel']);
    case 'confirm':
      if (/start over|restart/i.test(t)) return startBook();
      if (!/^(y|yes|yeah|yep|sure|ok|okay|send|submit|confirm)/i.test(t)) return botSay(`Just tap <strong>Yes, send it</strong> to submit, or <strong>Cancel</strong>.`, ['Yes, send it','Start over','Cancel']);
      flow = null;
      return submitLead(d);
  }
};
const submitLead = async d => {
  const payload = {name:d.name, phone:d.phone, city:d.city, service:d.service, email:'', msg:'Requested via website chat assistant'};
  if (FORM_API) {
    try { const r = await fetch(FORM_API, {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)}); if (!r.ok) throw 0;
      return botSay(`✅ Done, ${esc(d.name)}! Your free inspection request was sent. Our team will call you at ${esc(d.phone)} soon. For anything urgent, call ${CALL}.`, ['Insurance claims','Storm damage']); }
    catch { /* fall through to form prefill */ }
  }
  $('#fName').value = d.name; $('#fPhone').value = d.phone; $('#fCity').value = d.city; $('#fMsg').value = `Service: ${d.service} (from chat)`;
  const SVC_MAP = {'roof repair':'Roof repair','roof replacement':'Residential roofing','storm / hail damage':'Storm / hail damage','metal roofing':'Metal roofing','commercial roofing':'Commercial roofing','emergency leak':'Emergency repair'};
  const sv = SVC_MAP[d.service.toLowerCase()] || [...$('#fSvc').options].map(o => o.text).find(o => /storm|hail/i.test(d.service) ? /storm/i.test(o) : /metal/i.test(d.service) ? /metal/i.test(o) : /commercial/i.test(d.service) ? /commercial/i.test(o) : /emergenc|leak/i.test(d.service) ? /emergency/i.test(o) : /repair/i.test(d.service) ? o === 'Roof repair' : false);
  if (sv) $('#fSvc').value = sv;
  return botSay(`✅ Thanks, ${esc(d.name)}! I've filled in the ${L('#estimate', 'estimate form', 1)} with your details — tap <strong>Request Free Estimate</strong> there to send it. For the fastest response, call ${CALL}.`, ['Go to the form','Insurance claims']);
};

/* ---------- Ask ---------- */
let busy = false;
const ask = async (q, shown = q) => {
  q = String(q).trim(); if (!q || busy) return;
  busy = true; clearSugg(); $$('.welcome', cbM).forEach(w => w.remove());
  addMsg(shown, 'u'); apiHistory.push({role:'user', content:q});
  try {
    if (flow) return await flowStep(q);
    if (q === '__BOOK__') return await startBook();
    if (/^go to the form$/i.test(q)) { closeChat(); $('#estimate').scrollIntoView({behavior: RM ? 'auto' : 'smooth'}); return; }
    if (CHAT_API) {
      try {
        const r = await fetch(CHAT_API, {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({messages: apiHistory.slice(-12), context: KB.map(x => x.a).filter(a => a !== '__BOOK__').map(a => a.replace(/<[^>]+>/g, ' ')).join('\n')})});
        const j = await r.json();
        if (j.reply) { const html = esc(j.reply).replace(/\n/g, '<br>').replace(/\(512\) 844\.1802/g, CALL); return await botSay(html, ['Book free inspection','Call the office']); }
      } catch { /* fall back to built-in assistant */ }
    }
    const res = answer(q);
    if (res.book) return await startBook();
    await botSay(res.a, res.f);
  } finally { busy = false; }
};

/* ---------- Open / close ---------- */
let started = false;
const openChat = () => {
  cb.classList.add('open'); cbBtn.classList.add('on'); cbBtn.setAttribute('aria-expanded', 'true'); cbBtn.setAttribute('aria-label', 'Close chat assistant');
  tip.classList.remove('show'); badge.hidden = true; store && store.setItem('ar_tip', '1');
  if (!started) {
    started = true;
    const saved = store && JSON.parse(store.getItem('ar_chat') || '[]');
    if (saved && saved.length) { const d = document.createElement('div'); d.className = 'cb-day'; d.textContent = 'Earlier'; cbM.append(d); saved.forEach(m => addMsg(m.html, m.who, m.time, false)); log = saved; addSugg(['Book free inspection','Service areas']); }
    else greet();
  }
  setTimeout(() => FINE && cbI.focus(), 350);
};
const closeChat = () => { cb.classList.remove('open'); cbBtn.classList.remove('on'); cbBtn.setAttribute('aria-expanded', 'false'); cbBtn.setAttribute('aria-label', 'Open chat assistant'); };
cbBtn.addEventListener('click', () => cb.classList.contains('open') ? closeChat() : openChat());
$('#cbX').addEventListener('click', () => { closeChat(); cbBtn.focus(); });
$('#cbReset').addEventListener('click', () => { flow = null; log = []; apiHistory.length = 0; save(); cbM.innerHTML = ''; greet(); });
$('#faqAsk').addEventListener('click', openChat);
$('#footChat').addEventListener('click', e => { e.preventDefault(); openChat(); });
tip.addEventListener('click', e => { if (e.target.closest('#cbTipX')) { e.stopPropagation(); tip.classList.remove('show'); store && store.setItem('ar_tip', '1'); return; } openChat(); });
tip.addEventListener('keydown', e => { if (e.key === 'Enter') openChat(); });
if (!(store && store.getItem('ar_tip'))) setTimeout(() => { if (!cb.classList.contains('open')) tip.classList.add('show'); }, 5000);
cbM.addEventListener('click', e => {
  const a = e.target.closest('a[data-close]'); if (a) { closeChat(); return; }
  const s = e.target.closest('.sugg button'); if (s) { const t = s.textContent; ask(flow ? t : (FOLLOW_MAP[t] || t), t); return; }
  const w = e.target.closest('.welcome button'); if (w) { const t = w.dataset.q; ask(FOLLOW_MAP[t] || t, t); }
});
$('#cbF').addEventListener('submit', e => { e.preventDefault(); const v = cbI.value; cbI.value = ''; ask(v); });
addEventListener('keydown', e => { if (e.key === 'Escape') { if (cb.classList.contains('open')) { closeChat(); cbBtn.focus(); } if (menu.classList.contains('open')) setMenu(false); } });

/* ---------- Voice input ---------- */
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
if (SR) {
  const mic = $('#cbMic'); mic.hidden = false;
  const rec = new SR(); rec.lang = 'en-US'; rec.interimResults = true; let on = false;
  rec.onresult = e => { const r = [...e.results].map(x => x[0].transcript).join(''); cbI.value = r; if (e.results[e.results.length - 1].isFinal) { cbI.value = ''; ask(r); } };
  rec.onend = () => { on = false; mic.classList.remove('rec'); cbI.placeholder = 'Ask about roofs, storms, estimates…'; };
  rec.onerror = rec.onend;
  mic.addEventListener('click', () => { if (on) { rec.stop(); return; } try { rec.start(); on = true; mic.classList.add('rec'); cbI.placeholder = 'Listening…'; } catch {} });
}

onScroll();
})();
