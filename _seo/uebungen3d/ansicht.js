/* Anzeige im Info-Fenster: Ablauf, Kamera, Knackpunkte am Körper */
const Drei3 = (() => {
  let M, B, cv, bereit;
  const F = '#ff9f0a', lp = (a, b, t) => Drei.mix3(a, b, t);
  // Zeiten: jeder Knackpunkt bleibt lange genug stehen
  function plan(X) {
    if (X.kreis) { // Bewegung im Kreis: läuft durch, die Knackpunkte wechseln der Reihe nach
      const T = X.kreis, je = Math.ceil(3 / T) * T, n = X.c.length, D = n * je, at = t => { t = ((t % D) + D) % D; return { ph: '1', u: (t % je) / je, t, v: (t / T) % 1 }; };
      return { D, at, spann: t => .78 + .12 * Math.sin(t * 2 * Math.PI / T * 2), cue: z => Math.min(n - 1, Math.floor(z.t / je)) };
    }
    const n = p => X.c.filter(c => c[0] === p).length, w = X.o ? { 1: 1.8, 2: 2.8 } : { 1: 2.8, 2: 1.8 };
    const seg = [['s', Math.max(1.5, 1.6 * n('s'))], ['1', Math.max(w[1], 1.5 * n('1'))], ['u', Math.max(1.5, 1.4 * n('u'))], ['2', Math.max(w[2], 1.5 * n('2'))], ['z', .7]], D = seg.reduce((a, s) => a + s[1], 0);
    const at = t => { let a = 0; t = ((t % D) + D) % D; for (const [ph, d] of seg) { if (t < a + d) { const u = (t - a) / d, e = .5 - Math.cos(Math.PI * u) / 2; return { ph, u, t, v: ph === '1' ? e : ph === 'u' ? 1 : ph === '2' ? 1 - e : 0 }; } a += d; } return { ph: 'z', u: 1, t, v: 0 }; };
    const kraft = X.o ? { s: .35, 1: 1, u: 1, 2: .62, z: .4 } : { s: .35, 1: .6, u: .75, 2: 1, z: .55 };
    const spann = t => { if (X.st) return .85 + .1 * Math.sin(t * 2); let s = 0; for (let i = -4; i <= 4; i++) s += kraft[at(t + i * .06).ph]; return s / 9; };
    const cue = z => { const ph = z.ph === 'z' ? '2' : z.ph, l = []; X.c.forEach((c, i) => { if (c[0] === ph) l.push(i); }); return l.length ? l[Math.min(l.length - 1, Math.floor((z.ph === 'z' ? 1 : z.u) * l.length))] : -1; };
    return { D, at, spann, cue };
  }
  function markiere(g, U, X, z, i, m, W, H) {
    if (i < 0) return; const { S, e } = B.stand(), p = S.punkte, c = X.c[i], q = x => { const r = B.projekt(x); return [r[0] * W, r[1] * H]; }, pu = .5 + .5 * Math.sin(z.t * 5);
    const weit = a => Drei.len(Drei.sub(a, e)), seite = n => U.einseitig || U.haltR ? 'R' : weit(p[n + 'L']) < weit(p[n + 'R']) ? 'L' : 'R', NAM = { s: 'schulter', e: 'ellbogen', w: 'hand', k: 'knie', f: 'fuss' };
    const hand = P => { const k = P.punkte; return U.mitte ? Drei.mulS(Drei.add(k.handL, k.handR), .5) : k['hand' + (U.einseitig ? 'R' : U._hs || (U._hs = seite('hand')))]; };
    const wo = k => k === 'h' ? p.kopf : k === 'p' ? p.becken : k === 'w' ? hand(S) : k.length > 1 ? p[NAM[k[0]] + 'L'] : p[NAM[k] + (U.vorn || seite(NAM[k]))];
    let k = c[3], ort = null; g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = F; g.lineWidth = 2.5 * m;
    const linie = pts => { g.beginPath(); pts.forEach((x, j) => j ? g.lineTo(...x) : g.moveTo(...x)); g.stroke(); };
    if (k[0] === '~') {
      const n = k.slice(1), key = n + (U._hs || '') , T = U._weg || (U._weg = {}); if (!T[key]) T[key] = Array.from({ length: 21 }, (_, j) => { const Q = Drei._sk(Drei._J, U.pose(j / 20)); return n === 'w' ? hand(Q) : Q.punkte[NAM[n] + (U.vorn || (U._ks || (U._ks = seite(NAM[n]))))]; });
      const l = T[key].map(q), hin = c[0] !== '2', a = hin ? l[20] : l[0], f = hin ? l[18] : l[2], w = Math.atan2(a[1] - f[1], a[0] - f[0]); g.setLineDash([7 * m, 7 * m]); linie(l); g.setLineDash([]);
      if (Math.hypot(l[0][0] - l[20][0], l[0][1] - l[20][1]) > 14 * m) for (const s of [-1, 1]) linie([a, [a[0] - Math.cos(w + s * .5) * 11 * m, a[1] - Math.sin(w + s * .5) * 11 * m]]);
      ort = n === 'w' ? hand(S) : p[NAM[n] + (U.vorn || U._ks)];
    } else if (k === '-sp') { const l = p.ruecken.map(q); g.lineWidth = 4 * m; g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 5 * m; linie(l); g.shadowBlur = 0; ort = p.ruecken[3]; }
    else if (k[0] === '=') { const a = p.knieR, b = p.huefteR, l = [[a[0], a[1] - 120, a[2]], [a[0], b[1] + 160, a[2]]].map(q); g.setLineDash([7 * m, 6 * m]); linie(l); g.setLineDash([]); ort = b; }
    else if (k === 'e' && /45°/.test(c[1])) {
      const s = seite('ellbogen'), sh = p['schulter' + s], a = Drei.sub(p['ellbogen' + s], sh), l = Drei.len(a), e1 = Drei.mulS(a, 1 / l), e2 = Drei.nor(Drei.sub(p['huefte' + s], sh)), w = Math.acos(Drei.clamp(Drei.dot(e1, e2), -1, 1)), sl = (t, r) => { const A = Math.sin((1 - t) * w) / Math.sin(w), C = Math.sin(t * w) / Math.sin(w); return q([0, 1, 2].map(j => sh[j] + r * (A * e1[j] + C * e2[j]))); };
      g.fillStyle = 'rgba(255,159,10,.30)'; g.beginPath(); g.moveTo(...sl(0, 0)); for (let j = 0; j <= 14; j++) g.lineTo(...sl(j / 14, 170)); g.closePath(); g.fill(); linie([sl(0, l), sl(0, 0), sl(1, 330)]);
      const t = sl(.5, 245); g.font = `800 ${14 * m}px system-ui,-apple-system,sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 4 * m; g.strokeStyle = 'rgba(0,0,0,.8)'; g.strokeText('45°', ...t); g.fillStyle = '#ffd08a'; g.fillText('45°', ...t); nr(p['ellbogen' + s], 0); g.restore(); return;
    } else { ort = wo(k); const [x, y] = q(ort); g.globalAlpha = .9; g.beginPath(); g.arc(x, y, (17 + 4 * pu) * m, 0, 7); g.stroke(); g.globalAlpha = 1; if (k === 'f' && !U.einseitig && !U.vorn) { const o = q(p['fuss' + (seite('fuss') === 'L' ? 'R' : 'L')]); if (Math.hypot(o[0] - x, o[1] - y) > 44 * m) { g.beginPath(); g.arc(o[0], o[1], (17 + 4 * pu) * m, 0, 7); g.stroke(); } } }
    function nr(o, d) { let [x, y] = q(o); x = Math.min(W - 14 * m, Math.max(14 * m, x + d * m)); y = Math.min(H - 14 * m, Math.max(14 * m, y - d * m)); g.fillStyle = F; g.beginPath(); g.arc(x, y, 10.5 * m, 0, 7); g.fill(); g.lineWidth = 2 * m; g.strokeStyle = 'rgba(0,0,0,.55)'; g.stroke(); g.fillStyle = '#000'; g.font = `800 ${12.5 * m}px system-ui,-apple-system,sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(i + 1, x, y + .5 * m); }
    nr(ort, 21); g.restore();
  }
  async function lade() {
    if (!bereit) bereit = (async () => { const roh = Uint8Array.from(atob(MODELL_B64), c => c.charCodeAt(0)); M = Drei.lade(MODELL, await new Response(new Blob([roh]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); })();
    try { await bereit; } catch (e) { bereit = null; throw e; }
  }
  const has = id => !!UEB3D[id];
  // Zeigt eine Übung im Element st. gibt { zeichne(t), plan } zurück
  function zeige(st, id, X, mus) {
    const U = UEB3D[id]; if (!U.haupt) { U.haupt = mus[0].split(' '); U.hilfe = (mus[1] || '').split(' ').filter(Boolean); if (['lunge', 'walklunge', 'bulgarian', 'stepup', 'mountain', 'bicyclecrunch'].includes(id) || U.einseitig) U.vorn = 'R'; U._k = Drei.kamera(U); U.boden = U._k.boden; }
    if (!cv || !B) { cv = document.createElement('canvas'); cv.width = cv.height = 300; B = Drei.betrachter(cv, M, null, { aufnahme: !!window.DREI_TEST }); if (!B) throw new Error('kein WebGL2'); cv.addEventListener('webglcontextlost', e => { e.preventDefault(); B = null; cv = null; }); }
    B.setze(U); const o = document.createElement('canvas'), oc = o.getContext('2d'); st.textContent = ''; st.append(cv, o);
    const P = plan(X), K = U._k; let { az, el, d } = K, aus = 0, ph = 0, ab = 0, zu = -1e9, alt = 0; const F_ = new Map(), ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches, d0 = d;
    st.onpointerdown = e => { try { st.setPointerCapture(e.pointerId); } catch (_) {} F_.set(e.pointerId, [e.clientX, e.clientY]); ab = 0; az += aus; aus = 0; ph = 0; };
    st.onpointermove = e => { const p = F_.get(e.pointerId); if (!p) return; const n = [e.clientX, e.clientY]; if (F_.size === 1) { az -= (n[0] - p[0]) * .5; el = Drei.clamp(el + (n[1] - p[1]) * .35, -4, 86); } F_.set(e.pointerId, n); if (F_.size === 2) { const [a, b] = [...F_.values()], l = Math.hypot(a[0] - b[0], a[1] - b[1]); if (ab) d = Drei.clamp(d * ab / l, d0 * .4, d0 * 1.25); ab = l; } };
    st.onpointerup = st.onpointercancel = e => { F_.delete(e.pointerId); ab = 0; zu = performance.now(); };
    st.onwheel = e => { e.preventDefault(); d = Drei.clamp(d * (1 + e.deltaY * .001), d0 * .4, d0 * 1.25); };
    return { plan: P, zeichne(t, ts) {
      if (!B) throw new Error('Kontext verloren'); const r = Math.min(2, window.devicePixelRatio || 1), w = Math.round(st.clientWidth * r), h = Math.round(st.clientHeight * r); if (!w) return null; if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; } if (o.width !== w || o.height !== h) { o.width = w; o.height = h; }
      const dt = Math.min(.05, (ts - alt) / 1000 || 0); alt = ts; if (!F_.size && !ruhig && ts - zu > 2500) { ph += dt; aus = 34 * Math.sin(ph * .24); }
      const z = P.at(t), i = P.cue(z); B.zeichne(X.st ? 0 : z.v, { az: az + aus, el, d, ziel: K.ziel }, P.spann(t)); oc.clearRect(0, 0, w, h); markiere(oc, U, X, z, i, r * .92, w, h); return { z, i };
    } };
  }
  return { lade, has, zeige };
})();
window.Drei3 = Drei3;
