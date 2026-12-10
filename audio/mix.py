#!/usr/bin/env python3
"""Score, foley and narration for "What Happened to Bethlehem Steel? It's Still Holding Up America" (Season 1 finale) → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json. Original score, 66 BPM, D major / B minor, one score at a time.
  The Bethlehem theme (D–F#–A–B–A, F#–E–D: a plain chorale line, for the Christmas town) starts as one piano line in the cold open
  and comes back fuller in the roll call, with low brass.
  1741 hymn (piano, strings) · 1893 bright (harp, glockenspiel) · 1908 a rolling-mill ostinato (piano eighths) · 1910 cellos, minor
  1937 full (strings + horn with the theme) · 1941 minor turning major · 1943 a low marching pulse (contrabass, timpani, horn)
  1972 uneasy minor piano · 1995 piano alone, then wind · 2001 cello, sparse · 2009 the theme returns in D major
  roll call: no score of its own — two seconds of each earlier episode's own music as its town lights (taken from that episode's
  end-card music, where there is no voice), then the theme with trombone and tuba for Bethlehem and the thank-you.
  Season 2: the music stops dead; one new low note (tuba + timpani), a low drone under the three years; SEASON 2 card: the note again.
Rule from the user: nothing but voice or music at the very start (no effect before the first word). Foley: a short metal thud for each
BETHLEHEM stamp, paper for cards, a low thump for red stamps, soft shutter on photo cut-ins; a quiet rivet gun under the Golden Gate,
a furnace roar under the war, a short soft boom when Martin Tower falls, wind after the last cast."""
import json, os, sys, subprocess
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit, brown
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json'))); LT = F['lineT']
N = int(DUR * SR); S.seed(10); np.random.seed(10)
BPM = 66; BEAT = 60 / BPM; BAR = 4 * BEAT
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'D': ('D2', ['A3', 'D4', 'F#4']), 'Bm': ('B1', ['B3', 'D4', 'F#4']), 'G': ('G1', ['B3', 'D4', 'G4']), 'A': ('A1', ['A3', 'C#4', 'E4']),
      'Em': ('E2', ['B3', 'E4', 'G4']), 'F#m': ('F#1', ['A3', 'C#4', 'F#4'])}
THEME = [(0, 'D4', 1), (1, 'F#4', 1), (2, 'A4', 1.5), (3.5, 'B4', .5), (4, 'A4', 2), (6, 'F#4', 1), (7, 'E4', 1), (8, 'D4', 3)]
def theme(t0, inst, v=.42, g=.15, pan=0, tr=0, span=1.0):
    for b_, p, n in THEME: E(t0 + b_ * BEAT * span, inst, oc(p, tr) if tr else p, n * BEAT * span * .95, v, pan, g)
def bars_in(a, b):
    t, i = a, 0
    while t < b - .5: yield t, i; t += BAR; i += 1
def low(bb): return oc(bb, 1) if bb[-1] == '1' else bb
title = next(s for s in SC if s['type'] == 'title'); endcard = next(s for s in SC if s['type'] == 'end')
cards = [s for s in SC if s['type'] == 'stampcard']; ORDER = ['y1741', 'y1893', 'y1908', 'y1910', 'y1937', 'y1941', 'y1943', 'y1972', 'y1995', 'y2001', 'y2009']
roll0 = next(s for s in SC if s['type'] == 'roll')['t0']; gap0 = next(c['t'] for c in CU['cues'] if c['k'] == 's2gap'); s2c = next(c['t'] for c in CU['cues'] if c['k'] == 's2card')
spans = [('hook', 0.0, title['t0'])] + [(ORDER[i], s['t0'], cards[i + 1]['t0'] if i + 1 < len(cards) else roll0) for i, s in enumerate(cards)]
spans += [('roll', roll0, gap0), ('next', gap0, endcard['t0']), ('end', endcard['t0'], DUR)]
quiet = [(q['t0'] - .3, q['t1'] + .2) for q in SC if q['type'] == 'card']
def pad_bars(name, a, b, chords, inst_bass='contrabass', arp=True, strings=True, vio=False, v=1.0):
    for t, i in bars_in(a, b):
        ch = chords[i % len(chords)]; bb, cc = CH[ch]
        E(t, inst_bass, low(bb), BAR + .2, .3 * v, 0, .1, attack=.6)
        if arp:
            for k in range(4): E(t + k * BEAT, 'piano', cc[k % 3] if k != 3 else cc[1], BEAT * 1.3, .2 * v, -.1 + .07 * k, .07)
        if strings: E(t, 'violas', cc[0], BAR + .3, .22 * v, .1, .05, attack=1.0)
        if vio: E(t, 'violins', oc(cc[2], 1), BAR + .3, .2 * v, .25, .04, attack=1.2)
for name, a, b in spans:
    m0 = a + 2.6 if name != 'hook' else VO['h01']['t'] - .05   # the hook's first note sounds with the first word
    if name == 'hook':
        E(m0, 'piano', 'D2', BAR * 2.2, .3, 0, .11); E(m0, 'piano', 'D3', BAR * 2.2, .22, 0, .07)   # one low piano note, held
        theme(VO['h03']['t'] + .3, 'piano', v=.36, g=.12, span=1.15)
        tb = VO['h05']['t']
        for t, i in bars_in(tb, title['t0'] - .8):
            ch = ['D', 'Bm', 'G', 'A'][i % 4]; bb, cc = CH[ch]; E(t, 'piano', low(bb)[:-1] + '2' if not bb.endswith('1') else bb, BAR * 1.1, .24, 0, .09)
            E(t, 'violas', cc[0], BAR + .3, .18, -.1, .045, attack=1.0)
        theme(VO['h07']['t'] - .2, 'clarinet', v=.36, g=.12)
    elif name == 'y1741': pad_bars(name, m0, b - .6, ['D', 'G', 'Bm', 'A']); theme(m0 + BAR * 2, 'clarinet', v=.38, g=.12)
    elif name == 'y1893':
        pad_bars(name, m0, b - .6, ['D', 'A', 'Bm', 'G'], vio=True)
        for t, i in bars_in(m0, b - .6):
            if i % 2 == 0:
                for k, p in enumerate(['D5', 'F#5', 'A5', 'D6']): E(t + k * BEAT / 2, 'glockenspiel', p, 1.0, .22, .2, .04)
    elif name == 'y1908':
        for t, i in bars_in(m0, b - .6):
            ch = ['D', 'D', 'G', 'A'][i % 4]; bb, cc = CH[ch]; E(t, 'contrabass', low(bb), BAR + .2, .3, 0, .1, attack=.4)
            for k in range(8): E(t + k * BEAT / 2, 'piano', [cc[0], cc[2], cc[1], cc[2]][k % 4], BEAT * .45, .17, .1, .055)
        theme(m0 + BAR * 3, 'horn', v=.36, g=.11, tr=-1)
    elif name in ('y1910', 'y2001'):
        for t, i in bars_in(m0, b - .6):
            ch = ['Bm', 'G', 'Em', 'F#m'][i % 4]; bb, cc = CH[ch]
            E(t, 'cellos', low(bb), BAR + .3, .26, -.2, .08, attack=.9)
            if i % 2 == 0: E(t + 2 * BEAT, 'piano', cc[1], BEAT * 2, .18, .15, .06)
    elif name == 'y1937':
        pad_bars(name, m0, b - .6, ['D', 'G', 'Bm', 'A'], vio=True); theme(m0 + BAR * 2, 'horn', v=.42, g=.14, tr=-1); theme(m0 + BAR * 6, 'violins', v=.34, g=.09, tr=1)
    elif name == 'y1941':
        half = a + (b - a) * .6
        for t, i in bars_in(m0, half):
            ch = ['Bm', 'G', 'Em', 'F#m'][i % 4]; bb, cc = CH[ch]; E(t, 'cellos', low(bb), BAR + .3, .26, -.2, .08, attack=.9); E(t + BEAT, 'piano', cc[1], BEAT * 2, .18, .15, .06)
        pad_bars(name, half, b - .6, ['G', 'D', 'A', 'D'])
    elif name == 'y1943':
        for t, i in bars_in(m0, b - .6):
            ch = ['Bm', 'G', 'D', 'A'][i % 4]; bb, cc = CH[ch]
            for k in range(4): E(t + k * BEAT, 'contrabass', low(bb), BEAT * .5, .32, 0, .09, attack=.05)
            E(t, 'timpani', 'D2' if ch in ('Bm', 'D', 'G') else 'A1', 1.2, .25, 0, .06)
            E(t, 'violas', cc[0], BAR + .3, .2, .1, .045, attack=1.0)
        theme(m0 + BAR * 3, 'horn', v=.38, g=.12, tr=-1)
    elif name == 'y1972':
        for t, i in bars_in(m0, b - .6):
            ch = ['Bm', 'Em', 'G', 'F#m'][i % 4]; bb, cc = CH[ch]; E(t, 'piano', low(bb)[:-1] + '2' if not bb.endswith('1') else bb, BAR * 1.2, .22, 0, .08)
            for k in (1, 2.5): E(t + k * BEAT, 'piano', cc[int(k) % 3], BEAT * 1.2, .16, .15, .05)
    elif name == 'y1995':
        for t, i in bars_in(m0, min(b - .6, a + 18)):
            ch = ['Bm', 'G', 'Em', 'F#m'][i % 4]; bb, cc = CH[ch]; E(t, 'piano', low(bb)[:-1] + '2' if not bb.endswith('1') else bb, BAR * 1.3, .2, 0, .075)
    elif name == 'y2009':
        pad_bars(name, m0, b - .6, ['D', 'G', 'Bm', 'A'], vio=True); theme(m0 + BAR * 2, 'clarinet', v=.4, g=.13); theme(m0 + BAR * 6, 'horn', v=.38, g=.12, tr=-1)
    elif name == 'roll':   # one score for the whole roll call (user): piano and strings under the towns, low brass joins for Bethlehem and the thank-you
        tb = a + 1.0; tbr = LT['r11'] - .2
        for t, i in bars_in(tb, b - 1.0):
            ch = ['D', 'G', 'Bm', 'A', 'D', 'G', 'A', 'D'][i % 8]; bb, cc = CH[ch]
            if t >= tbr - BAR * .5: E(t, 'tuba', low(bb), BAR + .2, .3, 0, .09, attack=.4); E(t, 'trombone', cc[0][:-1] + '3', BAR + .2, .26, -.1, .06, attack=.5)
            else: E(t, 'contrabass', low(bb), BAR + .2, .28, 0, .09, attack=.5)
            E(t, 'violas', cc[1], BAR + .3, .24, .1, .05, attack=1.0); E(t, 'violins', oc(cc[2], 1), BAR + .3, .2, .25, .04, attack=1.2)
            for k in range(4): E(t + k * BEAT, 'piano', cc[k % 3] if k != 3 else cc[1], BEAT * 1.3, .18, -.1 + .07 * k, .06)
        theme(tb + BAR, 'clarinet', v=.38, g=.12); theme(tbr, 'horn', v=.44, g=.15, tr=-1); theme(tbr + BAR * 3, 'trombone', v=.4, g=.12, tr=-1)
    elif name == 'next':   # a beat of silence, then one new low note; a low drone under the three years
        E(a + 1.2, 'tuba', 'C2', 5, .4, 0, .12); E(a + 1.2, 'timpani', 'C2', 3, .35, 0, .09)
        for t, i in bars_in(a + BAR + 1.2, s2c - .3): E(t, 'cellos', ['C2', 'Ab1', 'C2', 'G1'][i % 4], BAR + .3, .26, 0, .08, attack=.8)
        E(s2c + .9, 'tuba', 'C2', 4, .4, 0, .12); E(s2c + .9, 'timpani', 'C2', 3, .4, 0, .1); E(s2c + .9, 'horn', 'G3', 3.5, .35, 0, .09)
    elif name == 'end':
        te = a + 1.0; theme(te, 'piano', v=.34, g=.13)
        for p in ('D2', 'A3', 'D4', 'F#4'): E(te + 11 * BEAT, 'piano', p, 8, .26, .1, .1)
        for t, i in bars_in(te + 14 * BEAT, DUR - 3):
            ch = ['D', 'G', 'Bm', 'A'][i % 4]; bb, cc = CH[ch]; E(t, 'violas', cc[0], BAR + .3, .2, 0, .045, attack=1.2); E(t, 'cellos', low(bb), BAR + .3, .22, 0, .06, attack=1.0)
bounds = [(a, b) for _, a, b in spans]
def inside(t):
    for a, b in bounds:
        if a <= t < b: return b
    return DUR
ev = [e for e in ev if e['t'] < DUR - 1]
for e in ev: bnd = inside(e['t']); e['dur'] = max(.1, min(e['dur'], bnd - e['t'] - .15))
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus = S.room(mus, size=.65, mix=.24)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (3 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
REF = np.sqrt(np.mean(mus[_on] ** 2))   # the score's own level, for the callbacks
i0 = int((title['t0'] - .02) * SR); mus[i0:int((title['t0'] + 8.0) * SR)] = 0
mus[int((gap0 - .02) * SR):int((gap0 + 1.2) * SR)] = 0   # the finale's music stops dead before Season 2
for s in cards:   # fade into each stamp card
    f0, f1 = s['t0'] - 1.2, s['t0'] - .05; a_, b_ = int(f0 * SR), int(f1 * SR); mus[a_:b_] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, b_ - a_)))[:, None]

# ── the roll call: two seconds of each episode's own music (its end-card music, no voice) as its town lights ──
EPS = [('r02', 'kannapolis'), ('r03', 'newton'), ('r04', 'flint'), ('r05', 'sears'), ('r06', 'rochester'), ('r07', 'youngstown'), ('r08', 'kenosha'), ('r09', 'zenith'), ('r10', 'schenectady')]
cb = np.zeros((N, 2), np.float32)
for lid, ep in []:
    fj = json.load(open(os.path.join(D, f'../{ep}/film.json'), encoding='utf-8')); e0 = next(s for s in fj['scenes'] if s['type'] == 'end')['t0']
    src = os.path.join(D, f'../{ep}/out/mix.wav')
    if not os.path.exists(src): src = os.path.join(D, f'../{ep}/out/soundtrack.m4a')
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(e0 + 4.5), '-t', '3.2', '-i', src, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout
    y = np.frombuffer(raw, np.float32).reshape(-1, 2).copy(); n = len(y); fi, fo = int(.25 * SR), int(.6 * SR)
    y[:fi] *= np.linspace(0, 1, fi)[:, None]; y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    y = y / (np.sqrt(np.mean(y ** 2)) + 1e-9) * REF * 1.1
    t0 = LT[lid] - .35; a_ = int(t0 * SR); cb[a_:a_ + n] += y[:max(0, min(n, N - a_))]
    print('callback', ep, 'from', round(e0 + 4.5, 1), 's')
# (the per-episode music clips were removed at the user's request: one score for the roll call)

fx = np.zeros((N, 2), np.float32)
def metal_thud(v=1.0):   # the BETHLEHEM stamp: a low thud and a short ring of struck steel
    d = 1.4; t = np.arange(int(d * SR)) / SR; y = thump(.3, 80)[:len(t)] if True else 0
    y = np.pad(y, (0, max(0, len(t) - len(y))))[:len(t)]
    ring = sum(np.sin(2 * np.pi * f * t + i) * a for i, (f, a) in enumerate([(523, .5), (1184, .3), (1931, .2), (2786, .12)])) * np.exp(-t * 6) * .12
    hit = hp(noise(.03), 800) * env_exp(.03, .004) * .4; ring[:len(hit)] += hit
    return ((y * .9 + ring) * v).astype(np.float32)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
def bed(kind, a, b, v):
    n = int((b - a) * SR); t = np.arange(n) / SR
    if kind == 'furnace': y = lp(brown(b - a), 180)[:n] * 1.0 + lp(bp(noise(b - a), 300, 900), 900)[:n] * .15
    elif kind == 'wind': y = bp(noise(b - a), 250, 1200)[:n] * (.6 + .4 * np.sin(t * .7) ** 2)
    elif kind == 'rivet':
        y = np.zeros(n)
        for k0 in np.arange(0, b - a - 1, 2.3):
            for j in range(int(18 + 10 * np.random.rand())):
                p = int((k0 + j * .045) * SR); c = hp(noise(.02), 1500) * env_exp(.02, .003)
                if p + len(c) < n: y[p:p + len(c)] += c
    else: y = np.zeros(n)
    y = y / (np.sqrt(np.mean(y ** 2)) + 1e-9) * v * np.clip(t / 1.5, 0, 1) * np.clip((b - a - t) / 1.5, 0, 1); return y.astype(np.float32)
for c in CU['cues']:
    if c['k'] == 'card': y = metal_thud(); add(fx, y, c['t'], .9, -.05); add(fx, y, c['t'] + .008, .9, .05)
    elif c['k'] == 'shutter': add(fx, shutter(.5), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.7), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.25, 140), c['t'], .05, .2)
sc = lambda lid: next(s for s in SC if s.get('line') == lid)
for kind, a, b, v in [('furnace', sc('g02')['t0'], sc('g05')['t1'], .02)]:   # user: no rivet clicks under the Golden Gate, no wind under 1995
    y = bed(kind, a, b, v); add(fx, y, a, 1.0, -.15); add(fx, y, a + .013, 1.0, .15)
for lid, per, st in [('h06', .45, -.62), ('p06', .55, -.55)]:   # Martin Tower: a short, soft boom on the second frame
    s = sc(lid); tb = s['t0'] + (-st) * s['vd'] + per; y = thump(1.2, 45); add(fx, y, tb, .5, 0)
room = np.repeat(lp(brown(DUR), 400)[:N, None] * .007, 2, axis=1).astype(np.float32)
r0 = int((VO['h01']['t'] + .5) * SR); room[:r0] = 0; room[r0:r0 + 2 * SR] *= np.linspace(0, 1, 2 * SR)[:, None]   # nothing before the first word
fx += room
W_, wsr = sf.read(os.path.join(D, '../title-sequence/audio/whistle.wav')); W_ = soxr.resample(W_, wsr, SR) if wsr != SR else W_
W_ = W_.astype(np.float32) if W_.ndim == 2 else np.repeat(W_[:, None], 2, 1).astype(np.float32)
add(fx, W_[:, 0], title['t0'], .38, -.1); add(fx, W_[:, 1], title['t0'], .38, .1)
# ── narration: every line levelled to the same loudness (RMS of its voiced part) ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
h = VO['h09']; i0, i1 = int(h['t'] * SR), int((h['t'] + h['d'] + .2) * SR); fx[i0:i1] *= .55   # whistle under "This is Mill Town."
out = mus * 14.0 + fx * .7 + voc
first = int((VO['h01']['t'] - .06) * SR); out[:first] = 0   # the very start: silence until the voice and the first note
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
out = np.stack([tp_limit(limit(out[:, c], .5), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 14 + fx * .7)[vm]), 1), 'music alone', round(db((mus * 14)[~vm]), 1))
