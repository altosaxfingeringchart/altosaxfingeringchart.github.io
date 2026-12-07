(() => {
const D = JSON.parse(document.getElementById('data').textContent);
const N = D.notes, $ = s => document.querySelector(s);
const byId = Object.fromEntries(N.map((n,i) => [n.id,i]));
let cur = byId.G4, alt = 0, audio;

const paint = (svg, keys) => svg.querySelectorAll('.k').forEach(k => {
  k.classList.remove('lift','press');
  k.classList.toggle('on', keys.includes(k.dataset.k));
});

function show(i, v = 0) {
  cur = Math.max(0, Math.min(N.length-1, i)); alt = v;
  const n = N[cur], f = n.variants[alt];
  paint($('#main-sax .sax'), f.keys);
  $('#name').textContent = n.full;
  $('#concert').textContent = 'Sounds as concert ' + n.concert;
  $('#keys').textContent = 'Press: ' + f.text;
  const box = $('#alts'); box.textContent = '';
  if (n.variants.length > 1) n.variants.forEach((x,j) => {
    const b = document.createElement('button');
    b.type = 'button'; b.textContent = x.label; b.setAttribute('aria-pressed', j === alt);
    b.onclick = () => { show(cur, j); box.children[j].focus(); };
    box.append(b);
  });
  document.querySelectorAll('.notes button').forEach(b => b.setAttribute('aria-pressed', b.dataset.id === n.id));
}

function play() {
  audio = audio || new (window.AudioContext || window.webkitAudioContext)();
  audio.resume();
  const o = audio.createOscillator(), g = audio.createGain(), t = audio.currentTime;
  o.type = 'triangle';
  o.frequency.value = 440 * 2 ** ((N[cur].midi - 9 - 69) / 12); // concert pitch
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.25, t+.03);
  g.gain.exponentialRampToValueAtTime(.001, t+1.2);
  o.connect(g).connect(audio.destination); o.start(t); o.stop(t+1.25);
}

document.querySelectorAll('.notes button').forEach(b => b.onclick = () => show(byId[b.dataset.id]));
$('#prev').onclick = () => show(cur-1);
$('#next').onclick = () => show(cur+1);
$('#play').onclick = play;
$('#chart').addEventListener('keydown', e => {
  if (e.key === 'ArrowLeft') { e.preventDefault(); show(cur-1); }
  if (e.key === 'ArrowRight') { e.preventDefault(); show(cur+1); }
});

/* Finger Path */
const mini = () => $('#main-sax .sax').cloneNode(true);
const diff = (a,b) => ({ lift:a.filter(k => !b.includes(k)), press:b.filter(k => !a.includes(k)) });
const cost = d => d.lift.length + d.press.length;
const words = ks => ks.map(k => D.keys[k]).join(', ') || 'nothing';
const from = $('#from'), to = $('#to'), a = mini(), b = mini();
$('#from-fig').prepend(a); $('#to-fig').prepend(b);
function path() {
  const x = N[from.value], y = N[to.value];
  const all = x.variants.flatMap(f => y.variants.map(g => ({f, g, d:diff(f.keys,g.keys)})));
  const std = all[0], best = all.reduce((m,c) => cost(c.d) < cost(m.d) ? c : m);
  paint(a, best.f.keys); paint(b, best.g.keys);
  best.d.lift.forEach(k => a.querySelector(`[data-k="${k}"]`).classList.add('lift'));
  best.d.press.forEach(k => b.querySelector(`[data-k="${k}"]`).classList.add('press'));
  $('#from-cap').textContent = `${x.name} (${best.f.label})`;
  $('#to-cap').textContent = `${y.name} (${best.g.label})`;
  $('#lift').textContent = words(best.d.lift);
  $('#press').textContent = words(best.d.press);
  const n = cost(best.d), s = cost(std.d);
  $('#tip').textContent = `${n} key change${n === 1 ? '' : 's'}.` +
    (n < s ? ` The first-choice fingerings need ${s}, so this combination is shorter.` : '');
}
from.value = byId.B4; to.value = byId.D5; from.onchange = to.onchange = path; path();

/* Melody Strip */
const input = $('#tune'), strip = $('#strip');
function parse(t) {
  const m = /^([a-g])([#♯b♭]?)([3-6]?)$/i.exec(t);
  if (!m) return null;
  const pc = {c:0,d:2,e:4,f:5,g:7,a:9,b:11}[m[1].toLowerCase()] + (/[#♯]/.test(m[2]) ? 1 : m[2] ? -1 : 0);
  // no octave number: use the D4 to C#5 register
  const midi = m[3] ? 12 * (+m[3] + 1) + pc : 62 + ((pc - 2 + 12) % 12);
  return N.findIndex(n => n.midi === midi);
}
function melody() {
  strip.textContent = '';
  const bad = [];
  input.value.trim().split(/[\s,|-]+/).filter(Boolean).slice(0,64).forEach(t => {
    const i = parse(t);
    if (i === null || i < 0) return bad.push(t);
    const f = document.createElement('figure'), s = mini();
    paint(s, N[i].variants[0].keys);
    s.setAttribute('aria-label', `${N[i].name}: ${N[i].variants[0].text}`);
    f.append(s, N[i].name); strip.append(f);
  });
  $('#bad').textContent = bad.length ? 'Not recognised or out of range: ' + bad.join(' ') : '';
}
$('#tune-form').onsubmit = e => { e.preventDefault(); melody(); };
$('#share').onclick = async () => {
  const url = location.origin + location.pathname + '#m=' + encodeURIComponent(input.value.trim());
  try { await navigator.clipboard.writeText(url); $('#bad').textContent = 'Link copied.'; }
  catch { $('#bad').textContent = url; }
};
$('#print').onclick = () => { melody(); document.body.classList.add('print-strip'); print(); };
addEventListener('afterprint', () => document.body.classList.remove('print-strip'));

show(cur);
if (location.hash.startsWith('#m=')) {
  try { input.value = decodeURIComponent(location.hash.slice(3)); melody(); $('#melody').scrollIntoView(); } catch {}
}
})();
