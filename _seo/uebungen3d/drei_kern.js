/* 3D-Übungsfigur: ein Modell, viele Übungen. WebGL2 ohne Bibliothek.
   Haut: Gelenk-Skinning. Muskeln: Fasern zwischen Ursprung und Ansatz, dehnen sich und werden beim Verkürzen dicker. */
const Drei = (() => {
  // ---------- Rechnen (Matrix 3x3 zeilenweise + Verschiebung) ----------
  const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], mulS = (a, s) => [a[0] * s, a[1] * s, a[2] * s];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const len = a => Math.hypot(a[0], a[1], a[2]), nor = a => mulS(a, 1 / (len(a) || 1)), mix = (a, b, t) => a + (b - a) * t, mix3 = (a, b, t) => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)];
  const orth = (v, a) => nor(sub(v, mulS(a, dot(v, a)))), clamp = (x, a, b) => Math.max(a, Math.min(b, x)), glatt = x => (x = clamp(x, 0, 1), x * x * (3 - 2 * x));
  const RA = (a, b, c, d, e, f, g, h, i) => [a, b, c, d, e, f, g, h, i], ID = RA(1, 0, 0, 0, 1, 0, 0, 0, 1);
  const rv = (R, v) => [R[0] * v[0] + R[1] * v[1] + R[2] * v[2], R[3] * v[0] + R[4] * v[1] + R[5] * v[2], R[6] * v[0] + R[7] * v[1] + R[8] * v[2]];
  const rr = (A, B) => { const o = []; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) o.push(A[i * 3] * B[j] + A[i * 3 + 1] * B[j + 3] + A[i * 3 + 2] * B[j + 6]); return o; };
  const tr = R => [R[0], R[3], R[6], R[1], R[4], R[7], R[2], R[5], R[8]];
  const rot = (a, w) => { a = nor(a); const c = Math.cos(w), s = Math.sin(w), t = 1 - c, [x, y, z] = a; return [t * x * x + c, t * x * y - s * z, t * x * z + s * y, t * x * y + s * z, t * y * y + c, t * y * z - s * x, t * x * z - s * y, t * y * z + s * x, t * z * z + c]; };
  const basis = (a, b) => { const c = cross(a, b); return [a[0], b[0], c[0], a[1], b[1], c[1], a[2], b[2], c[2]]; }; // Spalten a, b, a×b
  const swing = (a, b) => { a = nor(a); b = nor(b); const c = cross(a, b), s = len(c), k = dot(a, b); return s < 1e-6 ? ID : rot(c, Math.atan2(s, k)); };
  const quat = R => { const t = R[0] + R[4] + R[8]; let q; if (t > 0) { const s = Math.sqrt(t + 1) * 2; q = [(R[7] - R[5]) / s, (R[2] - R[6]) / s, (R[3] - R[1]) / s, s / 4]; } else if (R[0] > R[4] && R[0] > R[8]) { const s = Math.sqrt(1 + R[0] - R[4] - R[8]) * 2; q = [s / 4, (R[1] + R[3]) / s, (R[2] + R[6]) / s, (R[7] - R[5]) / s]; } else if (R[4] > R[8]) { const s = Math.sqrt(1 + R[4] - R[0] - R[8]) * 2; q = [(R[1] + R[3]) / s, s / 4, (R[5] + R[7]) / s, (R[2] - R[6]) / s]; } else { const s = Math.sqrt(1 + R[8] - R[0] - R[4]) * 2; q = [(R[2] + R[6]) / s, (R[5] + R[7]) / s, s / 4, (R[3] - R[1]) / s]; } return q; };
  const mitte = (A, B, t) => { const a = quat(A); let b = quat(B), d = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]; if (d < 0) b = b.map(x => -x); const q = a.map((x, i) => mix(x, b[i], t)), l = Math.hypot(...q), [x, y, z, w] = q.map(v => v / l);
    return [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]; };
  const um = (R, ruhe, neu) => ({ R, t: sub(neu, rv(R, ruhe)) }), auf = (M, p) => add(rv(M.R, p), M.t);

  // ---------- Pose: aus wenigen Angaben alle Knochen ----------
  function skelett(J, P) {
    const B = new Array(43), X = [1, 0, 0], g = Math.PI / 180, sp = (p, s) => [p[0] * s, p[1], p[2]];
    const bk = P.rumpf || {}, R0 = P.R || ID, M0 = um(R0, J.becken, P.becken);
    const biege = (M, piv, w, dreh = 0, neig = 0) => { let R = rr(M.R, rot(X, w * g)); if (dreh) R = rr(R, rot([0, 0, 1], dreh * g)); if (neig) R = rr(R, rot([0, 1, 0], neig * g)); return um(R, piv, auf(M, piv)); };
    B[0] = M0; B[1] = biege(M0, J.becken, (bk.lende || 0)); B[2] = biege(B[1], J.brust, (bk.brust || 0), bk.dreh || 0); B[3] = biege(B[2], J.hals, (bk.hals || 0)); B[4] = biege(B[3], J.kopf, (bk.kopf || 0));
    const punkte = {};
    [1, -1].forEach((s, si) => {
      const o = si ? 16 : 5, q = p => sp(p, s), A = P.arme[si] || P.arme[0];
      // Schultergürtel: zurück/vor, hoch/tief
      const sg = A.schulter || [0, 0], sc = q(J.sc); let Rs = rr(B[2].R, rr(rot([0, 0, 1], s * sg[0] * g), rot([0, 1, 0], -s * sg[1] * g))); B[o] = um(Rs, sc, auf(B[2], sc));
      const sh0 = q(J.schulter), el0 = q(J.ellb), ha0 = q(J.hand), sh = auf(B[o], sh0), l1 = len(sub(el0, sh0)), l2 = len(sub(ha0, el0));
      const d0 = nor(sub(el0, sh0)), f0 = nor(sub(ha0, el0)), a0 = nor(sub(q(J.mcp), ha0)), k0 = orth([s, 0, 0], a0), palm0 = mulS(cross(a0, k0), s), gr0 = add(add(q(J.mcp), mulS(a0, -20)), mulS(palm0, A.palm == null ? 31 : A.palm)), H0 = tr(basis(a0, k0));
      const hand = a1 => rr(basis(a1, orth(A.daumen, a1)), H0), zwei = (W, pol) => { const v = sub(W, sh), d = clamp(len(v), Math.abs(l1 - l2) + 8, l1 + l2 - 1.2), a = nor(v), c = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, l1 * l1 - c * c)); fehl = len(v) - d; return [add(sh, mulS(a, d)), add(add(sh, mulS(a, c)), mulS(orth(pol, a), h))]; };
      let fehl = 0, W, el, RH, pol = A.ellbogen || [s, .3, -.3];
      if (A.ob) { el = add(sh, mulS(nor(A.ob), l1)); W = add(el, mulS(nor(A.un), l2)); RH = hand(nor(A.hand || A.un)); const v = sub(W, sh), a = nor(v), p = sub(sub(el, sh), mulS(a, dot(sub(el, sh), a))); if (len(p) > 14) pol = p; }
      else { const G = typeof A.griff === 'function' ? A.griff(sh, B[2].R, s, B) : A.griff; let a1 = A.hand ? nor(A.hand) : null;
        if (A.gelenk) { const g1 = typeof A.gelenk === 'function' ? A.gelenk(sh, B[2].R, s, B) : A.gelenk; [W, el] = zwei(g1, pol); RH = hand(a1 || nor(sub(W, el))); }
        else { if (!a1) { a1 = nor(sub(G, sh)); for (let i = 0; i < 7; i++) { const w = sub(G, rv(hand(a1), sub(gr0, ha0))), z = zwei(w, pol); a1 = nor(add(a1, mulS(nor(sub(z[0], z[1])), 1.4))); } } RH = hand(a1); [W, el] = zwei(sub(G, rv(RH, sub(gr0, ha0))), pol); } }
      const a1 = rv(RH, a0), k1 = rv(RH, k0), a = nor(sub(W, sh)), n = nor(cross(orth(pol, a), a));
      const d1 = nor(sub(el, sh)), f1 = nor(sub(W, el)), n0 = [-1, 0, 0], RU = rr(basis(d1, orth(n, d1)), tr(basis(d0, orth(n0, d0)))), RF = rr(basis(f1, orth(n, f1)), tr(basis(f0, orth(n0, f0))));
      const RU0 = rr(swing(rv(Rs, d0), d1), Rs), kF = orth(rv(RF, k0), f1), kH = orth(rv(RH, k0), f1), tw = Math.atan2(dot(cross(kF, kH), f1), dot(kF, kH)), RF1 = rr(rot(f1, tw), RF);
      B[o + 1] = um(mitte(Rs, RU0, .5), sh0, sh); B[o + 2] = um(RU0, sh0, sh); B[o + 3] = um(RU, sh0, sh); B[o + 4] = um(mitte(RU, RF, .5), el0, el); B[o + 5] = um(RF, el0, el); B[o + 6] = um(RF1, ha0, W); B[o + 7] = um(RH, ha0, W);
      const fi = A.finger == null ? 1 : A.finger, m0 = q(J.mcp), pi0 = q(J.pip), ax = mulS(k0, -s), R1 = rr(RH, rot(ax, -75 * g * fi)), m1 = auf(B[o + 7], m0); B[o + 8] = um(R1, m0, m1); const R2 = rr(R1, rot(ax, -75 * g * fi)); B[o + 9] = um(R2, pi0, auf(B[o + 8], pi0)); const di0 = q(J.dip); B[41 + si] = um(rr(R2, rot(ax, -40 * g * fi)), di0, auf(B[o + 9], di0));
      const th0 = q(J.dau), t0 = nor(sub(q(J.daut), th0)), t1 = nor(mix3(t0, add(add(mulS(a0, .10), mulS(k0, -.62)), mulS(palm0, .76)), fi)); B[o + 10] = um(rr(RH, swing(t0, t1)), th0, auf(B[o + 7], th0));
      punkte[si ? 'ellbogenR' : 'ellbogenL'] = el; { const L_ = si ? 'R' : 'L', p1 = rv(RH, palm0), gp = add(W, rv(RH, sub(gr0, ha0))); punkte['hand' + L_] = gp; punkte['griff' + L_] = { R: [k1[0], a1[0], p1[0], k1[1], a1[1], p1[1], k1[2], a1[2], p1[2]], t: gp }; punkte['fehl' + L_] = fehl; } punkte[si ? 'schulterR' : 'schulterL'] = sh;
    });
    [1, -1].forEach((s, si) => {
      const o = si ? 33 : 27, q = p => sp(p, s), L = P.beine[si] || P.beine[0], hi0 = q(J.huefte), kn0 = q(J.knie), fu0 = q(J.fuss), hi = auf(M0, hi0), l1 = len(sub(kn0, hi0)), l2 = len(sub(fu0, kn0));
      let F, kn, pk = L.knie || [s * .1, -1, 0], fl = 0;
      if (L.ob) { kn = add(hi, mulS(nor(L.ob), l1)); F = add(kn, mulS(nor(L.un), l2)); const a = nor(sub(F, hi)), p = sub(sub(kn, hi), mulS(a, dot(sub(kn, hi), a))); if (len(p) > 18) pk = p; }
      else { const v = sub(L.knoechel, hi), d = clamp(len(v), 60, l1 + l2 - 1), a = nor(v), c = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(Math.max(0, l1 * l1 - c * c)); fl = len(v) - d; F = add(hi, mulS(a, d)); kn = add(add(hi, mulS(a, c)), mulS(orth(pk, a), h)); }
      const a_ = nor(sub(F, hi)), n = nor(cross(orth(pk, a_), a_));
      const d0 = nor(sub(kn0, hi0)), f0 = nor(sub(fu0, kn0)), RL = rr(basis(nor(sub(kn, hi)), orth(n, nor(sub(kn, hi)))), tr(basis(d0, orth(X, d0)))), RM = rr(basis(nor(sub(F, kn)), orth(n, nor(sub(F, kn)))), tr(basis(f0, orth(X, f0)))), z1 = nor(L.zehen), u1 = orth(L.oben || [0, 0, 1], z1), z0 = nor([.12 * s, -1, 0]), RB = rr(basis(z1, u1), tr(basis(z0, orth([0, 0, 1], z0))));
      B[o] = um(mitte(M0.R, RL, .5), hi0, hi); B[o + 1] = um(RL, hi0, hi); B[o + 2] = um(mitte(RL, RM, .5), kn0, kn); B[o + 3] = um(RM, kn0, kn); B[o + 4] = um(RB, fu0, F); { const zp = q(J.zeh); zp[1] += 18; B[o + 5] = L.zeh ? um(rr(RB, rot(X, -L.zeh * g)), zp, auf(B[o + 4], zp)) : B[o + 4]; } B[39 + si] = B[o + 2];
      punkte[si ? 'knieR' : 'knieL'] = kn; punkte[si ? 'fussR' : 'fussL'] = F; punkte[si ? 'ballenR' : 'ballenL'] = auf(B[o + 4], q(J.zeh)); punkte[si ? 'huefteR' : 'huefteL'] = hi; punkte[si ? 'fehlBR' : 'fehlBL'] = fl; punkte[si ? 'beinR' : 'beinL'] = [B[o + 1], B[o + 3], B[o + 4]];
    });
    punkte.kopf = auf(B[4], [0, -60, 1560]); punkte.becken = auf(B[0], [0, -62, 860]); punkte.brust = auf(B[2], [0, -150, 1250]); punkte.ruecken = [[0, 34, 870], [1, 12, 990], [1, 14, 1060], [2, 40, 1180], [2, 44, 1270], [2, 24, 1350]].map(([b, y, z]) => auf(B[b], [0, y, z]));
    return { B, punkte };
  }

  // ---------- Modell laden ----------
  const TY = { int16: Int16Array, int8: Int8Array, uint8: Uint8Array, uint16: Uint16Array };
  function lade(J, buf) {
    const g = n => { const [o, c, t] = J.H[n]; return new TY[t](buf, o, c); };
    const idx = n => { const d = g(n), o = new Uint16Array(d.length); let a = 0; for (let i = 0; i < d.length; i++) { const z = d[i]; a = (a + ((z >>> 1) ^ -(z & 1))) & 65535; o[i] = a; } return o; };
    const spalten = (n, k) => { const a = g(n), m = a.length / k, o = new Float32Array(a.length); for (let i = 0; i < m; i++) for (let j = 0; j < k; j++) o[i * k + j] = a[j * m + i]; return o; };
    const hv = spalten('hv', 3).map(x => x / J.Q), hn = spalten('hn', 3).map(x => x / 127), hb = spalten('hb', 4), hw = spalten('hw', 4).map(x => x / 255), hd = Float32Array.from(g('hd'), x => x / 255);
    const mv = spalten('mv', 3), mn = spalten('mn', 3), mu = g('mu'), ms = g('ms'), mt = g('mt'), mb = spalten('mb', 4), mw = spalten('mw', 4), mf = idx('mf'), nv = mu.length, GR = [];
    J.U.forEach(u => { if (!GR.includes(u.g)) GR.push(u.g); });
    // je Punkt: Ursprung, Ansatz, Versatz, Normale, (t, s, Knochen0, Knochen1), Gruppe
    const V = new Float32Array(nv * 2 * 26), F = new Uint16Array(mf.length * 2), re = b => b < 5 ? b : b < 16 ? b + 11 : b >= 39 ? b + 1 : b + 6;
    for (let m = 0; m < 2; m++) { const s = m ? -1 : 1;
      for (let i = 0; i < nv; i++) { const u = J.U[mu[i]], p = [mv[i * 3] / J.Q, mv[i * 3 + 1] / J.Q, mv[i * 3 + 2] / J.Q], S = ms[i] / 255 * 7, k = Math.min(6, S | 0), f = S - k, O = mix3(u.O[k], u.O[k + 1], f), I = mix3(u.I[k], u.I[k + 1], f), t = mt[i] / 255, c = mix3(O, I, t), d = sub(p, c), q = (m * nv + i) * 26, w = 1 / 255;
        V.set([O[0] * s, O[1], O[2], I[0] * s, I[1], I[2], d[0] * s, d[1], d[2], mn[i * 3] / 127 * s, mn[i * 3 + 1] / 127, mn[i * 3 + 2] / 127, t, ms[i] / 255, m ? re(u.b0) : u.b0, m ? re(u.b1) : u.b1, u.h, mu[i] * 2 + m, ...[0, 1, 2, 3].map(k => m ? re(mb[i * 4 + k]) : mb[i * 4 + k]), ...[0, 1, 2, 3].map(k => mw[i * 4 + k] * w)], q); }
      for (let i = 0; i < mf.length; i += 3) { const a = mf[i] + m * nv, b = mf[i + 1] + m * nv, c = mf[i + 2] + m * nv; F.set(m ? [a, c, b] : [a, b, c], m * mf.length + i); } }
    const n = hd.length, hk = g('hk'), hu = g('hu'), H = new Float32Array(n * 17); for (let i = 0; i < n; i++) { H.set(hv.subarray(i * 3, i * 3 + 3), i * 17); H.set(hn.subarray(i * 3, i * 3 + 3), i * 17 + 3); H.set(hb.subarray(i * 4, i * 4 + 4), i * 17 + 6); H.set(hw.subarray(i * 4, i * 4 + 4), i * 17 + 10); H[i * 17 + 14] = hd[i]; H[i * 17 + 15] = hk[i] / 4; H[i * 17 + 16] = hu[i]; }
    return { J: J.J, U: J.U, re, GR, M: { V, F }, H: { V: H, F: idx('hf') } };
  }

  // ---------- Geräte aus einfachen Körpern ----------
  function koerper() {
    const V = [], F = [];
    const netz = (v, n, f, col) => { const o = V.length / 10; for (let i = 0; i < v.length; i++) V.push(...v[i], ...n[i], ...col); f.forEach(t => F.push(o + t[0], o + t[1], o + t[2])); };
    const stab = (a, b, r, col, seg = 20, r2 = r) => { const d = nor(sub(b, a)), u = orth(Math.abs(d[2]) < .9 ? [0, 0, 1] : [1, 0, 0], d), w = cross(d, u), v = [], n = [], f = [];
      for (let e = 0; e < 2; e++) for (let i = 0; i < seg; i++) { const p = i / seg * 2 * Math.PI, k = add(mulS(u, Math.cos(p)), mulS(w, Math.sin(p))); v.push(add(e ? b : a, mulS(k, e ? r2 : r))); n.push(k); }
      for (let i = 0; i < seg; i++) { const j = (i + 1) % seg; f.push([i, j, seg + j], [i, seg + j, seg + i]); }
      for (let e = 0; e < 2; e++) { const o = v.length, nn = mulS(d, e ? 1 : -1); v.push(e ? b : a); n.push(nn); for (let i = 0; i < seg; i++) { v.push(v[e * seg + i]); n.push(nn); } for (let i = 0; i < seg; i++) { const j = (i + 1) % seg; f.push(e ? [o, o + 1 + i, o + 1 + j] : [o, o + 1 + j, o + 1 + i]); } }
      netz(v, n, f, col); };
    // Scheibe mit abgerundeten Kanten (Drehkörper um a→b)
    const dreh = (a, d, prof, col, seg = 40) => { const u = orth(Math.abs(d[2]) < .9 ? [0, 0, 1] : [1, 0, 0], d), w = cross(d, u), v = [], n = [], f = [], m = prof.length;
      for (let i = 0; i < seg; i++) { const p = i / seg * 2 * Math.PI, k = add(mulS(u, Math.cos(p)), mulS(w, Math.sin(p))); prof.forEach(([x, r], j) => { const A = prof[Math.max(0, j - 1)], B = prof[Math.min(m - 1, j + 1)], tx = B[0] - A[0], tr_ = B[1] - A[1], l = Math.hypot(tx, tr_) || 1; v.push(add(a, add(mulS(d, x), mulS(k, r)))); n.push(add(mulS(k, tx / l), mulS(d, -tr_ / l))); }); }
      for (let i = 0; i < seg; i++) for (let j = 0; j < m - 1; j++) { const p = i * m + j, q = ((i + 1) % seg) * m + j; f.push([p, q, q + 1], [p, q + 1, p + 1]); } netz(v, n, f, col); };
    // Quader mit runden Kanten: c Mitte, h halbe Maße, r Radius, R Drehung
    const kasten = (c, h, r, col, R = ID) => { const S = 5, v = [], n = [], f = []; r = Math.min(r, ...h);
      [[0, 1, 2], [1, 2, 0], [2, 0, 1]].forEach(([a, b, d]) => [1, -1].forEach(sg => { const o = v.length, U = [-1, ...Array.from({ length: S }, (_, i) => -1 + 0 * i), 1]; const kn = []; for (let i = 0; i <= S; i++) kn.push([-1, i / S]); for (let i = 0; i <= S; i++) kn.push([1, i / S]);
        const K = kn.length; for (let i = 0; i < K; i++) for (let j = 0; j < K; j++) { const g = ([s, t]) => s < 0 ? { p: -1, w: -(1 - t) } : { p: 1, w: t }, x = g(kn[i]), y = g(kn[j]), nn = [0, 0, 0]; nn[a] = Math.tan(x.w * Math.PI / 4); nn[b] = Math.tan(y.w * Math.PI / 4); nn[d] = sg; const q = nor(nn), p = [0, 0, 0]; p[a] = x.p * (h[a] - r); p[b] = y.p * (h[b] - r); p[d] = sg * (h[d] - r); v.push(add(c, rv(R, add(p, mulS(q, r))))); n.push(rv(R, q)); }
        for (let i = 0; i < K - 1; i++) for (let j = 0; j < K - 1; j++) { const p = o + i * K + j; f.push(sg > 0 ? [p, p + K, p + K + 1] : [p, p + K + 1, p + K], sg > 0 ? [p, p + K + 1, p + 1] : [p, p + 1, p + K + 1]); } })); netz(v, n, f, col); };
    return { V, F, stab, dreh, kasten };
  }
  const STAHL = [.72, .75, .8, .9], DUNKEL = [.17, .18, .21, .35], POLSTER = [.13, .14, .17, .15], GUMMI = [.10, .105, .12, .25], BLAU = [.16, .42, .86, .35], ROHR = [.36, .39, .45, .6];
  function scheibe(k, x, r, th, col) { const s = Math.sign(x), d = [s, 0, 0]; k.dreh([x, 0, 0], d, [[0, 26], [0, r * .42], [5, r * .46], [5, r * .8], [0, r * .85], [0, r - 5], [5, r], [th - 5, r], [th, r - 5], [th, r * .85], [th - 5, r * .8], [th - 5, r * .46], [th, r * .42], [th, 26]], col, 48); }
/*GERAETE*/
  // ---------- Schattierer ----------
  const KOPF = `#version 300 es
precision highp float;precision highp int;
`, KN = `uniform vec4 uB[129];
vec3 bp(int i,vec3 p){vec4 q=vec4(p,1.);return vec3(dot(uB[i*3],q),dot(uB[i*3+1],q),dot(uB[i*3+2],q));}
vec3 bd(int i,vec3 p){return vec3(dot(uB[i*3].xyz,p),dot(uB[i*3+1].xyz,p),dot(uB[i*3+2].xyz,p));}
`, VM = KOPF + KN + `layout(location=0) in vec3 aO;layout(location=1) in vec3 aI;layout(location=2) in vec3 aD;layout(location=3) in vec3 aN;layout(location=4) in vec4 aT;layout(location=5) in vec2 aG;layout(location=6) in vec4 aB;layout(location=7) in vec4 aW;
uniform mat4 uP;uniform vec4 uU[61];uniform float uSpann;out vec3 vN,vW;out vec4 vT;out float vA,vK;
vec3 dreh(vec3 v,vec3 a,vec3 b){vec3 c=cross(a,b);float k=dot(a,b);return v*k+cross(c,v)+c*dot(c,v)/(1.+k+1e-4);}
void main(){int id=int(aG.y+.5);vec4 U=uU[id/2];float t=aT.x,ak=U.z*(U.w<.5||abs(U.w-1.-float(id&1))<.5?1.:0.),k;vec3 p,n;float bauch=smoothstep(0.,.25,t)*smoothstep(1.,.75,t);
if(aG.x>.5){k=clamp(sqrt((id&1)==1?U.y:U.x),.82,1.3);vec3 a=normalize(aI-aO),o=aD,l=a*dot(o,a);o=l+(o-l)*mix(1.,k*(1.+ak*uSpann*.05),bauch);vec3 r=mix(aO,aI,t)+o;p=n=vec3(0.);for(int i=0;i<4;i++){int b=int(aB[i]+.5);p+=aW[i]*bp(b,r);n+=aW[i]*bd(b,aN);}}
else{int b0=int(aT.z+.5),b1=int(aT.w+.5);vec3 O=bp(b0,aO),I=bp(b1,aI),r=bd(b0,aI-aO),d=I-O;float l0=length(r),l1=length(d);vec3 a=r/l0,b=d/l1;k=mix(1.,clamp(sqrt(l0/l1),.80,1.38)*(1.+ak*uSpann*.07),bauch);
vec3 o=dreh(bd(b0,aD),a,b);vec3 along=b*dot(o,b);o=along+(o-along)*k;o=mix(o,bd(b1,aD),smoothstep(.78,1.,t));n=dreh(bd(b0,aN),a,b);n=mix(n,bd(b1,aN),smoothstep(.78,1.,t));p=mix(O,I,t)+o;}
vW=p;vN=n;vT=vec4(aT.xy,aG);vA=ak;vK=k;gl_Position=uP*vec4(p,1.);}`,
  LICHT = `uniform vec3 uE;uniform vec3 uL,uL2;
float ao(vec3 n){return .5+.5*n.z;}
`, FM = KOPF + LICHT + `in vec3 vN,vW;in vec4 vT;in float vA,vK;uniform float uSpann,uNurGlut;out vec4 o;
float h(float x){return fract(sin(x*127.1)*43758.5);}
float faser(float s){float i=floor(s),f=fract(s);return mix(h(i),h(i+1.),f*f*(3.-2.*f));}
void main(){vec3 n=normalize(vN),v=normalize(uE-vW);if(dot(n,v)<0.)n=-n;float s=vT.y*46.+floor(vT.w*.5)*17.+vT.x*1.5,f=faser(s)*.55+faser(s*2.7)*.45;float ende=1.-smoothstep(0.,.07,vT.x)*smoothstep(1.,.93,vT.x);
vec3 grau=mix(vec3(.47,.45,.45),vec3(.66,.64,.63),f),rot=mix(vec3(.62,.045,.03),vec3(1.,.20,.11),f);rot=mix(vec3(.86,.42,.24)*mix(.8,1.1,f),rot,smoothstep(.3,.85,vA));float an=smoothstep(.02,.25,vA);vec3 c=mix(grau,rot,an);c=mix(c,vec3(.80,.74,.70),ende*(.55-.25*an));
float d=max(dot(n,uL),0.),d2=max(dot(n,uL2),0.),r=pow(1.-max(dot(n,v),0.),3.),sp=pow(max(dot(n,normalize(uL+v)),0.),34.);
vec3 x=c*(.30+.18*ao(n)+.72*d+.22*d2)+vec3(1.)*sp*.20*(.6+.4*f)+vec3(.55,.68,.9)*r*.22*(1.-an);float glut=vA*(.30+.55*uSpann);x+=vec3(1.,.13,.05)*glut*(.32+.5*r)*an;
if(uNurGlut>.5){o=vec4(vec3(1.,.16,.07)*smoothstep(.55,1.,vA)*(.35+.65*uSpann),1.);return;}
o=vec4(pow(x,vec3(.92)),1.);}`,
  VH = KOPF + KN + `layout(location=0) in vec3 aP;layout(location=1) in vec3 aN;layout(location=2) in vec4 aB;layout(location=3) in vec4 aW;layout(location=4) in vec3 aD;uniform mat4 uP;uniform float uDick;uniform vec4 uU[61];out vec3 vN,vW;out float vD,vA;
void main(){vec3 p=vec3(0.),n=p;for(int i=0;i<4;i++){int b=int(aB[i]+.5);p+=aW[i]*bp(b,aP);n+=aW[i]*bd(b,aN);}n=normalize(n);p+=n*(uDick<0.?-aD.y*max(0.,1.-aD.x*2.2):uDick);vW=p;vN=n;vD=aD.x;{vec4 q=uU[int(aD.z+.5)];vA=q.z*(q.w<.5||(q.w>1.5)==(aP.x<0.)?1.:0.);}gl_Position=uP*vec4(p,1.);}`,
  FH = KOPF + LICHT + `in vec3 vN,vW;in float vD;uniform float uHell;out vec4 o;
void main(){vec3 n=normalize(vN),v=normalize(uE-vW);float c=max(dot(n,v),0.),f=pow(1.-c,2.1),d=max(dot(n,uL),0.),sp=pow(max(dot(n,normalize(uL+v)),0.),48.);
vec3 glas=mix(vec3(.62,.72,.82),vec3(.80,.90,1.),f),haut=vec3(.62,.58,.57)*(.38+.62*d+.2*ao(n))+vec3(.5,.6,.75)*f*.35;vec3 x=mix(glas*(.55+.5*d),haut,vD);float a=mix(.07+.62*f,.62+.3*f,vD);x+=sp*.5;a=max(a,sp*.35);o=vec4(x*a,a);}`,
  FK = KOPF + LICHT + `in vec3 vN,vW;in float vD,vA;uniform float uSpann;out vec4 o;void main(){if(vD>.4)discard;vec3 n=normalize(vN),v=normalize(uE-vW);if(dot(n,v)<0.)n=-n;float d=max(dot(n,uL),0.),r=pow(1.-max(dot(n,v),0.),3.);float an=smoothstep(.02,.25,vA);vec3 rot=mix(vec3(.74,.33,.18),vec3(.70,.09,.055),smoothstep(.3,.85,vA)),c=mix(vec3(.47,.445,.44),rot,an);vec3 x=c*(.32+.2*ao(n)+.62*d)+vec3(.5,.6,.8)*r*.08*(1.-an)+vec3(1.,.13,.05)*vA*(.30+.55*uSpann)*.2*an;o=vec4(x,1.);}`,
  VG = KOPF + `layout(location=0) in vec3 aP;layout(location=1) in vec3 aN;layout(location=2) in vec4 aC;uniform mat4 uP;uniform vec3 uT;uniform mat3 uM;out vec3 vN,vW;out vec4 vC;void main(){vW=uM*aP+uT;vN=uM*aN;vC=aC;gl_Position=uP*vec4(vW,1.);}`,
  FG = KOPF + LICHT + `in vec3 vN,vW;in vec4 vC;out vec4 o;void main(){vec3 n=normalize(vN),v=normalize(uE-vW);if(dot(n,v)<0.)n=-n;float d=max(dot(n,uL),0.),d2=max(dot(n,uL2),0.),r=pow(1.-max(dot(n,v),0.),3.),m=vC.a;float sp=pow(max(dot(n,normalize(uL+v)),0.),mix(14.,70.,m));vec3 rf=reflect(-v,n);float hor=smoothstep(-.2,.7,rf.z);
vec3 x=vC.rgb*(.30+.22*ao(n)+.62*d+.2*d2)*mix(1.,.72,m)+vC.rgb*hor*m*.45+sp*mix(.10,.75,m)+vec3(.5,.62,.85)*r*.22;o=vec4(x,1.);}`,
  FS = KOPF + `out vec4 o;void main(){o=vec4(1.);}`,
  FX = KOPF + `out vec4 o;void main(){o=vec4(0.,0.,0.,1.);}`,
  VQ = KOPF + `out vec2 u;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);u=p;gl_Position=vec4(p*2.-1.,0.,1.);}`,
  FB = KOPF + `in vec2 u;uniform sampler2D uX;uniform vec2 uR;out vec4 o;void main(){vec4 c=texture(uX,u)*.2;float w[4]=float[4](.17,.12,.075,.035);for(int i=0;i<4;i++){vec2 d=uR*(float(i)*1.6+1.2);c+=(texture(uX,u+d)+texture(uX,u-d))*w[i];}o=c;}`,
  FA = KOPF + `in vec2 u;uniform sampler2D uX;uniform float uS;out vec4 o;void main(){vec3 c=texture(uX,u).rgb*uS;o=vec4(c,0.);}`,
  VF = KOPF + `uniform mat4 uP;uniform vec4 uF;out vec2 q;out vec2 u;void main(){vec2 p=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;q=p;u=p*.5+.5;gl_Position=uP*vec4(uF.xy+p*uF.zw,0.,1.);}`,
  FF = KOPF + `in vec2 q,u;uniform sampler2D uX;uniform vec4 uF;uniform vec3 uFarbe;uniform float uZug;out vec4 o;void main(){float r=length(q),s=texture(uX,u).r;vec2 w=q*uF.zw/250.;w.y-=uZug;vec2 g=abs(fract(w-.5)-.5)/fwidth(w);float l=1.-min(min(g.x,g.y),1.);float rand=smoothstep(1.,.35,r);vec3 c=uFarbe*(1.+.5*l*.35);float a=rand*.9;c*=1.-.72*smoothstep(0.,1.,s);o=vec4(c*a,a);}`;

  function betrachter(cv, modell, U, opt = {}) {
    const gl = cv.getContext('webgl2', { alpha: true, antialias: true, premultipliedAlpha: true, preserveDrawingBuffer: !!opt.aufnahme }); if (!gl) return null;
    const prog = (v, f) => { const p = gl.createProgram(); [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(([t, s]) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); gl.attachShader(p, x); }); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); const u = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const k = gl.getActiveUniform(p, i).name; u[k.replace('[0]', '')] = gl.getUniformLocation(p, k); } return { p, u }; };
    const vao = (V, F, teile) => { const a = gl.createVertexArray(); gl.bindVertexArray(a); const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, V instanceof Float32Array ? V : new Float32Array(V), gl.STATIC_DRAW); const st = teile.reduce((x, y) => x + y, 0) * 4; let o = 0; teile.forEach((n, i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, gl.FLOAT, false, st, o); o += n * 4; }); const e = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, e); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, F instanceof Uint16Array ? F : new Uint16Array(F), gl.STATIC_DRAW); gl.bindVertexArray(null); return { a, n: F.length }; };
    const mal = x => { gl.bindVertexArray(x.a); gl.drawElements(gl.TRIANGLES, x.n, gl.UNSIGNED_SHORT, 0); };
    const pM = prog(VM, FM), pH = prog(VH, FH), pG = prog(VG, FG), pK = prog(VH, FK), sM = prog(VM, FS), sH = prog(VH, FS), sG = prog(VG, FS), pX = prog(VG, FX), pB = prog(VQ, FB), pA = prog(VQ, FA), pF = prog(VF, FF);
    const M = vao(modell.M.V, modell.M.F, [3, 3, 3, 3, 4, 2, 4, 4]), H = vao(modell.H.V, modell.H.F, [3, 3, 4, 4, 3]), Gz = new Map(); let G = [];
    const ziel = (n, tiefe) => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, n, n, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([a, b]) => gl.texParameteri(gl.TEXTURE_2D, a, b)); const f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); if (tiefe) { const r = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, r); gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT16, n, n); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, r); } return { t, f, n }; };
    const s1 = ziel(256, false), s2 = ziel(256, false), g1 = ziel(256, true), g2 = ziel(256, false), leer = gl.createVertexArray();
    const persp = (fov, asp, n, f) => { const t = 1 / Math.tan(fov / 2); return [t / asp, 0, 0, 0, 0, t, 0, 0, 0, 0, (f + n) / (n - f), -1, 0, 0, 2 * f * n / (n - f), 0]; };
    const mm = (a, b) => { const o = new Float32Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) o[j * 4 + i] = a[i] * b[j * 4] + a[4 + i] * b[j * 4 + 1] + a[8 + i] * b[j * 4 + 2] + a[12 + i] * b[j * 4 + 3]; return o; };
    const blick = (e, z) => { const f = nor(sub(z, e)), r = nor(cross(f, [0, 0, 1])), u = cross(r, f); return { m: [r[0], u[0], -f[0], 0, r[1], u[1], -f[1], 0, r[2], u[2], -f[2], 0, -dot(r, e), -dot(u, e), dot(f, e), 1], r, u, f }; };
    const BM = new Float32Array(43 * 12), UM = new Float32Array(61 * 4), lang = (u, O, V, I) => len(sub(V, O)) + len(sub(I, V)); const MI = a => mulS(a.reduce(add), 1 / a.length); modell.U.forEach((u, i) => { u.o = MI(u.O); u.i = MI(u.I); });
    const setze = u => { U = u; if (!Gz.has(u)) Gz.set(u, u.geraete.map(g => { const k = koerper(); g.bau(k, GERAET); return Object.assign({}, g, { v: vao(k.V, k.F, [3, 3, 4]) }); })); G = Gz.get(u); modell.U.forEach((m, i) => UM[i * 4 + 2] = U.haupt.includes(m.g) ? 1 : U.hilfe.includes(m.g) ? .42 : 0); modell.U.forEach((m, i) => UM[i * 4 + 3] = U.einseitig ? 2 : 0); };
    const strecke = S => modell.U.forEach((u, i) => { for (let m = 0; m < 2; m++) { let k = 1; if (u.via) { const s = p => m ? [-p[0], p[1], p[2]] : p, r = b => S.B[m ? modell.re(b) : b]; k = lang(u, u.o, u.via, u.i) / lang(u, auf(r(u.b0), s(u.o)), auf(r(u.vb), s(u.via)), auf(r(u.b1), s(u.i))); } UM[i * 4 + m] = k; } });
    const weich = (a, b, r) => { gl.useProgram(pB.p); gl.bindVertexArray(leer); gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); [[a, b, [r / a.n, 0]], [b, a, [0, r / a.n]]].forEach(([q, z, d]) => { gl.bindFramebuffer(gl.FRAMEBUFFER, z.f); gl.bindTexture(gl.TEXTURE_2D, q.t); gl.uniform2f(pB.u.uR, ...d); gl.drawArrays(gl.TRIANGLES, 0, 3); }); };
    let letzte = null; if (U) setze(U);
    function zeichne(v, cam, spann) {
      const P = U.pose(v), S = skelett(modell.J, P), w = cv.width, h = cv.height; S.B.forEach((b, i) => { for (let r = 0; r < 3; r++) BM.set([b.R[r * 3], b.R[r * 3 + 1], b.R[r * 3 + 2], b.t[r]], i * 12 + r * 4); }); strecke(S);
      const az = cam.az * Math.PI / 180, el = cam.el * Math.PI / 180, zi = cam.ziel, e = add(zi, [Math.sin(az) * Math.cos(el) * cam.d, -Math.cos(az) * Math.cos(el) * cam.d, Math.sin(el) * cam.d]), B = blick(e, zi), VP = mm(persp((cam.fov || 24) * Math.PI / 180, w / h, 300, 12000), B.m), L = nor(add(add(mulS(B.r, -.45), mulS(B.f, -.55)), [0, 0, .85])), L2 = nor(add(mulS(B.r, .9), [0, 0, .15]));
      const F = U.boden, OB = new Float32Array([1 / F[2], 0, 0, 0, 0, 1 / F[3], 0, 0, 0, 0, -1 / 1500, 0, -F[0] / F[2], -F[1] / F[3], 0, 1]);
      G.forEach(g => { const o = g.ort ? g.ort(P, S.punkte) : null; g.t = o ? o.t || o : [0, 0, 0]; g.m = o && o.R || ID; });
      const lage = (p, g) => { gl.uniform3fv(p.u.uT, g.t); gl.uniformMatrix3fv(p.u.uM, true, g.m); };
      const licht = p => { gl.uniform3fv(p.u.uE, e); gl.uniform3fv(p.u.uL, L); if (p.u.uL2) gl.uniform3fv(p.u.uL2, L2); };
      const alle = (pm, ph, pg, VP) => { gl.useProgram(pg.p); gl.uniformMatrix4fv(pg.u.uP, false, VP); if (pg.u.uE) licht(pg); G.forEach(g => { lage(pg, g); mal(g.v); }); gl.useProgram(pm.p); gl.uniformMatrix4fv(pm.u.uP, false, VP); gl.uniform4fv(pm.u.uB, BM); gl.uniform4fv(pm.u.uU, UM); gl.uniform1f(pm.u.uSpann, spann); if (pm.u.uE) { licht(pm); gl.uniform1f(pm.u.uNurGlut, 0); } mal(M); };
      gl.disable(gl.CULL_FACE); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.disable(gl.BLEND);
      // Schatten von oben
      gl.bindFramebuffer(gl.FRAMEBUFFER, s1.f); gl.viewport(0, 0, 256, 256); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.disable(gl.DEPTH_TEST); alle(sM, sH, sG, OB); gl.useProgram(sH.p); gl.uniformMatrix4fv(sH.u.uP, false, OB); gl.uniform4fv(sH.u.uB, BM); gl.uniform1f(sH.u.uDick, 0); mal(H); weich(s1, s2, 2.2); weich(s1, s2, 1.2);
      // Glühen der arbeitenden Muskeln
      gl.bindFramebuffer(gl.FRAMEBUFFER, g1.f); gl.clearColor(0, 0, 0, 0); gl.enable(gl.DEPTH_TEST); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); gl.useProgram(pM.p); gl.uniformMatrix4fv(pM.u.uP, false, VP); gl.uniform4fv(pM.u.uB, BM); gl.uniform4fv(pM.u.uU, UM); gl.uniform1f(pM.u.uSpann, spann); gl.uniform1f(pM.u.uNurGlut, 1); licht(pM); mal(M); gl.useProgram(pX.p); gl.uniformMatrix4fv(pX.u.uP, false, VP); G.forEach(g => { lage(pX, g); mal(g.v); }); weich(g1, g2, 1.4); weich(g1, g2, 2.6);
      // Bild
      gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.useProgram(pF.p); gl.bindVertexArray(leer); gl.uniformMatrix4fv(pF.u.uP, false, VP); gl.uniform4f(pF.u.uF, ...F); gl.uniform3f(pF.u.uFarbe, .135, .15, .185); gl.uniform1f(pF.u.uZug, U.geraete.length || P.boden == null ? 0 : P.boden * 6); gl.bindTexture(gl.TEXTURE_2D, s1.t); gl.depthMask(false); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); gl.depthMask(true); gl.disable(gl.BLEND);
      alle(pM, pH, pG, VP);
      gl.useProgram(pK.p); gl.uniformMatrix4fv(pK.u.uP, false, VP); gl.uniform4fv(pK.u.uB, BM); gl.uniform1f(pK.u.uDick, -15); gl.uniform4fv(pK.u.uU, UM); gl.uniform1f(pK.u.uSpann, spann); licht(pK); mal(H);
      // Haut: erst Tiefe, dann nur die vorderste Schicht durchscheinend
      gl.useProgram(sH.p); gl.uniformMatrix4fv(sH.u.uP, false, VP); gl.uniform4fv(sH.u.uB, BM); gl.uniform1f(sH.u.uDick, 1.5); gl.colorMask(false, false, false, false); mal(H); gl.colorMask(true, true, true, true); gl.depthFunc(gl.LEQUAL); gl.enable(gl.BLEND); gl.useProgram(pH.p); gl.uniformMatrix4fv(pH.u.uP, false, VP); gl.uniform4fv(pH.u.uB, BM); gl.uniform1f(pH.u.uDick, 1.5); licht(pH); mal(H); gl.depthFunc(gl.LESS);
      gl.disable(gl.DEPTH_TEST); gl.blendFunc(gl.ONE, gl.ONE); gl.useProgram(pA.p); gl.bindVertexArray(leer); gl.bindTexture(gl.TEXTURE_2D, g1.t); gl.uniform1f(pA.u.uS, .55); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.disable(gl.BLEND); gl.enable(gl.DEPTH_TEST);
      letzte = { VP, S, P, e }; return letzte;
    }
    const projekt = p => { const m = letzte.VP, x = m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12], y = m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13], w = m[3] * p[0] + m[7] * p[1] + m[11] * p[2] + m[15]; return [(x / w + 1) / 2, (1 - y / w) / 2]; };
    return { setze, zeichne, projekt, punkt: (b, p) => auf(letzte.S.B[b], p), stand: () => letzte };
  }
  // Kamera: Blickrichtung nach Hauptmuskel, Abstand so, dass Person und Geräte immer im Bild bleiben
  const HINTEN = { lats: -140, midback: -140, traps: -145, rdelt: -140, lowback: -128, glutes: -122, hams: -122, triceps: -118, calves: -135 };
  function kamera(U) {
    const e = U.kam || {}, J = Drei._J, az = e.az != null ? e.az : HINTEN[U.haupt[0]] || -34, el = e.el != null ? e.el : 20, pts = []; let fest = [];
    const ks = U.geraete.map(g => { const k = koerper(); g.bau(k, GERAET); return k; });
    (U.kreis ? [0, .25, .5, .75] : [0, .5, 1]).forEach(v => { const P = U.pose(v), S = skelett(J, P); [4, 15, 26, 31, 32, 37, 38, 9, 20, 13, 24].forEach(() => 0); const p = S.punkte; ['handL', 'handR', 'fussL', 'fussR', 'ballenL', 'ballenR', 'ellbogenL', 'ellbogenR', 'knieL', 'knieR', 'becken', 'brust', 'schulterL', 'schulterR'].forEach(q => pts.push(p[q])); pts.push(auf(S.B[4], [0, -60, 1650]), auf(S.B[4], [0, 20, 1560]), auf(S.B[4], [0, -150, 1500]));
      U.geraete.forEach((g, i) => { const o = g.ort ? g.ort(P, p) : null, t = o ? o.t || o : [0, 0, 0], R = o && o.R || ID, V = ks[i].V, z = o ? pts : fest, quer = o && o.R === undefined; if (!o && v) return; for (let j = 0; j < V.length; j += 10 * (o ? 5 : 11)) z.push(add(rv(R, [V[j] * (quer ? .86 : 1), V[j + 1], V[j + 2]]), t)); }); });
    const lo = [0, 1, 2].map(i => Math.min(...pts.map(p => p[i]))), hi = [0, 1, 2].map(i => Math.max(...pts.map(p => p[i]))), c = mix3(lo, hi, .5); c[2] = Math.min(c[2], (hi[2] - 10) / 2 + 10); fest = fest.map(p => add(c, mulS(sub(p, c), e.ganz ? 1 : .84)));
    const t = Math.tan(12 * Math.PI / 180) * .92; let d = 0; const w = el * Math.PI / 180;
    for (let a = az - 38; a <= az + 38; a += 19) { const q = a * Math.PI / 180, r = [Math.cos(q), Math.sin(q), 0], b = [Math.sin(q) * Math.cos(w), -Math.cos(q) * Math.cos(w), Math.sin(w)], u = cross(b, r); pts.concat(fest).forEach(p => { const x = sub(p, c); d = Math.max(d, Math.max(Math.abs(dot(x, r)), Math.abs(dot(x, u)) / 1.0) / t + dot(x, b)); }); }
    const bo = pts.concat(fest.length ? [] : []), bx = (lo[0] + hi[0]) / 2, by = (lo[1] + hi[1]) / 2, rr_ = Math.max(1100, .62 * Math.hypot(hi[0] - lo[0], hi[1] - lo[1]) + 520);
    return { az, el, d, ziel: c, boden: [bx, by, rr_, rr_] };
  }
  return { kamera, _sk: skelett, _k: koerper, add, sub, mulS, rv, rr, tr, rot, um, auf, len, dot, cross, orth, basis, lade, betrachter, GERAET, mix, mix3, glatt, clamp, ID, nor };
})();
if (typeof module !== 'undefined') module.exports = Drei;
