#!/usr/bin/env python3
"""Short "Check your basement for this word" (1080×1920, ~39 s), after Episode 10 → short/film.json, short/beth.srt, short/mix.wav.
Run with the library Python. Voice: short/vo (clean_vo.py takes of the episode's voice); word times from short/words.json (faster-whisper).
Score: a light cue on the Bethlehem theme (D–F#–A–B–A, F#–E–D) at 66 BPM, piano + soft strings. Foley: a metal thud when BETHLEHEM
lands, soft shutters on the landmark cuts, a low thump under the badge. Nothing before the first word but the first note (user rule)."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser('~/lemo-opuscar'))
from core.audio import sampler as S
from core.audio.sfx import SR, add, hp, lp, noise, env_exp, thump, norm, limit
L = {l['id']: l for l in json.load(open(f'{D}/lines.json', encoding='utf-8'))}
WD = json.load(open(f'{D}/words.json'))
T = {'c_ggbcol': 'THE GOLDEN GATE BRIDGE · 2007\nPHOTO: BERNARD SPRAGG (CC0)', 'c_chrys30': 'THE CHRYSLER BUILDING · c. 1930\nDETROIT PUBLISHING CO. (PUBLIC DOMAIN)',
     'c_gwb28': 'THE GEORGE WASHINGTON BRIDGE UNDER CONSTRUCTION · 1928\nPACIFIC AND ATLANTIC (PUBLIC DOMAIN)',
     'c_night11': 'THE FURNACES LIT AT NIGHT, STEELSTACKS, BETHLEHEM · DEC 2011\nPHOTO: JACK FROM LEESPORT (CC BY-SA 2.0)'}
GAP = {'b01': .35, 'b02': .6, 'b03': .55, 'b04': .45, 'b05': .5}
voice, subs, t, VT = [], [], .3, {}
def word_t(lid, w):   # start of the first word that begins with w, in film time
    for a, s, e in WD[lid]['words']:
        if a.lower().strip('.,?').startswith(w.lower()): return round(VT[lid] + s, 3)
    raise SystemExit(f'{w} not in {lid}')
for lid in ['b01', 'b02', 'b03', 'b04', 'b05', 'b06']:
    d = WD[lid]['d']; VT[lid] = round(t, 3); voice.append(dict(id=lid, t=round(t, 3), d=round(d, 3)))
    ws = WD[lid]['words']; chunks = L[lid]['subs']; i = 0
    for k, c in enumerate(chunks):   # each caption starts on its own first word
        a = VT[lid] + (ws[min(i, len(ws) - 1)][1] if k else 0); i += len(c.split())
        b = VT[lid] + (ws[min(i, len(ws)) - 1][2] + .25 if k < len(chunks) - 1 else d)
        subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=c))
    for s, n in zip(subs, subs[1:]): s['t1'] = min(s['t1'], n['t0'] - .02)
    t += d + GAP.get(lid, 0)
DUR = round(VT['b06'] + WD['b06']['d'] + 2.2, 3)
land = word_t('b03', 'Bethlehem')
scenes = [dict(type='beam', t0=0, t1=VT['b04'] - .15, sweepEnd=round(land - .05, 3), land=land,
               tag='ILLUSTRATION · A BASEMENT I-BEAM WITH\nTHE MILL\'S NAME ROLLED INTO IT')]
cuts = [('c_ggbcol', VT['b04'] - .15, 'GOLDEN GATE', word_t('b04', 'Golden'), dict(fx=.09, grade='m')), ('c_chrys30', word_t('b04', 'Chrysler') - .15, 'CHRYSLER', word_t('b04', 'Chrysler'), dict(fy=.3)),
        ('c_gwb28', word_t('b04', 'George') - .15, 'GW BRIDGE', word_t('b04', 'George'), dict(fx=.55))]
for k, (img, a, lab, la, o) in enumerate(cuts):
    scenes.append(dict(type='photo', img=img, t0=round(a, 3), place=lab, placeAt=round(la, 3), tag=T[img], z=[1.0, 1.06], **o))
scenes.append(dict(type='night', img='c_night11', t0=round(VT['b05'] - .15, 3), fx=.62, grade='m', z=[1.0, 1.1], tag=T['c_night11'],
                   stamps=[dict(text='BANKRUPT 2001.', at=word_t('b05', 'bankrupt'), y=430, c='paper2'), dict(text='STEEL STILL UP.', at=word_t('b05', 'still'), y=580, c='red')]))
scenes.append(dict(type='end', t0=round(VT['b06'] - .2, 3), thumb='thumb_beth', ep='WHAT HAPPENED TO BETHLEHEM STEEL?'))
for a, b in zip(scenes, scenes[1:]): a['t1'] = b['t0']
scenes[-1]['t1'] = DUR
json.dump(dict(dur=DUR, scenes=scenes, subs=subs, voice=voice), open(f'{D}/film.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
def ts(v): m, s = divmod(v, 60); return f'00:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}'
open(f'{D}/beth.srt', 'w', encoding='utf-8').write('\n'.join(f'{k + 1}\n{ts(s["t0"])} --> {ts(s["t1"])}\n{s["text"]}\n' for k, s in enumerate(subs)))
print('short', DUR, 's · BETHLEHEM lands', land, '· end card', scenes[-1]['t0'])

# ── sound ──
N = int(DUR * SR); S.seed(10); np.random.seed(10); BEAT = 60 / 66; BAR = 4 * BEAT
CH = {'D': ('D2', ['A3', 'D4', 'F#4']), 'Bm': ('B1', ['B3', 'D4', 'F#4']), 'G': ('G1', ['B3', 'D4', 'G4']), 'A': ('A1', ['A3', 'C#4', 'E4'])}
THEME = [(0, 'D4', 1), (1, 'F#4', 1), (2, 'A4', 1.5), (3.5, 'B4', .5), (4, 'A4', 2), (6, 'F#4', 1), (7, 'E4', 1), (8, 'D4', 3)]
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
def b2(n): return n if n[-1] != '1' else n[:-1] + '2'
t0 = VT['b01'] - .05
E(t0, 'piano', 'D2', BAR * 2, .3, 0, .11); E(t0, 'piano', 'D3', BAR * 2, .22, 0, .07)   # one low note with the first word
for b_, p, n in THEME: E(VT['b02'] + .2 + b_ * BEAT * 1.1, 'piano', p, n * BEAT * 1.05, .34, 0, .12)   # the theme while the light searches
tb, i = land, 0
while tb < scenes[-1]['t0'] - .5:   # from the stamp on: the chords under it, strings in
    ch = ['D', 'G', 'Bm', 'A'][i % 4]; bb, cc = CH[ch]
    E(tb, 'contrabass', b2(bb), BAR + .2, .28, 0, .1, attack=.4); E(tb, 'violas', cc[0], BAR + .3, .22, .1, .05, attack=.8)
    for k in range(4): E(tb + k * BEAT, 'piano', cc[k % 3] if k != 3 else cc[1], BEAT * 1.3, .2, -.1 + .07 * k, .07)
    tb += BAR; i += 1
for b_, p, n in THEME: E(VT['b05'] + .3 + b_ * BEAT, 'horn', p[:-1] + '3', n * BEAT * .95, .36, 0, .1)   # the theme again, low horn, over the furnaces
te = scenes[-1]['t0']
for p in ('D2', 'A3', 'D4', 'F#4'): E(te, 'piano' if p != 'D2' else 'contrabass', p, DUR - te + .5, .26, 0, .1)   # home chord under the badge
E(te, 'violins', 'A4', DUR - te + .5, .2, .2, .04, attack=1.0)
mus = S.render(ev, dur=DUR, master=False)[:N]; mus = np.pad(mus, ((0, max(0, N - len(mus))), (0, 0)))[:N]; mus = S.room(mus, size=.6, mix=.24)[:N]
fx = np.zeros((N, 2), np.float32)
def metal_thud():
    d = 1.4; tt = np.arange(int(d * SR)) / SR; y = thump(.3, 80); y = np.pad(y, (0, max(0, len(tt) - len(y))))[:len(tt)]
    ring = sum(np.sin(2 * np.pi * f * tt + i) * a for i, (f, a) in enumerate([(523, .5), (1184, .3), (1931, .2), (2786, .12)])) * np.exp(-tt * 6) * .12
    hit = hp(noise(.03), 800) * env_exp(.03, .004) * .4; ring[:len(hit)] += hit; return (y * .9 + ring).astype(np.float32)
def shutter(v=1.0):
    d = .09; a = hp(noise(d), 2000) * env_exp(d, .006); b = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a)]; return norm(a + b * .8) * v
y = metal_thud(); add(fx, y, land, .9, -.05); add(fx, y, land + .008, .9, .05)
for s in scenes[1:]:
    if s['type'] in ('photo', 'night'): add(fx, shutter(.6), s['t0'], .14, -.2)
    for st in s.get('stamps', []): add(fx, thump(.25, 140), st['at'], .05, .2)
add(fx, thump(.4, 60), scenes[-1]['t0'] + .3, .2)
voc = np.zeros((N, 2), np.float32); gd = np.ones(N)
for v in voice:
    y, sr = sf.read(f'{D}/vo/{v["id"]}.wav'); y = y if y.ndim == 1 else y.mean(1); y = soxr.resample(y, sr, SR)
    fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); on = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[on] ** 2).mean()) + 1e-9) * .1; add(voc, y.astype(np.float32), v['t'], 1.0, 0)
    gd[int(v['t'] * SR):int((v['t'] + len(y) / SR) * SR)] = .4
gd = uniform_filter1d(gd, int(.4 * SR)); mus *= gd[:, None]
out = mus * 12.0 + fx * .7 + voc; out[:int((VT['b01'] - .06) * SR)] = 0   # nothing before the first word and its note
tail = int(1.5 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
out = np.stack([limit(out[:, c], .5) for c in range(2)], 1); sf.write(f'{D}/mix.wav', out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = gd < .9
print('mix ok · voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 12 + fx * .7)[vm]), 1), 'music alone', round(db((mus * 12)[~vm]), 1))
