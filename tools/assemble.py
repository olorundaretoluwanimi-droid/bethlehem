# index.html = the series engine (from ../schenectady, lines 1–515) + tools/ep10.js + frame/boot code
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
head = open('research/_head.html', encoding='utf-8').read(); tail = open('research/_tail.html', encoding='utf-8').read(); ep = open('tools/ep10.js', encoding='utf-8').read()
head = head.replace('<title>What Happened to Schenectady? The City GE Built</title>', "<title>What Happened to Bethlehem Steel? It's Still Holding Up America</title>")
a = """const SCN = { aer: sAer, hero: sHero, pair: sPair, clip: sClip, thennow: sThenNow, card: sCard, wall: sWall, page: sPage, title: sTitle, end: sEnd, type: sType,
  sign: sSign, scantv: sScanTV, ilium: sIlium, slogan: sSlogan, tomb: sTomb, split: sSplit, chart: sChart };"""
assert a in tail
tail = tail.replace(a, """const SCN = { aer: sAer, hero: sHero, pair: sPair, thennow: sThenNow, card: sCard, wall: sWall, page: sPage, title: sTitle, end: sEnd, type: sType,
  stampcard: sStampCard, beam: sBeam, mapus: sMapUS, grey: sGrey, ships: sShips, corners: sCorners, jobs: sJobs, pension: sPension, implode: sImplode,
  roll: sRoll, thanks: sThanks, next: sNext, s2: sS2, yearcard: sYear };""")
tail = tail.replace("nx.type === 'sign'", "nx.type === 'stampcard'").replace("const names = new Set();", "const names = new Set(['ml_logo']);")
tail = tail.replace("load(`assets/${n}.jpg`)", "load(`assets/${n}.${n === 'ml_logo' ? 'png' : 'jpg'}`)")
open('index.html', 'w', encoding='utf-8').write(head + ep + '\n' + tail); print('index.html assembled')
