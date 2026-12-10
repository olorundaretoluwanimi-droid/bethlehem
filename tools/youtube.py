#!/usr/bin/env python3
"""film.json + SOURCES.jsonl → YOUTUBE.md (title, description with chapters from the real timings, photo credits, pinned comment)."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
F = json.load(open('film.json', encoding='utf-8')); SC = F['scenes']
mmss = lambda t: f'{int(t // 60)}:{int(t % 60):02d}'
ch = [(0, 'The word in the beam')] + [(s['t0'], f"{s['year']} · {s['title']}") for s in SC if s['type'] == 'stampcard']
roll = next(s for s in SC if s['type'] == 'roll')['t0']; nxt = next(s for s in SC if s['type'] == 'yearcard')['t0'] - 3
ch += [(roll, 'Ten towns'), (nxt, 'Season 2')]
cred = []
for l in open('SOURCES.jsonl', encoding='utf-8'):
    d = json.loads(l)
    if d['name'] not in open('film.json', encoding='utf-8').read() and not (d['name'] == 'c_mtdemo'): continue
    cred.append(f"{d['title'].rsplit('.', 1)[0]} — {d['credit'].split(' — ')[-1].replace(', Wikimedia Commons', '')} ({d['license']}) {d['page']}")
out = f"""# Episode 10 (Season 1 finale) — upload package

**File:** artifact "bethlehem" on the finish run · {mmss(F['dur'])}, 1920×1080, subtitles burned in
**Title:** What Happened to Bethlehem Steel? It's Still Holding Up America
**Title test (optional):** What Happened to Bethlehem Steel? Its Name Is Still in Your Walls
**Schedule:** Sun 24 Jan 2027, 11:00 AM Eastern · **Audience:** not made for kids · **Altered content:** Yes (AI narration voice) · **Category:** Education
**Playlist:** Season 1: Company Towns, and All Episodes · **End screen (last 20 s, nothing drawn under it):** Season 1 playlist + Subscribe · **Card at the roll call ({mmss(roll)}):** Season 1 playlist

**Thumbnails:** out/Bethlehem_thumb_A_STILL_STANDING.jpg (main), B_STILL_UP and C_283765 in Test & Compare; change none until the test ends.

**Pinned comment:** Go and look: is the word BETHLEHEM rolled into a beam in your basement, garage, barn or a bridge near you? Tell us where. And if you or your family worked for Bethlehem Steel — in Bethlehem, Sparrows Point, Lackawanna, Johnstown, Burns Harbor or the shipyards — tell us where and when. Thank you for watching Season 1. We read every comment. Spotted a mistake? Tell us and we'll pin the correction.

## Description

Somewhere in America there's a basement with a steel beam across the ceiling, and the word BETHLEHEM rolled into it. The same word is in the Golden Gate Bridge, the Chrysler Building and the George Washington Bridge. The company that rolled it went bankrupt in 2001. The steel is still holding.

The Season 1 finale of Mill Town follows the steel out of Bethlehem, Pennsylvania: the Ferris wheel's axle, Charles Schwab's beam, the Sunday strike of 1910, 1,121 wartime ships, Martin Tower's extra corners, the last cast in 1995, the pension, and the five furnaces still standing over a casino. Then all ten towns of Season 1, and a first look at Season 2.

CHAPTERS
""" + '\n'.join(f'{mmss(t)} {n}' for t, n in ch) + """

SOURCES
National Museum of Industrial History, Bethlehem · Lehigh University Libraries, "Beyond Steel" · Pennsylvania Historical and Museum Commission markers (Bethlehem Steel, Grey beam, 1910 strike) · Pension Benefit Guaranty Corporation (Dec 2002) · U.S. Census Bureau (2020) · Library of Congress (Walker Evans; FSA/OWI) · Historic Bethlehem · Cleveland-Cliffs (Burns Harbor)

PHOTOGRAPHS (free licences; drawings and maps are our own)
""" + '\n'.join(cred) + """
Roll call pictures: from Episodes 1–9, credited in those episodes' descriptions.
Thumbnails: Golden Gate Bridge at dusk — Carol M. Highsmith, Library of Congress (public domain); the furnaces at night — Jack from Leesport (CC BY-SA 2.0); graveyard and steel mill — Walker Evans, 1935, Library of Congress (public domain).

MUSIC: original score. Narration voice: AI (ElevenLabs).
"""
open('YOUTUBE.md', 'w', encoding='utf-8').write(out); print('YOUTUBE.md', len(ch), 'chapters')
