// ── Episode 10 · "What Happened to Bethlehem Steel? It's Still Holding Up America" — the name in the beam ──────────────
// Series look kept (dark warm ground, Plex, Source Serif italic quotes, red only for dates and numbers, 47 px captions, mono tags).
// This episode's motion graphics: a basement I-beam searched by a flashlight until BETHLEHEM shows in raised letters; every chapter
// opens with the word BETHLEHEM stamped in steel onto a place the steel went, its year beside it and an inset map line from
// Bethlehem to that place; a U.S. map of where the steel went; the riveted girder that becomes one rolled beam; 1,121 ships;
// Martin Tower's extra corners; jobs drawn as steel beams; the pension gap; the tower coming down; ten towns; three stamped years.

// captions carry an id so the overlap check sees them
function subs(t) { const s = FILM.subs.find(q => t >= q.t0 && t < q.t1); if (!s) return;
  x.save(); x.shadowColor = 'rgba(0,0,0,1)'; x.shadowBlur = 14; txt(s.text, W / 2, 1022, { s: 47, w: 500, al: 'center' }); txt(s.text, W / 2, 1022, { s: 47, w: 500, al: 'center', id: 'sub' }); x.restore(); }

// ── steel lettering: raised, rolled letters ──
const STEELC = {};
function steelWord(str, X, Y, fs, o = {}) {   // a word in raised rolled steel, centred on X, baseline Y
  const key = str + fs + (o.warm || 0); let c = STEELC[key];
  if (!c) {
    const f = `700 ${fs}px Sans`, ls = fs * .06; x.save(); x.font = f; x.letterSpacing = ls + 'px'; const w = x.measureText(str).width; x.restore();
    c = mk(Math.ceil(w + fs), Math.ceil(fs * 1.6)); const g = c.getContext('2d'), bx = fs / 2, by = fs * 1.15;
    g.font = f; g.letterSpacing = ls + 'px'; g.textBaseline = 'alphabetic';
    g.fillStyle = 'rgba(0,0,0,.85)'; g.filter = `blur(${fs * .04}px)`; g.fillText(str, bx + fs * .03, by + fs * .05); g.filter = 'none';
    g.fillStyle = '#17130f'; g.fillText(str, bx + fs * .018, by + fs * .022);
    g.fillStyle = '#e9e4da'; g.globalAlpha = .7; g.fillText(str, bx - fs * .01, by - fs * .012); g.globalAlpha = 1;
    const gr = g.createLinearGradient(0, by - fs * .75, 0, by + fs * .05);
    const st = o.warm ? ['#9a8c7c', '#d9cfc0', '#7d7064', '#b3a693'] : ['#7f8286', '#cfd2d4', '#5f6266', '#a3a6aa'];
    gr.addColorStop(0, st[0]); gr.addColorStop(.38, st[1]); gr.addColorStop(.62, st[2]); gr.addColorStop(1, st[3]); g.fillStyle = gr; g.fillText(str, bx, by);
    g.globalCompositeOperation = 'source-atop'; g.globalAlpha = .28; g.drawImage(SPECK, 0, 0, c.width, c.height); g.globalAlpha = .12; g.fillStyle = '#6b3d22'; g.fillRect(0, 0, c.width, c.height);
    c._w = w; c._bx = bx; c._by = by; STEELC[key] = c;
  }
  x.save(); x.globalAlpha *= o.a ?? 1; x.translate(X, Y); x.scale(o.sc || 1, o.sc || 1); x.drawImage(c, -c._w / 2 - c._bx, -c._by); x.restore();
  if (REC && (o.a ?? 1) > .5 && (o.sc || 1) < 1.05) REC.push({ id: o.id || 'sw', text: str, x0: X - c._w / 2, y0: Y - fs * .75, x1: X + c._w / 2, y1: Y + fs * .05 });
  return c._w;
}
function dustPuff(X, Y, w, l, seed = 3) {   // grit thrown out sideways when the stamp lands (l = seconds since landing)
  if (l < 0 || l > 1.2) return; const R = rnd(seed); x.save();
  for (let i = 0; i < 70; i++) { const side = R() < .5 ? -1 : 1, sx = X + (R() - .5) * w, vx = side * (60 + R() * 260), vy = -(20 + R() * 120), px = sx + vx * l, py = Y + vy * l + 160 * l * l;
    x.globalAlpha = (1 - l / 1.2) * .55; x.fillStyle = R() < .5 ? '#cbbfa8' : '#8a7d6a'; x.beginPath(); x.arc(px, py, 1 + R() * 2.5, 0, 7); x.fill(); }
  x.restore();
}

// ── the map: contiguous U.S. as a schematic outline ──
const US = [[-124.7, 48.4], [-122.8, 49], [-95.2, 49], [-94.8, 49.4], [-89.6, 48], [-88.4, 48.3], [-84.9, 46.5], [-83.6, 46.1], [-82.5, 45.3], [-82.1, 43], [-83.1, 42], [-82.7, 41.7],
  [-79, 42.8], [-79.2, 43.4], [-76.8, 43.6], [-75, 44.8], [-71.5, 45], [-70, 46.7], [-69.2, 47.4], [-67.8, 47.1], [-67, 44.8], [-70.2, 43.7], [-70.6, 42.6], [-70, 41.8], [-71.4, 41.4],
  [-73.9, 40.6], [-74.3, 39.4], [-74.9, 38.9], [-75.1, 38.3], [-75.9, 37.2], [-76.3, 36.9], [-75.5, 35.3], [-76.5, 34.7], [-77.9, 33.9], [-79.2, 33.2], [-80.9, 32], [-81.4, 30.4], [-80.6, 28.4],
  [-80, 26.7], [-80.4, 25.2], [-81.1, 25.1], [-81.8, 26.2], [-82.7, 27.9], [-82.8, 29.1], [-84.3, 30], [-85.4, 29.7], [-86.5, 30.4], [-88.1, 30.4], [-89.6, 30.2], [-89.6, 29.3], [-90.9, 29.1],
  [-92.3, 29.6], [-93.8, 29.7], [-94.8, 29.3], [-96.9, 28], [-97.4, 27], [-97.2, 25.9], [-99.1, 26.4], [-99.5, 27.5], [-100.5, 28.7], [-101.4, 29.77], [-102.4, 29.76], [-103.1, 28.97],
  [-104.4, 29.55], [-104.9, 30.6], [-106.2, 31.45], [-106.53, 31.78], [-108.21, 31.78], [-108.21, 31.33], [-111.07, 31.33], [-114.72, 32.72], [-117.1, 32.53], [-117.3, 33.2], [-118.4, 33.8],
  [-119.6, 34.4], [-120.6, 34.6], [-121.9, 36.6], [-122.5, 37.7], [-123, 38.3], [-123.8, 39.8], [-124.3, 40.4], [-124.2, 42], [-124.5, 43], [-124, 46.2], [-124.7, 48.4]];
const LAKES = [[[-92.1, 46.7], [-89.6, 48], [-84.9, 46.5], [-84.6, 45.8], [-87.6, 46.4], [-90.4, 46.6]], [[-87.9, 45.9], [-87.8, 42.5], [-87.5, 41.6], [-86.4, 42.2], [-85.6, 45.2], [-84.8, 45.8]],
  [[-84.6, 45.8], [-83.4, 45.2], [-82.5, 43.1], [-82.1, 43.6], [-81.6, 45.3], [-83.6, 46.1]], [[-83.4, 41.7], [-79, 42.8], [-78.9, 42.9], [-81.5, 41.7]], [[-79.8, 43.3], [-76.2, 43.6], [-76.4, 44.1], [-79.2, 43.5]]];
const PL = { beth: [-75.37, 40.62, 'BETHLEHEM'], chicago: [-87.63, 41.88, 'CHICAGO'], nyc: [-73.99, 40.75, 'NEW YORK'], sf: [-122.48, 37.82, 'SAN FRANCISCO'],
  baltimore: [-76.61, 39.29, 'BALTIMORE'], burns: [-87.13, 41.63, 'BURNS HARBOR'], kannapolis: [-80.62, 35.49, 'KANNAPOLIS'], newton: [-93.05, 41.7, 'NEWTON'],
  flint: [-83.69, 43.01, 'FLINT'], sears: [-87.7, 41.86, 'CHICAGO'], rochester: [-77.61, 43.16, 'ROCHESTER'], youngstown: [-80.65, 41.1, 'YOUNGSTOWN'],
  kenosha: [-87.82, 42.58, 'KENOSHA'], bloomington: [-86.53, 39.17, 'BLOOMINGTON'], springfield: [-93.29, 37.21, 'SPRINGFIELD'], schenectady: [-73.94, 42.81, 'SCHENECTADY'] };
function proj(v) {   // view {lon0, lon1, lat0, lat1, X, Y, w, h} → lon/lat to px (equirectangular, cos 38°), fitted and centred in the box
  const k = Math.min(v.w / ((v.lon1 - v.lon0) * .788), v.h / (v.lat1 - v.lat0)), ox = v.X + (v.w - (v.lon1 - v.lon0) * .788 * k) / 2, oy = v.Y + (v.h - (v.lat1 - v.lat0) * k) / 2;
  return (lon, lat) => [ox + (lon - v.lon0) * .788 * k, oy + (v.lat1 - lat) * k];
}
const VUS = { lon0: -125, lon1: -66.5, lat0: 24.5, lat1: 49.5, X: 110, Y: 120, w: 1700, h: 800 };
function usShape(P, o = {}) {
  x.save(); x.beginPath(); US.forEach((p, i) => { const [a, b] = P(p[0], p[1]); i ? x.lineTo(a, b) : x.moveTo(a, b); }); x.closePath();
  x.fillStyle = o.fill || '#241d16'; x.globalAlpha = o.a ?? 1; x.fill(); x.strokeStyle = o.stroke || '#6a5b48'; x.lineWidth = o.lw || 2; x.stroke();
  x.restore();
}
function dot(X, Y, k, col = C.red, r = 8, l = 1) { if (k <= 0) return; x.save(); x.globalAlpha *= k; x.fillStyle = col; x.beginPath(); x.arc(X, Y, r, 0, 7); x.fill();
  if (l < 1) { x.strokeStyle = col; x.lineWidth = 2; x.globalAlpha *= 1 - l; x.beginPath(); x.arc(X, Y, r + 24 * eo(l), 0, 7); x.stroke(); } x.restore(); }
function steelRoute(A, B, k, o = {}) {   // the steel travelling: a warm line with a glowing ingot at its head
  if (k <= 0) return; const Q = arcPath(A, B, o.bend ?? -.18); x.save(); x.strokeStyle = o.c || '#E5512F'; x.lineWidth = o.lw || 4; x.lineCap = 'round'; x.beginPath();
  for (let u = 0; u <= k + 1e-6; u += .02) { const [a, b] = Q(Math.min(u, k)); u ? x.lineTo(a, b) : x.moveTo(a, b); } x.stroke(); x.restore();
  if (k < 1) { const [a, b] = Q(k); x.save(); const g = x.createRadialGradient(a, b, 0, a, b, 22); g.addColorStop(0, 'rgba(255,214,150,.95)'); g.addColorStop(1, 'rgba(255,140,60,0)'); x.fillStyle = g; x.fillRect(a - 22, b - 22, 44, 44); x.restore(); }
}
function sMapUS(t, s) {   // the U.S.: Bethlehem, then the steel's routes to its places, labelled with years
  const l = t - s.t0, v = Object.assign({}, VUS, s.view || {}), P = proj(v);
  usShape(P, { a: seg(l, 0, .5) });
  if (s.dim) shade(0, 0, W, H, .0);
  const [bx, by] = P(PL.beth[0], PL.beth[1]);
  (s.routes || []).forEach((r, i) => { const a0 = AT(s, r.at ?? (.8 + i * .5)) - s.t0, k = eio(seg(l, a0, a0 + (r.dur || 1.4))), p = PL[r.to] || r.to, [px, py] = P(p[0], p[1]);
    steelRoute([bx, by], [px, py], k, { bend: r.bend ?? -.18 });
    if (k >= 1) { dot(px, py, 1, C.red, 9, seg(l, a0 + (r.dur || 1.4), a0 + (r.dur || 1.4) + .8));
      const lb = seg(l, a0 + (r.dur || 1.4), a0 + (r.dur || 1.4) + .4), lx = px + (r.lx ?? 20), ly = py + (r.ly ?? -14), al = r.al || 'left';
      (r.labels || [r.label]).forEach((tx, j) => { const kk = seg(l, a0 + (r.dur || 1.4) + j * (r.step ?? .5), a0 + (r.dur || 1.4) + j * (r.step ?? .5) + .4);
        txt(tx, lx, ly + j * 40, { s: 28, f: 'Mono', w: 600, ls: 1, c: C.cream, al, a: kk * lb, sh: 'rgba(0,0,0,.95)', id: 'rl' + i + '_' + j }); });
      (r.pics || []).forEach((pc, j) => { const k0 = a0 + (r.dur || 1.4) + j * (r.step ?? .5), kk = seg(l, k0, k0 + .5); if (kk <= 0 || !IM[pc.img]) return;
        const sc = lerp(.85, 1, eo(kk)), cxp = pc.x + pc.w / 2, cyp = pc.y + pc.h / 2; x.save(); x.globalAlpha = kk; x.translate(cxp, cyp); x.scale(sc, sc); x.rotate((j % 2 ? 1.5 : -1.5) * Math.PI / 180);
        x.shadowColor = 'rgba(0,0,0,.75)'; x.shadowBlur = 24; x.fillStyle = '#efe6d2'; x.fillRect(-pc.w / 2 - 8, -pc.h / 2 - 8, pc.w + 16, pc.h + 16); x.shadowBlur = 0;
        cover(IM[pc.img], -pc.w / 2, -pc.h / 2, pc.w, pc.h, { grade: 'm', still: 1 }); x.restore();
        if (REC && kk > .5) REC.push({ id: 'pic' + i + '_' + j, text: pc.img, x0: pc.x - 8, y0: pc.y - 8, x1: pc.x + pc.w + 8, y1: pc.y + pc.h + 8 }); });
      if (r.year) txt(String(r.year), lx, ly - 36, { s: 30, f: 'Mono', w: 600, c: C.red, al, a: lb, sh: 'rgba(0,0,0,.95)', id: 'ry' + i }); } });
  dot(bx, by, seg(l, .3, .6), '#F1E7D3', 10, seg(l, .3, 1.2));
  txt('BETHLEHEM', bx + (s.bl?.[0] ?? 18), by + (s.bl?.[1] ?? 40), { s: 26, f: 'Mono', w: 600, ls: 3, c: C.cream, al: s.bal || 'left', a: seg(l, .4, .9), sh: 'rgba(0,0,0,.95)', id: 'mbeth' });
  if (s.title) txt(s.title, 110, 90, { s: 24, f: 'Mono', w: 600, ls: 4, c: C.dim, a: seg(l, .2, .8), id: 'mtitle' });
  srcTag(s.tag, 110, 1040 - (s.subs === false ? 0 : 0), 0); items(t, s, s.items);
}

// ── the chapter card: BETHLEHEM stamped in steel onto the place, the year beside it, and the route on an inset map ──
function insetMap(X, Y, w, h, to, k) {
  const v = { lon0: -125, lon1: -66.5, lat0: 24.5, lat1: 49.5, X, Y, w, h }, P = proj(v);
  x.save(); x.globalAlpha = k; shade(X - 14, Y - 14, w + 28, h + 28, .72); usShape(P, { lw: 1.2, fill: '#2c241c' });
  const [bx, by] = P(PL.beth[0], PL.beth[1]), p = PL[to], [px, py] = P(p[0], p[1]);
  if (to !== 'beth') steelRoute([bx, by], [px, py], 1, { lw: 2.5, bend: -.25 });
  dot(bx, by, 1, '#F1E7D3', 4); if (to !== 'beth') dot(px, py, 1, C.red, 5); x.restore();
}
function sStampCard(t, s) {
  const l = t - s.t0, land = .55, kL = seg(l, land - .16, land), after = l - land;
  const sh = after > 0 && after < .35 ? (1 - after / .35) * 7 : 0, jx = sh * Math.sin(l * 90), jy = sh * Math.cos(l * 77);
  x.save(); x.translate(jx, jy);
  if (s.img) cover(IM[s.img], -10, -10, W + 20, H + 20, { z: lerp(1.04, 1.12, LK(t, s)), fx: s.fx, fy: s.fy, grade: s.grade });
  x.restore();
  shade(0, 0, W, H, s.dim ?? .5); const gb = x.createLinearGradient(0, 300, 0, 820); gb.addColorStop(0, 'rgba(21,17,13,0)'); gb.addColorStop(.5, 'rgba(21,17,13,.55)'); gb.addColorStop(1, 'rgba(21,17,13,0)'); x.fillStyle = gb; x.fillRect(0, 300, W, 520);
  if (s.place) txt(s.place.toUpperCase(), 960, 330, { s: 34, f: 'Mono', w: 600, ls: 8, c: C.cream, al: 'center', a: seg(l, .1, .5), sh: 'rgba(0,0,0,.95)', id: 'cplace' });
  if (s.word !== false && kL > 0) steelWord(s.word || 'BETHLEHEM', 960, 560, 190, { sc: lerp(1.45, 1, eo(kL)), a: clamp(kL * 2), id: 'cword' });
  dustPuff(960, 560, 1000, after, s.seed || 3);
  if (s.year) { const ky = seg(l, land + .35, land + .5); if (ky > 0) stamp(String(s.year), 960, 700, t, s.t0 + land + .35, { s: 84, rot: -3, seed: s.year % 7, id: 'cyear' }); }
  if (s.title) txt(s.title, 960, 820, { s: 40, w: 500, al: 'center', a: seg(l, 1.1, 1.6), sh: 'rgba(0,0,0,.9)', id: 'ctitle' });
  if (s.to) insetMap(1560, 860, 300, 150, s.to, seg(l, 1.0, 1.5));
  srcTag(s.tag, 60, 1040, seg(l, 1.2, 1.8) * .85, 'tg');
}

// ── cold open: the basement beam and a flashlight ──
function beamGeo() { return { y0: 330, y1: 560, fl: 46 }; }   // the beam's bottom flange face fills a band across the frame
function sBeam(t, s) {
  const l = t - s.t0, g = beamGeo(), z = lerp(s.z?.[0] ?? 1, s.z?.[1] ?? 1, eio(LK(t, s)));
  x.save(); x.translate(W / 2, H / 2); x.scale(z, z); x.translate(-W / 2 - (s.pan ? lerp(s.pan[0], s.pan[1], eio(LK(t, s))) : 0), -H / 2);
  // ceiling: dark boards and joists
  x.fillStyle = '#0d0a08'; x.fillRect(-400, -200, W + 800, H + 400);
  for (let i = -6; i < 30; i++) { const xx = i * 110; x.fillStyle = i % 2 ? '#15100c' : '#120e0a'; x.fillRect(xx, -200, 106, 520); x.fillRect(xx + 30, 600, 106, 700); }
  // the I-beam (seen from below and the side): web face + bottom flange edge
  const top = g.y0, bot = g.y1; x.fillStyle = '#1f1d1b'; x.fillRect(-400, top, W + 800, bot - top);
  x.fillStyle = '#2a2724'; x.fillRect(-400, bot - g.fl, W + 800, g.fl); x.fillStyle = '#34302c'; x.fillRect(-400, top, W + 800, g.fl * .6);
  // rivet-like bumps and paint drips
  const R = rnd(5); for (let i = 0; i < 40; i++) { x.fillStyle = 'rgba(70,62,54,.6)'; x.beginPath(); x.arc(-300 + R() * 2500, top + 70 + R() * 120, 2 + R() * 3, 0, 7); x.fill(); }
  // the raised letters, rolled into the web
  const word = 'BETHLEHEM', LX = s.wordX ?? 960, LY = (top + bot) / 2 + 40;
  x.save(); x.font = '700 120px Sans'; x.letterSpacing = '14px'; x.textAlign = 'center';
  x.fillStyle = 'rgba(0,0,0,.35)'; x.fillText(word, LX + 3, LY + 4); x.fillStyle = '#232120'; x.fillText(word, LX, LY); x.restore();
  // bulb, wire and coats (dim shapes)
  x.strokeStyle = '#2a2420'; x.lineWidth = 3; hair(380, bot, 380, bot + 130, '#2a2420', 3); x.fillStyle = '#3a3128'; x.beginPath(); x.arc(380, bot + 150, 22, 0, 7); x.fill();
  for (let i = 0; i < 3; i++) { x.fillStyle = ['#1d1712', '#211913', '#19140f'][i]; x.beginPath(); x.moveTo(1500 + i * 70, bot); x.lineTo(1470 + i * 70, bot + 260); x.lineTo(1560 + i * 70, bot + 270); x.closePath(); x.fill(); }
  // flashlight spot: centre moves along the beam; light reveals the raised letters (lit top edges)
  const swk = eio(seg(l, s.sweepAt?.[0] ?? .3, s.sweepAt?.[1] ?? s.sweepEnd ?? (s.t1 - s.t0))), sp = s.sweep ? lerp(s.sweep[0], s.sweep[1], swk) : (s.spot ?? -1);
  if (sp > -1) {
    const cx = sp, cy = LY - 40, r = Array.isArray(s.r) ? lerp(s.r[0], s.r[1], swk) : (s.r || 330);
    x.save(); x.globalCompositeOperation = 'lighter'; const gl = x.createRadialGradient(cx, cy, 10, cx, cy, r);
    gl.addColorStop(0, 'rgba(255,236,200,.55)'); gl.addColorStop(.5, 'rgba(255,220,170,.22)'); gl.addColorStop(1, 'rgba(255,220,170,0)'); x.fillStyle = gl; x.fillRect(cx - r, cy - r, r * 2, r * 2); x.restore();
    x.save(); x.beginPath(); x.arc(cx, cy, r * .85, 0, 7); x.clip(); x.font = '700 120px Sans'; x.letterSpacing = '14px'; x.textAlign = 'center';
    x.fillStyle = 'rgba(255,240,215,.55)'; x.fillText(word, LX - 2, LY - 3); x.fillStyle = '#5c5650'; x.fillText(word, LX, LY);
    x.globalCompositeOperation = 'source-atop'; const g2 = x.createRadialGradient(cx, cy, 10, cx, cy, r * .85); g2.addColorStop(0, 'rgba(255,238,210,.5)'); g2.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g2; x.fillRect(cx - r, cy - r, 2 * r, 2 * r); x.restore();
    // dust motes in the light
    const D = rnd(9); x.save(); for (let i = 0; i < 60; i++) { const a = D() * 7, rr_ = D() * r * .8, px = cx + Math.cos(a) * rr_ + Math.sin(t * .7 + i) * 12, py = cy + Math.sin(a) * rr_ - ((t * 14 + i * 9) % 60);
      x.globalAlpha = .35 * (1 - rr_ / r); x.fillStyle = '#fff3dc'; x.beginPath(); x.arc(px, py, 1.2, 0, 7); x.fill(); } x.restore();
  }
  x.restore();
  // vignette
  const v = x.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1100); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.75)'); x.fillStyle = v; x.fillRect(0, 0, W, H);
  if (REC && sp > -1 && Math.abs(sp - LX) < 200 && z < 1.3) REC.push({ id: 'beamword', text: word, x0: LX - 420, y0: LY - 90, x1: LX + 420, y1: LY });
  srcTag(s.tag, 60, 60, seg(l, .8, 1.4) * .7); items(t, s, s.items);
}

// ── the beam that changed skylines: a riveted built-up girder → one rolled wide-flange beam ──
function sGrey(t, s) {
  const l = t - s.t0, k = eio(seg(l, AT(s, s.morph ?? 2.2) - s.t0, AT(s, s.morph ?? 2.2) - s.t0 + 1.6)), cx = 640, cy = 500, H2 = 300, FW = 300, tw = 22, tf = 30;
  nightSky('#14100d', '#1b1510');
  const steel = (X, Y, w, h, a = 1) => { x.save(); x.globalAlpha *= a; const g = x.createLinearGradient(X, Y, X + w, Y + h); g.addColorStop(0, '#9a9da1'); g.addColorStop(.5, '#cdd0d2'); g.addColorStop(1, '#6f7276'); x.fillStyle = g; x.fillRect(X, Y, w, h); x.strokeStyle = '#2b2622'; x.lineWidth = 2; x.strokeRect(X, Y, w, h); x.restore(); };
  // built-up: web plate, four angles, two cover plates, rivets (fade out as k → 1)
  const a = 1 - k;
  if (a > 0) {
    steel(cx - tw / 2, cy - H2, tw, 2 * H2, a);
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => { const ox = cx + sx * (tw / 2), oy = cy + sy * (H2 - tf);
      steel(sx < 0 ? ox - 110 : ox, sy < 0 ? oy - 18 : oy - 4, 110, 22, a); steel(sx < 0 ? ox - 22 : ox, sy < 0 ? oy - 4 : oy - 100, 22, 104, a); });
    steel(cx - FW / 2 - 40 * a, cy - H2 - tf * 1.2 - 30 * a, FW, 26, a); steel(cx - FW / 2 + 40 * a, cy + H2 + 4 + 30 * a, FW, 26, a);
    x.save(); x.globalAlpha = a; x.fillStyle = '#e5512f'; for (const sy of [-1, 1]) for (const sx of [-1, 1]) for (let i = 0; i < 2; i++) { x.beginPath(); x.arc(cx + sx * (60 + i * 40), cy + sy * (H2 - tf + (sy < 0 ? -8 : 8)), 6, 0, 7); x.fill(); } x.restore();
    txt('RIVETED BY HAND · PLATES AND ANGLES', cx, 920, { s: 28, f: 'Mono', w: 600, ls: 2, c: C.cream, al: 'center', a: a * seg(l, .3, .8), id: 'g1' });
  }
  if (k > 0) {   // the Grey beam: one rolled piece, wide flanges
    const fw = lerp(FW * .8, FW * 1.25, k);
    x.save(); x.globalAlpha = k; const g = x.createLinearGradient(cx - fw / 2, 0, cx + fw / 2, 0); g.addColorStop(0, '#7f8286'); g.addColorStop(.5, '#d2d5d7'); g.addColorStop(1, '#666a6e'); x.fillStyle = g;
    x.beginPath(); x.moveTo(cx - fw / 2, cy - H2); x.lineTo(cx + fw / 2, cy - H2); x.lineTo(cx + fw / 2, cy - H2 + tf); x.lineTo(cx + tw / 2 + 8, cy - H2 + tf + 10); x.lineTo(cx + tw / 2, cy - H2 + tf + 30);
    x.lineTo(cx + tw / 2, cy + H2 - tf - 30); x.lineTo(cx + tw / 2 + 8, cy + H2 - tf - 10); x.lineTo(cx + fw / 2, cy + H2 - tf); x.lineTo(cx + fw / 2, cy + H2); x.lineTo(cx - fw / 2, cy + H2); x.lineTo(cx - fw / 2, cy + H2 - tf);
    x.lineTo(cx - tw / 2 - 8, cy + H2 - tf - 10); x.lineTo(cx - tw / 2, cy + H2 - tf - 30); x.lineTo(cx - tw / 2, cy - H2 + tf + 30); x.lineTo(cx - tw / 2 - 8, cy - H2 + tf + 10); x.lineTo(cx - fw / 2, cy - H2 + tf); x.closePath();
    x.fill(); x.strokeStyle = '#2b2622'; x.lineWidth = 2; x.stroke(); x.restore();
    txt('ROLLED IN ONE PIECE · THE GREY MILL, 1908', cx, 920, { s: 28, f: 'Mono', w: 600, ls: 2, c: C.cream, al: 'center', a: seg(k, .6, 1), id: 'g2' });
  }
  // the beam's side: a long web with the mill's name rolled into it (appears at s.nameAt)
  const kn = seg(l, AT(s, s.nameAt ?? 99) - s.t0, AT(s, s.nameAt ?? 99) - s.t0 + 1.2);
  if (kn > 0) { x.save(); x.globalAlpha = kn; const X0 = 1080, w = 760, Y0 = 380, hh = 240; const g = x.createLinearGradient(0, Y0, 0, Y0 + hh); g.addColorStop(0, '#5d6064'); g.addColorStop(.5, '#8e9195'); g.addColorStop(1, '#4b4e52'); x.fillStyle = g; x.fillRect(X0, Y0, w * eo(kn), hh);
    x.fillStyle = '#a8abaf'; x.fillRect(X0, Y0 - 22, w * eo(kn), 22); x.fillRect(X0, Y0 + hh, w * eo(kn), 22); x.restore();
    if (kn > .6) steelWord('BETHLEHEM', X0 + w / 2, Y0 + hh / 2 + 34, 96, { a: seg(kn, .6, 1), id: 'gname' });
    txt('THE WEB, SEEN FROM THE SIDE', X0 + w / 2, Y0 + hh + 80, { s: 22, f: 'Mono', w: 600, ls: 3, c: C.dim, al: 'center', a: seg(kn, .7, 1), id: 'g3' }); }
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}

// ── 1,121 ships: small hulls filling a grid as the count runs ──
function hull(X, Y, sc, col) { x.save(); x.translate(X, Y); x.scale(sc, sc); x.fillStyle = col; x.beginPath(); x.moveTo(-14, 0); x.lineTo(14, 0); x.lineTo(10, 5); x.lineTo(-11, 5); x.closePath(); x.fill(); x.fillRect(-4, -5, 7, 5); x.fillRect(-1, -9, 2, 4); x.restore(); }
function sShips(t, s) {
  const l = t - s.t0, N = 1121, cols = 59, sp = 26, X0 = 960 - (cols - 1) * sp / 2, Y0 = 250, k = seg(l, .6, .6 + (s.fill ?? 4.5)), n = Math.floor(N * eio(k));
  if (s.img) { cover(IM[s.img], 0, 0, W, H, { z: lerp(1.04, 1.1, LK(t, s)), grade: 'b' }); shade(0, 0, W, H, .86); }
  for (let i = 0; i < N; i++) { const c = i % cols, r = Math.floor(i / cols); hull(X0 + c * sp, Y0 + r * 24, .72, i < n ? (s.mark && i >= N - 380 && l >= AT(s, s.mark) - s.t0 ? '#E5512F' : '#E9DFC6') : '#30281f'); }
  txt(num(n), 960, 820, { s: 110, f: 'Mono', w: 600, c: C.red, al: 'center', sh: 'rgba(0,0,0,.9)', id: 'shn' });
  txt('SHIPS BUILT BY BETHLEHEM\'S 15 YARDS IN THE WAR', 960, 870, { s: 26, f: 'Mono', w: 600, ls: 3, c: C.cream, al: 'center', a: seg(l, .4, .9), id: 'shl' });
  if (s.mark) txt('■ 380 OF THEM IN 1943', 960, 210, { s: 24, f: 'Mono', w: 600, ls: 2, c: C.red, al: 'center', a: seg(l, AT(s, s.mark) - s.t0, AT(s, s.mark) - s.t0 + .5), id: 'shm' });
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}

// ── Martin Tower's plan: a square has four corners; the cross has eight ──
function sCorners(t, s) {
  const l = t - s.t0; nightSky('#121010', '#1a1511');
  const draw = (cx, cy, pts, kk, label, n, id) => { if (kk <= 0) return; x.save(); x.globalAlpha = kk; x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(cx + p[0], cy + p[1]) : x.moveTo(cx + p[0], cy + p[1])); x.closePath();
    x.fillStyle = '#2a231c'; x.fill(); x.strokeStyle = C.cream; x.lineWidth = 3; x.stroke(); x.restore();
    const conv = pts.filter((p, i) => { const a = pts[(i + pts.length - 1) % pts.length], b = pts[(i + 1) % pts.length]; return ((p[0] - a[0]) * (b[1] - p[1]) - (p[1] - a[1]) * (b[0] - p[0])) > 0; });
    conv.forEach((p, i) => { const kc = seg(l, AT(s, s.lightAt ?? 1) - s.t0 + i * .18 + (id === 'cr' ? .8 : 0), AT(s, s.lightAt ?? 1) - s.t0 + i * .18 + .3 + (id === 'cr' ? .8 : 0));
      if (kc > 0) { x.save(); x.globalAlpha = kc; const g = x.createRadialGradient(cx + p[0] * .86, cy + p[1] * .86, 2, cx + p[0] * .86, cy + p[1] * .86, 36); g.addColorStop(0, 'rgba(255,214,150,.95)'); g.addColorStop(1, 'rgba(255,170,90,0)'); x.fillStyle = g; x.fillRect(cx + p[0] * .86 - 36, cy + p[1] * .86 - 36, 72, 72); x.restore(); } });
    txt(label, cx, cy + 300, { s: 30, f: 'Mono', w: 600, ls: 3, c: C.cream, al: 'center', a: kk, id: id + 'l' });
    txt(n, cx, cy + 360, { s: 50, f: 'Mono', w: 600, c: C.red, al: 'center', a: seg(l, AT(s, s.lightAt ?? 1) - s.t0 + (id === 'cr' ? 2.4 : 1), AT(s, s.lightAt ?? 1) - s.t0 + (id === 'cr' ? 2.9 : 1.5)), id: id + 'n' }); };
  const q = 190; draw(520, 430, [[-q, -q], [q, -q], [q, q], [-q, q]], seg(l, .2, .7), 'A SQUARE TOWER', '4 CORNERS', 'sq');
  const a = 80, b = 220; draw(1400, 430, [[-a, -b], [a, -b], [a, -a], [b, -a], [b, a], [a, a], [a, b], [-a, b], [-a, a], [-b, a], [-b, -a], [-a, -a]], seg(l, .5, 1.0), 'MARTIN TOWER, 1972', '8 CORNERS', 'cr');
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}

// ── jobs as steel beams ──
function sJobs(t, s) {
  const l = t - s.t0; nightSky('#121010', '#1a1511'); const D = s.data, vmax = s.vmax || 300000, X0 = 380, X1 = 1700, Y0 = 230, bh = 120, gap = 90;
  D.forEach((d, i) => { const a0 = AT(s, d.at ?? (.4 + i * .9)) - s.t0, k = eio(seg(l, a0, a0 + 1.2)), w = (X1 - X0) * d.v / vmax * k, y = Y0 + i * (bh + gap);
    txt(String(d.y), X0 - 40, y + bh / 2 + 20, { s: 56, f: 'Mono', w: 600, c: C.red, al: 'right', a: seg(l, a0, a0 + .3), id: 'jy' + i });
    if (w > 2) { const g = x.createLinearGradient(0, y, 0, y + bh); g.addColorStop(0, '#a3a6aa'); g.addColorStop(.18, '#5f6266'); g.addColorStop(.5, '#8a8d91'); g.addColorStop(.82, '#5f6266'); g.addColorStop(1, '#a3a6aa');
      x.fillStyle = g; x.fillRect(X0, y, w, bh); x.fillStyle = '#c8cbce'; x.fillRect(X0, y, w, 14); x.fillRect(X0, y + bh - 14, w, 14);
      if (w > 640) steelWord('BETHLEHEM', X0 + 330, y + bh / 2 + 22, 60, { a: seg(k, .7, 1), id: 'jb' + i }); }
    const lab = num(Math.round(d.v * k)); txt(lab, X0 + Math.max(w, 0) + 24, y + bh / 2 + 18, { s: 50, f: 'Mono', w: 600, c: C.cream, a: seg(l, a0, a0 + .3), id: 'jv' + i }); });
  txt(s.title || 'PEOPLE WORKING FOR BETHLEHEM STEEL', X0 - 200, 150, { s: 26, f: 'Mono', w: 600, ls: 4, c: C.dim, id: 'jt' });
  srcTag(s.tag, 60, 60, 0); items(t, s, s.items);
}

// ── the pension: promised vs. there ──
function sPension(t, s) {
  const l = t - s.t0; nightSky('#121010', '#1a1511'); const X = 300, w = 1320, Y = 300, h = 110, k1 = eio(seg(l, .4, 1.6)), k2 = eio(seg(l, AT(s, s.gapAt ?? 2.2) - s.t0, AT(s, s.gapAt ?? 2.2) - s.t0 + 1.2));
  txt('WHAT THE PLAN HAD PROMISED', X, Y - 24, { s: 24, f: 'Mono', w: 600, ls: 3, c: C.dim, a: seg(l, .3, .8), id: 'pp' });
  x.fillStyle = '#3a3129'; x.fillRect(X, Y, w * k1, h);
  const have = s.have ?? .45; x.fillStyle = '#d9cfbf'; x.fillRect(X, Y, w * have * k1, h);
  if (k2 > 0) { x.save(); x.strokeStyle = C.red; x.lineWidth = 4; x.setLineDash([12, 8]); x.strokeRect(X + w * have, Y - 8, w * (1 - have) * k2, h + 16); x.restore();
    txt('$3.9 BILLION SHORT', X + w * (have + (1 - have) / 2), Y + h + 70, { s: 54, f: 'Mono', w: 600, c: C.red, al: 'center', a: seg(k2, .6, 1), id: 'pg' }); }
  txt('THERE', X + 24, Y + h / 2 + 12, { s: 28, f: 'Mono', w: 600, ls: 3, c: C.ink, a: seg(l, 1.2, 1.6), id: 'pt' });
  // 95,000 people as dots (each dot = 250)
  const kd = seg(l, AT(s, s.peopleAt ?? 4) - s.t0, AT(s, s.peopleAt ?? 4) - s.t0 + 1.8), N = 380, cols = 76;
  for (let i = 0; i < N; i++) { if (i / N > kd) break; const c = i % cols, r = Math.floor(i / cols); x.fillStyle = '#E9DFC6'; x.beginPath(); x.arc(X + 8 + c * 17.4, 610 + r * 20, 5, 0, 7); x.fill(); }
  if (kd > 0) txt('95,000 PEOPLE IN THE PLAN · EACH DOT 250', X, 590, { s: 22, f: 'Mono', w: 600, ls: 2, c: C.cream, a: seg(kd, 0, .3), id: 'pd' });
  srcTag(s.tag, 60, 60, .8); items(t, s, s.items);
}

// ── Martin Tower comes down: the five frames of the photo sequence, one after another ──
function sImplode(t, s) {
  const l = t - s.t0, st = AT(s, s.start ?? .8) - s.t0, per = s.per ?? .55, i = clamp(Math.floor((l - st) / per), 0, 4);
  const im = IM[(s.frames || [])[i]], bw = 760, bh = 1140 * .82, X = (W - bw) / 2, Y = 70;
  x.save(); const sh = i >= 1 && i <= 3 ? 3 * Math.sin(l * 70) : 0; x.translate(sh, 0); cover(im, X, Y, bw, bh, { grade: 'm', still: 1 }); x.restore();
  x.strokeStyle = C.line; x.lineWidth = 1; x.strokeRect(X + .5, Y + .5, bw - 1, bh - 1);
  for (let j = 0; j < 5; j++) { x.fillStyle = j <= i && l >= st ? C.red : '#3a3129'; x.fillRect(X + bw + 40, Y + 40 + j * 40, 26, 26); }
  srcTag(s.tag, X, Y - 16, .85); items(t, s, s.items);
}

// ── ten towns: the roll call map ──
const VEAST = { lon0: -97.5, lon1: -70, lat0: 33.5, lat1: 46.5, X: 60, Y: 110, w: 1100, h: 820 };
const TOWNS = [ { id: 'kannapolis', line: 'r02', ep: 1, img: 'roll_kannapolis', name: 'KANNAPOLIS', lx: 18, ly: 8 }, { id: 'newton', line: 'r03', ep: 2, img: 'roll_newton', name: 'NEWTON', lx: 18, ly: 8 },
  { id: 'flint', line: 'r04', ep: 3, img: 'roll_flint', name: 'FLINT', lx: 18, ly: 8 }, { id: 'sears', line: 'r05', ep: 4, img: 'roll_sears', name: 'CHICAGO', lx: 0, ly: 44, al: 'center' },
  { id: 'rochester', line: 'r06', ep: 5, img: 'roll_rochester', name: 'ROCHESTER', lx: -18, ly: -10, al: 'right' }, { id: 'youngstown', line: 'r07', ep: 6, img: 'roll_youngstown', name: 'YOUNGSTOWN', lx: -18, ly: 8, al: 'right' },
  { id: 'kenosha', line: 'r08', ep: 7, img: 'roll_kenosha', name: 'KENOSHA', lx: -18, ly: -6, al: 'right' }, { id: 'bloomington', also: 'springfield', line: 'r09', ep: 8, img: 'roll_zenith', name: 'BLOOMINGTON', lx: 18, ly: 8, name2: 'SPRINGFIELD' },
  { id: 'schenectady', line: 'r10', ep: 9, img: 'roll_schenectady', name: 'SCHENECTADY', lx: 18, ly: -8 }, { id: 'beth', line: 'r11', ep: 10, img: 'c_night11', name: 'BETHLEHEM', lx: 18, ly: 30 } ];
function sRoll(t, s) {
  const l = t - s.t0, P = proj(Object.assign({}, VEAST, s.view || {})), LT = FILM.lineT || {};
  usShape(P, { a: 1 }); let cur = null;
  TOWNS.forEach((tw, i) => { const a0 = (LT[tw.line] ?? 1e9) - s.t0; if (l < a0) return; cur = tw; const p = PL[tw.id], [px, py] = P(p[0], p[1]), k = seg(l, a0, a0 + .4);
    const on = i === TOWNS.length - 1 || (TOWNS[i + 1] && l < (LT[TOWNS[i + 1].line] ?? 1e9) - s.t0);
    dot(px, py, k, on ? C.red : '#E9DFC6', on ? 10 : 7, seg(l, a0, a0 + .9));
    if (tw.also) { const q = PL[tw.also], [qx, qy] = P(q[0], q[1]); dot(qx, qy, k, on ? C.red : '#E9DFC6', on ? 10 : 7); txt(tw.name2, qx + 18, qy + 8, { s: on ? 28 : 20, f: 'Mono', w: 600, ls: 2, c: on ? C.cream : C.dim, a: k, sh: 'rgba(0,0,0,.95)', id: 'rn2' + i }); }
    txt(tw.name, px + tw.lx, py + tw.ly, { s: on ? 28 : 20, f: 'Mono', w: 600, ls: 2, c: on ? C.cream : C.dim, al: tw.al || 'left', a: k, sh: 'rgba(0,0,0,.95)', id: 'rn' + i }); });
  if (s.links) { const kk = seg(l, AT(s, s.links) - s.t0, AT(s, s.links) - s.t0 + 1.6), [bx, by] = P(PL.beth[0], PL.beth[1]);
    TOWNS.slice(0, 9).forEach((tw, i) => { const p = PL[tw.id], [px, py] = P(p[0], p[1]); x.save(); x.globalAlpha = .7; steelRoute([bx, by], [px, py], eio(seg(kk, i * .05, .55 + i * .05)), { lw: 2.5, bend: -.15 }); x.restore(); }); }
  // the picture panel on the right
  if (cur && !s.nopanel) { const a0 = (LT[cur.line] ?? 0) - s.t0, k = seg(l, a0, a0 + .35), X = 1220, Y = 140, w = 640, h = 640;
    x.save(); x.globalAlpha = k; x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 30; x.fillStyle = '#efe6d2'; x.fillRect(X - 12, Y - 12, w + 24, h + 96); x.shadowBlur = 0;
    cover(IM[cur.img], X, Y, w, h, { grade: 'm', still: 1 }); const f = 1 - seg(l, a0, a0 + .12); if (f > 0) { x.globalAlpha = f * .7; x.fillStyle = '#fff'; x.fillRect(X, Y, w, h); x.globalAlpha = k; }
    txt(cur.ep === 10 ? 'EPISODE 10 · TONIGHT' : 'EPISODE ' + cur.ep, X, Y + h + 52, { s: 26, f: 'Mono', w: 600, ls: 3, c: C.ink, id: 'rep' }); x.restore();
    const tg = (s.tags || {})[cur.img]; if (tg) srcTag(tg, 60, 60, .8); }
  if (s.head) txt(s.head, 60, 100, { s: 24, f: 'Mono', w: 600, ls: 4, c: C.dim, a: seg(l, .2, .8), id: 'rh' });
  items(t, s, s.items);
}
// the thank-you: the full map with all ten lit and the steel lines to Bethlehem
function sThanks(t, s) { sRoll(t, Object.assign({}, s, { links: s.links ?? .2, nopanel: 1, view: { X: 410 } })); }
// the end: credits over the lit furnaces, then a clean 20 s for YouTube's end-screen elements (nothing drawn under them)
function sEnd(t, s) {
  const l = t - s.t0; cover(IM[s.img], 0, 0, W, H, { z: lerp(1, 1.05, LK(t, s)), grade: 'm' });
  const kc = seg(l, 3, 4) * (1 - seg(l, 7.4, 8)); shade(0, 0, W, H, lerp(.35, .9, seg(l, 3, 5)) * (1 - .3 * seg(l, 7.4, 8)));
  const L = FILM.credits || []; if (kc > 0) L.forEach((c, i) => txt(c, W / 2, 200 + i * 48, { s: i === 0 ? 42 : 22, f: i === 0 ? 'Sans' : 'Mono', w: i === 0 ? 700 : 600, c: i === 0 ? C.cream : C.dim, al: 'center', a: kc * seg(l, 3.5 + i * .15, 4.2 + i * .15), id: 'cr' + i }));
  txt('SEASON 1 · ALL TEN EPISODES', W / 2, 110, { s: 30, f: 'Mono', w: 600, ls: 6, c: C.cream, al: 'center', a: seg(l, 8.2, 8.8), id: 'endh' });
}
// Season 2: the map dims, new unnamed dots light; and the closing card
function sNext(t, s) {
  const l = t - s.t0, P = proj(VEAST); usShape(P, { a: 1 });
  TOWNS.forEach(tw => { const p = PL[tw.id], [px, py] = P(p[0], p[1]); dot(px, py, lerp(1, .25, seg(l, .3, 1.5)), '#E9DFC6', 7); });
  [[-79.9, 40.4], [-77.96, 39.46], [-87.55, 41.68], [-84.5, 39.1], [-81.7, 41.5]].forEach((p, i) => { const [px, py] = P(p[0], p[1]), a0 = 1.4 + i * .35; dot(px, py, seg(l, a0, a0 + .3), C.red, 10, seg(l, a0, a0 + 1)); });
  items(t, s, s.items);
}
function sS2(t, s) {   // MILL TOWN · SEASON 2 · SUNDAY 31 JANUARY
  const l = t - s.t0; ground();
  if (IM.ml_logo) { const im = IM.ml_logo, h = 380, w = h * im.width / im.height; x.save(); x.globalAlpha = seg(l, .2, .9); x.drawImage(im, W / 2 - w / 2, 120, w, h); x.restore(); if (REC) REC.push({ id: 'logo', text: 'logo', x0: W / 2 - w / 2, y0: 120, x1: W / 2 + w / 2, y1: 120 + h }); }
  stamp('SEASON 2', W / 2, 640, t, s.t0 + .9, { s: 110, rot: -3, seed: 2, id: 's2' });
  txt('SUNDAY 31 JANUARY', W / 2, 800, { s: 52, f: 'Mono', w: 600, ls: 6, c: C.cream, al: 'center', a: seg(l, 1.5, 2.1), id: 's2d' });
}
// a teaser year card: the year alone, stamped onto an engraving
function sYear(t, s) { sStampCard(t, Object.assign({}, s, { word: false, year: null, tag: null })); srcTag(s.tag, 60, 58, .85, 'tg');
  const l = t - s.t0; if (s.y) stamp(String(s.y), 960, 540, t, s.t0 + .5, { s: 200, rot: -4, seed: s.y % 9, id: 'tyear' }); }
// a dimension line (Ferris axle, towers)
function dimLine(X0, Y0, X1, Y1, k, label, o = {}) { if (k <= 0) return; const xm = lerp(X0, X1, eo(k)), ym = lerp(Y0, Y1, eo(k));
  x.save(); x.strokeStyle = o.c || C.red; x.lineWidth = 4; x.shadowColor = 'rgba(0,0,0,.9)'; x.shadowBlur = 8; hair(X0, Y0, xm, ym, o.c || C.red, 4);
  const nx = -(Y1 - Y0), ny = X1 - X0, L = Math.hypot(nx, ny), ux = nx / L * 18, uy = ny / L * 18; hair(X0 - ux, Y0 - uy, X0 + ux, Y0 + uy, o.c || C.red, 4); if (k >= 1) hair(X1 - ux, Y1 - uy, X1 + ux, Y1 + uy, o.c || C.red, 4); x.restore();
  if (k >= 1 && label) txt(label, (X0 + X1) / 2 + (o.lx || 0), (Y0 + Y1) / 2 + (o.ly || -24), { s: o.s || 54, f: 'Mono', w: 600, c: C.red, al: 'center', sh: 'rgba(0,0,0,.95)', id: o.id || 'dim' }); }
const _items0 = items;
items = function (t, s, list) { _items0(t, s, (list || []).filter(it => it.k !== 'dim'));
  for (const it of list || []) if (it.k === 'dim') { const a0 = AT(s, it.at); if (t >= a0) dimLine(it.x0, it.y0, it.x1, it.y1, seg(t, a0, a0 + .9), it.text, it); } };
// the chapter chip (top right): where the steel went, and the year
function counter(s, t) {
  if (!s.chip || ['stampcard', 'title', 'end', 'card', 'beam', 'roll', 'thanks', 'next', 's2', 'yearcard', 'mapus'].includes(s.type)) return;
  const w = Math.max(250, measure(s.chip[0], { s: 26, f: 'Mono', w: 600, ls: 2 }) + 120);
  x.save(); x.globalAlpha = .92; shade(W - w - 24, 24, w, 62, .82); x.fillStyle = C.red; x.fillRect(W - w - 24, 24, 4, 62);
  txt(s.chip[0], W - w - 4, 64, { s: 26, f: 'Mono', w: 600, ls: 2, c: C.cream, id: 'chip' }); txt(String(s.chip[1]), W - 40, 64, { s: 26, f: 'Mono', w: 600, c: C.red, al: 'right', id: 'chipy' }); x.restore();
}
// (needs nightSky from the series engine)
function nightSky(top = '#0b0c12', bot = '#1d1712') { const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, top); g.addColorStop(1, bot); x.fillStyle = g; x.fillRect(0, 0, W, H); }

// source tags: never off the frame (full-frame pictures put theirs top left; long tags slide left to fit)
const _srcTag0 = srcTag;
srcTag = function (str, X, Y, a = 1, id) { if (!str) return; if (Y < 30) { Y = 58; X = Math.max(X, 48); } const w = measure(str, { s: 17, f: 'Mono', w: 600, ls: 1 }) + 14; if (X + w > 1890) X = Math.max(20, 1890 - w); _srcTag0(str, X, Y, a, id); };
