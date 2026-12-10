#!/usr/bin/env python3
"""lines.json + cleaned narration durations + the shot list below → film.json and audio/cues.json.
Episode 10, Bethlehem (Season 1 finale): the name in the beam. Each chapter opens on a place the steel went with BETHLEHEM stamped
onto it (the chapter's first line, "Chicago, 1893", is spoken over the card, no caption); a chip top right keeps the place and year.
'at' values: seconds after the line starts, or a negative fraction of the line."""
import json, os, copy
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(D, 'audio/lines.json'), encoding='utf-8'))
DUR = json.load(open(os.environ.get('DURFILE') or os.path.join(D, 'audio/vo/dur.json')))
GAP, QGAP, TITLE, END, TAG_IN = 0.55, 1.3, 8.0, 28.0, 1.2
PRE_CARD, CARD_LEAD = 0.5, 1.1
QUIET = {'h04', 'h07', 'h08', 'a08', 'b07', 'c08', 'd07', 'e08', 'f07', 'g08', 'k08', 'm06', 'n08', 'p07', 'r11', 'r14', 's03'}

def I(k, **o): return dict(k=k, **o)
def hero(img, tag, **k): return dict(type='hero', img=img, tag=tag, **k)
def full(img, tag, **k): return dict(type='hero', img=img, tag=tag, box=[0, 0, 1920, 1080], noflash=k.pop('noflash', 0), **k)
def pair(L_, R_, **k): return dict(type='pair', L=L_, R=R_, **k)
def typ(lines, **k): return dict(type='type', lines=lines, **k)
def cont(**k): return dict(cont=True, **k)
def wall(photos, tag, **k): return dict(type='wall', photos=photos, tag=tag, **k)
def ST(text, at=.3, x=1540, y=200, s=64, **k): return I('stamp', text=text, x=x, y=y, s=s, at=at, **k)
def CT(to, label, at=-.5, x=1440, y=880, s=100, **k): return I('count', to=to, label=label, x=x, y=y, s=s, at=at, **k)
def TX(text, x, y, at=.3, s=44, **k): return I('txt', text=text, x=x, y=y, s=s, at=at, **k)
def beam(**k): return dict(type='beam', tag='ILLUSTRATION · A BASEMENT I-BEAM WITH THE MILL\'S NAME ROLLED INTO IT', **k)
def mapus(**k): return dict(type='mapus', **k)

T = {
 'c_xmasbr': 'CHRISTMAS ON THE HILL TO HILL BRIDGE, BETHLEHEM · POSTCARD, 1930s · MEBANE GREETING CARD CO. (PUBLIC DOMAIN)',
 'c_gemein': 'THE MORAVIAN GEMEIN HAUS (1741), CHURCH STREET, BETHLEHEM · 2022 · PHOTO: W_LEMAY (CC BY-SA 2.0)',
 'c_cmc': 'CENTRAL MORAVIAN CHURCH, BETHLEHEM · 2022 · PHOTO: W_LEMAY (CC BY-SA 2.0)',
 'c_penn81b': 'THE BETHLEHEM IRON WORKS · JOSEPH PENNELL, 1881 (PUBLIC DOMAIN)',
 'c_lehigh91': 'PACKER HALL, LEHIGH UNIVERSITY, SOUTH BETHLEHEM · ENGRAVING, 1891 (PUBLIC DOMAIN)',
 'c_packer': 'PACKER HALL, LEHIGH UNIVERSITY · 2006 · PHOTO: PETER L. MOORE (PUBLIC DOMAIN)',
 'c_ferris2': 'THE FERRIS WHEEL, WORLD\'S COLUMBIAN EXPOSITION, CHICAGO · 1893 (PUBLIC DOMAIN)',
 'c_ferris': 'THE FERRIS WHEEL, CHICAGO · B. L. SINGLEY, 1893 (PUBLIC DOMAIN)',
 'c_axle': 'THE FERRIS WHEEL AXLE BEFORE INSTALLATION, CHICAGO · 1893 (NO KNOWN RESTRICTIONS)',
 'c_gun18': 'GUN SHOP, BETHLEHEM STEEL WORKS · c. 1918 · NATIONAL ARCHIVES (PUBLIC DOMAIN)',
 'c_armor18': 'FORGING ARMOR PLATE, BETHLEHEM · 1918 · NATIONAL ARCHIVES (PD)',
 'c_sky29': 'MIDTOWN MANHATTAN\'S CHANGING SKYLINE · 1929 · WILLIAM FRANGE (PUBLIC DOMAIN)',
 'c_schwab01': 'CHARLES M. SCHWAB · 1901 (PUBLIC DOMAIN)',
 'c_pc1935': 'BETHLEHEM STEEL CO., BETHLEHEM · POSTCARD, 1930s · MEBANE GREETING CARD CO. (PUBLIC DOMAIN)',
 'c_esb_gird': 'IRONWORKERS ON THE EMPIRE STATE BUILDING · 1930–31 · LEWIS HINE (NO KNOWN RESTRICTIONS)',
 'c_oldtimer': 'AN IRONWORKER ON THE EMPIRE STATE BUILDING · 1930 · LEWIS HINE (PUBLIC DOMAIN)',
 'c_evans': 'GRAVEYARD AND STEEL MILL, BETHLEHEM · NOVEMBER 1935 · WALKER EVANS, FSA, LIBRARY OF CONGRESS (PUBLIC DOMAIN)',
 'c_evans2': 'STEELWORKERS\' HOUSES AND THE MILL, BETHLEHEM · 1935 · WALKER EVANS, FSA, LIBRARY OF CONGRESS (PUBLIC DOMAIN)',
 'c_ggbcol': 'THE GOLDEN GATE BRIDGE · 2007 · PHOTO: BERNARD SPRAGG (CC0)',
 'c_ggbopen': 'OPENING DAY ON THE GOLDEN GATE BRIDGE · 27 MAY 1937 · PHOTO: MR. EULER (CC BY-SA 3.0)',
 'c_ggb34': 'THE GOLDEN GATE BRIDGE UNDER CONSTRUCTION · JULY 1934 · CHAS. M. HILLER (PUBLIC DOMAIN)',
 'c_chrys30': 'THE CHRYSLER BUILDING · c. 1930 · DETROIT PUBLISHING CO. (PUBLIC DOMAIN)',
 'c_gwb28': 'THE GEORGE WASHINGTON BRIDGE UNDER CONSTRUCTION · 1928 · PACIFIC AND ATLANTIC (PUBLIC DOMAIN)',
 'c_mohawk': 'MOHAWK IRONWORKERS ON THE CHRYSLER BUILDING · LATE 1920s · CHARLES RIVERS (PUBLIC DOMAIN)',
 'c_vn62': 'THE VERRAZZANO-NARROWS BRIDGE BEGINS · 1962 · MTA (CC BY 2.0)',
 'c_bf19': 'THE BLAST FURNACES, BETHLEHEM · 2019 · PHOTO: BRETTLEWIS88 (CC BY-SA 4.0)',
 'c_bf18': 'THE FIVE BLAST FURNACES, BETHLEHEM · 2018 · PHOTO: ACROTERION (CC BY-SA 4.0)',
 'c_murray': 'PHILIP MURRAY · 1936 · HARRIS & EWING, LIBRARY OF CONGRESS (PUBLIC DOMAIN)',
 'c_henry41': 'THE PATRICK HENRY, THE FIRST LIBERTY SHIP, LAUNCHED AT BETHLEHEM-FAIRFIELD, BALTIMORE · 1941 · U.S. NAVY (PUBLIC DOMAIN)',
 'c_poster': '"AMERICA NEEDS SHIPS" · WAR POSTER, 1941–45 · NATIONAL ARCHIVES (PUBLIC DOMAIN)',
 'c_bflaunch': 'LAUNCHING CEREMONY, BETHLEHEM-FAIRFIELD SHIPYARD, BALTIMORE · MAY 1943 · ARTHUR S. SIEGEL, OWI (PUBLIC DOMAIN)',
 'c_welders43': 'WELDERS ON THE LIBERTY SHIP FREDERICK DOUGLASS, BETHLEHEM-FAIRFIELD · 1943 · ROGER SMITH, OWI (PUBLIC DOMAIN)',
 'c_women43': 'WOMEN STEELWORKERS, REPUBLIC STEEL · 1943 · M. COLLINS, OWI (PD)',
 'c_bfleave': 'SHIFT CHANGE, BETHLEHEM-FAIRFIELD YARD · 1943 · M. COLLINS, OWI (PD)',
 'c_sparrows40': 'BETHLEHEM STEEL, SPARROWS POINT, MARYLAND · 1940 · JOHN VACHON, FSA (PUBLIC DOMAIN)',
 'c_mt': 'MARTIN TOWER, BETHLEHEM · PHOTO: WIKIMEDIA COMMONS (CC BY-SA 3.0)',
 'c_bsky': 'BETHLEHEM AND MARTIN TOWER · OCT 2006 · PHOTO: MIAMPIETRO (CC BY-SA 3.0)',
 'c_burns64': 'BETHLEHEM STEEL\'S BURNS HARBOR PLANT, INDIANA · c. 1964 · VIA BUCKYBALL7 (CC BY-SA 4.0)',
 'c_lastbf': 'THE LAST BLAST FURNACES, BETHLEHEM · 2009 · PHOTO: POLLYKANTER (CC BY-SA 3.0)',
 'c_lynch': 'A BLAST FURNACE, BETHLEHEM · 2026 · PHOTO: PATRICK J. LYNCH (CC BY 4.0)',
 'c_plant1911': 'A BETHLEHEM STEEL CORPORATION SHARE CERTIFICATE, CANCELLED · 1911 (PUBLIC DOMAIN)',
 'c_night11': 'THE FURNACES LIT AT NIGHT, STEELSTACKS, BETHLEHEM · DEC 2011 · PHOTO: JACK FROM LEESPORT (CC BY-SA 2.0)',
 'c_windcreek': 'WIND CREEK BETHLEHEM, ON THE OLD PLANT · NOV 2023 · PHOTO: MR. MATTÉ (CC BY 4.0)',
 'c_machine': 'THE OLD MACHINE SHOP, BETHLEHEM · 2022 · PHOTO: W_LEMAY (CC BY-SA 2.0)',
 'c_rail1877': 'BLOCKADE OF ENGINES, MARTINSBURG · HARPER\'S WEEKLY, 11 AUG 1877 (PUBLIC DOMAIN)',
 'c_home92': 'THE PINKERTON BARGES BURNING, HOMESTEAD · JULY 1892 · B. L. H. DABBS (PUBLIC DOMAIN)',
}
MTD = 'MARTIN TOWER COMES DOWN · 19 MAY 2019 · PHOTO: MICHAEL J. CUOZZO (CC BY-SA 4.0)'
ROLLT = {'roll_kannapolis': 'EPISODE 1 · CANNON MILLS, KANNAPOLIS · POSTCARD (PUBLIC DOMAIN)', 'roll_newton': 'EPISODE 2 · MAYTAG ADVERTISEMENT, 1916 (PUBLIC DOMAIN)',
         'roll_flint': 'EPISODE 3 · SIT-DOWN STRIKE, FLINT · 1937 · LIBRARY OF CONGRESS (PUBLIC DOMAIN)', 'roll_sears': 'EPISODE 4 · SEARS, ROEBUCK CATALOGUE, 1897 (PUBLIC DOMAIN)',
         'roll_rochester': 'EPISODE 5 · "THE KODAK GIRL" · 1909 · LIBRARY OF CONGRESS (PUBLIC DOMAIN)', 'roll_youngstown': 'EPISODE 6 · CAMPBELL WORKS AT NIGHT, YOUNGSTOWN · POSTCARD (PUBLIC DOMAIN)',
         'roll_kenosha': 'EPISODE 7 · KENOSHA HOMECOMING · 2025 · PHOTO: CHRISTOPHER ZIEMNOWICZ (CC BY 4.0)', 'roll_zenith': 'EPISODE 8 · "OUR FIRST COLOR TV. MADE BY RCA." · PHOTO: ROBERT ASHWORTH (CC BY 2.0)',
         'roll_schenectady': 'EPISODE 9 · THE GE SIGN, SCHENECTADY · 2022 · PHOTO: TYLER A. McNEIL (CC BY-SA 4.0)', 'c_night11': 'EPISODE 10 · ' + T['c_night11']}
def H(img, **k): return hero(img, T[img], **k)
def F(img, **k): return full(img, T[img], **k)

S = {
 # ── cold open: the beam ──
 'h01': beam(sweep=[120, 960], sweepAt=[.4], r=[240, 420], z=[1.0, 1.22]),   # one continuous flashlight pass over h01–h04
 'h02': cont(), 'h03': cont(),
 'h04': cont(set=dict(sweepEnd=.1)),
 'h05': mapus(routes=[dict(to='sf', at=.2, labels=['GOLDEN GATE BRIDGE'], bend=-.12, pics=[dict(img='c_ggbcol', x=250, y=540, w=260, h=170)]),
                      dict(to='nyc', at=-.3, dur=.9, labels=['CHRYSLER BUILDING', 'GEORGE WASHINGTON BRIDGE'], al='right', lx=-40, ly=-120, step=1.2,
                           pics=[dict(img='c_chrys30', x=1600, y=130, w=150, h=200), dict(img='c_gwb28', x=1600, y=480, w=240, h=160)])],
              bl=[-20, 44], bal='right', tag='PHOTOS: BERNARD SPRAGG (CC0) · DETROIT PUBLISHING CO. · PACIFIC AND ATLANTIC (PUBLIC DOMAIN)'),
 'h06': dict(type='implode', start=-.62, per=.45, tag=MTD, frames=[f'c_mtd{i}' for i in range(5)]),
 'h07': F('c_ggbcol', z=[1.0, 1.08]),
 'h08': F('c_evans', z=[1.0, 1.08]),
 # ── 1741 ──
 'a02': F('c_gemein', z=[1.0, 1.08], items=[ST('1741', at=.4, x=1560, y=200, s=70)]),
 'a03': typ(['CHRISTMAS EVE, 1741', 'BETHLEHEM'], redLine=0, s=110, img='c_cmc', dim=.82, tag=T['c_cmc']),
 'a04': F('c_cmc', z=[1.0, 1.1], fy=.4),
 'a05': F('c_penn81b', z=[1.0, 1.08], items=[ST('1857 · SAUCONA IRON CO.', at=-.55, x=1380, y=200, s=54)]),
 'a06': pair(dict(img='c_lehigh91', box=[110, 160, 820, 640], tag=T['c_lehigh91']), dict(img='c_packer', box=[990, 200, 820, 600], at=-.5, tag=T['c_packer']),
             items=[ST('LEHIGH · 1865', at=.4, x=960, y=900, s=56)]),
 'a07': F('c_penn81b', z=[1.12, 1.22], fx=.65),
 'a08': F('c_xmasbr', z=[1.0, 1.08], items=[ST('CHRISTMAS CITY · 1937', at=-.5, x=1460, y=200, s=54)]),
 # ── 1893 ──
 'b02': F('c_ferris2', z=[1.0, 1.06]),
 'b03': H('c_ferris', box=[500, 60, 920, 900], z=[1.0, 1.05], items=[CT(264, 'FEET HIGH', at=-.45, x=1680, y=420, s=90), CT(2000, 'PEOPLE AT A TIME', at=-.2, x=1680, y=700, s=90)]),
 'b04': F('c_axle', z=[1.0, 1.0], noflash=0),
 'b05': cont(items=[I('dim', x0=110, y0=190, x1=1690, y1=190, text='45 FEET', at=.1), TX('MORE THAN 40 TONS', 1690, 960 - 80, at=-.45, s=48, f='Mono', w=600, c='#E5512F', al='right')]),
 'b06': pair(dict(img='c_gun18', box=[110, 180, 840, 660], tag=T['c_gun18']), dict(img='c_armor18', box=[1000, 160, 820, 680], at=-.45, tag=T['c_armor18'])),
 'b07': F('c_gun18', z=[1.08, 1.18]),
 # ── 1908 ──
 'c02': H('c_schwab01', box=[610, 70, 700, 880], z=[1.0, 1.05], items=[TX('CHARLES M. SCHWAB', 1360, 700, at=.6, s=36, f='Mono', w=600), TX('1862–1939', 1360, 744, at=.8, s=28, f='Mono', w=600, c='#E5512F')]),
 'c03': typ(['1904', 'BETHLEHEM STEEL CORPORATION'], redLine=0, s=96, img='c_pc1935', dim=.84, tag=T['c_pc1935']),
 'c04': dict(type='grey', morph=99, tag='HOW A BIG BEAM WAS MADE · DIAGRAM'),
 'c05': cont(set=dict(morph=-.55)),
 'c06': cont(items=[ST('1908', at=.4, x=1500, y=200, s=80)]),
 'c07': cont(set=dict(nameAt=-.45)),
 'c08': F('c_esb_gird', z=[1.0, 1.1]),
 # ── 1910 ──
 'd02': F('c_evans2', z=[1.0, 1.08], items=[ST('12 HOURS A DAY', at=.4, x=1460, y=180, s=56), ST('7 DAYS A WEEK', at=-.4, x=1460, y=290, s=56, seed=4)]),
 'd03': typ(['4 FEBRUARY 1910', 'ON STRIKE'], redLine=0, s=120, img='c_pc1935', dim=.86, tag='THE 1910 STRIKE · PENNSYLVANIA HISTORICAL AND MUSEUM COMMISSION', items=[CT(9000, 'MEN OUT, ABOUT', at=-.35, x=960, y=880, s=90)]),
 'd04': F('c_evans2', z=[1.15, 1.25], fx=.2, grade='b', items=[ST('ONE MAN KILLED', at=-.3, x=1460, y=200, s=60)]),
 'd05': typ(['104 DAYS', 'NO UNION'], redLine=0, s=130, img='c_penn81b', dim=.86, tag=T['c_penn81b']),
 'd06': F('c_pc1935', z=[1.05, 1.15], items=[ST('REPORT TO CONGRESS · 1910', at=-.3, x=1380, y=200, s=54)]),
 'd07': typ(['THE 12-HOUR DAY', 'ENDS IN STEEL · 1923'], redLine=1, s=100, img='c_evans2', dim=.86, tag=T['c_evans2']),
 # ── 1937 ──
 'e02': F('c_ggbcol', z=[1.08, 1.16], fx=.3),
 'e03': mapus(routes=[dict(to='sf', at=.6, dur=2.6, labels=['GOLDEN GATE BRIDGE', 'STEEL FROM PENNSYLVANIA'], lx=24, ly=50, step=1.0, bend=-.12)], tag=''),
 'e04': H('c_ggb34', box=[560, 60, 800, 900], z=[1.0, 1.06], items=[CT(746, 'FEET ABOVE THE WATER', at=.2, x=1650, y=440, s=90), ST('MAY 1937', at=-.35, x=1650, y=700, s=60)]),
 'e05': F('c_ggbopen', z=[1.0, 1.08], fy=.3),
 'e06': wall([dict(img='c_chrys30', x=360, y=470, w=420, h=560, r=-2, at=.1, cap='CHRYSLER BUILDING · 1930'),
              dict(img='c_gwb28', x=960, y=440, w=540, h=400, r=1.5, at=-.3, cap='GEORGE WASHINGTON BRIDGE · 1931'),
              dict(img='c_mohawk', x=1540, y=480, w=520, h=360, r=-1, at=-.75, cap='ROCKEFELLER CENTER ERA · 1930s')], tag='NEW YORK · STEEL FROM BETHLEHEM'),
 'e07': F('c_vn62', z=[1.0, 1.08], items=[ST('1964', at=-.45, x=1600, y=200, s=80)]),
 'e08': F('c_bf19', z=[1.0, 1.1], items=[TX('1,000,000,000+ TONS', 960, 520, at=-.4, s=100, f='Mono', w=600, c='#E5512F', al='center'), TX('OF STEEL · 1905–1999', 960, 590, at=-.3, s=36, f='Mono', w=600, al='center')]),
 # ── 1941 ──
 'f02': F('c_evans', z=[1.0, 1.1], items=[ST('NOVEMBER 1935', at=.5, x=1500, y=200, s=56)]),
 'f03': F('c_evans2', z=[1.0, 1.08]),
 'f04': H('c_murray', box=[180, 60, 1560, 860], z=[1.0, 1.06], cap='PHILIP MURRAY · STEEL WORKERS ORGANIZING COMMITTEE'),
 'f05': typ(['1937 · U.S. STEEL SIGNS', 'BETHLEHEM SAYS NO'], redLine=0, s=96, img='c_pc1935', dim=.86, tag=T['c_pc1935']),
 'f06': typ(['1941 · THE VOTE', 'THE UNION WINS'], redLine=0, s=110, img='c_evans', dim=.86, tag=T['c_evans']),
 'f07': F('c_evans', z=[1.2, 1.3], fx=.25),
 # ── 1943 ──
 'g02': H('c_poster', box=[650, 50, 620, 900], z=[1.0, 1.04]),
 'g03': F('c_henry41', z=[1.0, 1.06], fy=.35, items=[ST('27 SEPT 1941', at=.6, x=1500, y=200, s=56)]),
 'g04': dict(type='ships', mark=-.6, fill=4.0, img='c_bflaunch', tag='SHIPS: BETHLEHEM STEEL; NATIONAL MUSEUM OF INDUSTRIAL HISTORY'),
 'g05': F('c_welders43', z=[1.0, 1.08], items=[CT(283765, 'WORKED FOR THE COMPANY · 1943', at=.3, x=1360, y=860, s=110)]),
 'g06': pair(dict(img='c_women43', box=[200, 120, 640, 820], tag=T['c_women43']), dict(img='c_bfleave', box=[960, 180, 820, 700], at=-.55, tag=T['c_bfleave'])),
 'g07': F('c_sparrows40', z=[1.0, 1.1], grade='b'),
 'g08': F('c_bflaunch', z=[1.05, 1.15]),
 # ── 1972 ──
 'k02': F('c_mt', z=[1.0, 1.08], items=[ST('21 FLOORS', at=-.4, x=1560, y=200, s=64)]),
 'k03': dict(type='corners', lightAt=-.55, tag='MARTIN TOWER\'S PLAN, SIMPLIFIED · DIAGRAM'),
 'k04': F('c_bsky', z=[1.0, 1.08]),
 'k05': typ(['IMPORTS', 'MINI-MILLS'], redLine=1, s=130, img='c_bf19', dim=.86, tag=T['c_bf19']),
 'k06': F('c_bf18', z=[1.0, 1.08], grade='b'),
 'k07': dict(type='jobs', data=[dict(y=1943, v=283765, at=.2), dict(y=1980, v=90000, at=.6)], tag=''),
 'k08': F('c_bsky', z=[1.1, 1.2], fx=.4, items=[ST('"ALLENTOWN" · 1982', at=-.6, x=1500, y=200, s=56)]),
 # ── 1995 ──
 'm02': F('c_bf19', z=[1.0, 1.08], items=[ST('18 NOV 1995', at=.4, x=1520, y=200, s=70)]),
 'm03': H('c_lynch', box=[600, 50, 720, 920], z=[1.0, 1.06]),
 'm04': F('c_bf18', z=[1.05, 1.12]),
 'm05': mapus(routes=[dict(to='burns', at=-.75, dur=1.2, labels=['BURNS HARBOR, INDIANA', 'STILL MAKING STEEL'], al='right', lx=-24, ly=60, step=.8)], tag=''),
 'm06': F('c_lastbf', z=[1.0, 1.1]),
 # ── 2001 ──
 'n02': F('c_plant1911', z=[1.0, 1.06], items=[ST('15 OCT 2001 · BANKRUPT', at=.6, x=1380, y=200, s=56)]),
 'n03': dict(type='jobs', data=[dict(y=1943, v=283765, at=.05), dict(y=1980, v=90000, at=.25), dict(y=2002, v=13000, at=.6)], tag=''),
 'n04': dict(type='pension', gapAt=-.5, peopleAt=-.2, have=.45, tag='PENSION BENEFIT GUARANTY CORPORATION · DECEMBER 2002'),
 'n05': cont(),
 'n06': cont(items=[ST('2003 · RETIREE HEALTH CARE ENDS', at=.4, x=960, y=880, s=50)]),
 'n07': typ(['2003 · SOLD', '$1.5 BILLION'], redLine=0, s=120, img='c_plant1911', dim=.86, tag=T['c_plant1911']),
 'n08': beam(spot=960, r=360, z=[1.15, 1.22]),
 # ── 2009 ──
 'p02': F('c_bf18', z=[1.0, 1.06]),
 'p03': F('c_windcreek', z=[1.0, 1.08], items=[ST('22 MAY 2009', at=.5, x=1520, y=200, s=60), CT(743, 'MILLION DOLLARS', pre='$', at=-.45, x=520, y=820, s=110)]),
 'p04': pair(dict(img='c_machine', box=[160, 80, 640, 860], tag=T['c_machine']), dict(img='c_bf19', box=[930, 180, 860, 640], at=-.45, tag=T['c_bf19'])),
 'p05': F('c_night11', z=[1.0, 1.1]),
 'p06': dict(type='implode', start=-.55, per=.55, tag=MTD, frames=[f'c_mtd{i}' for i in range(5)], items=[ST('19 MAY 2019', at=-.3, x=1580, y=820, s=56)]),
 'p07': F('c_bsky', z=[1.0, 1.08], items=[CT(75781, 'PEOPLE · 2020 CENSUS', at=-.45, x=1460, y=760, s=100)]),
 # ── ten towns ──
 'r01': dict(type='roll', head='SEASON 1 · TEN TOWNS', tags=ROLLT, imgs=list(ROLLT)),
 **{f'r{i:02d}': cont() for i in range(2, 12)},
 'r12': dict(type='thanks', head='SEASON 1 · TEN TOWNS', tags={}),
 'r13': cont(), 'r14': cont(),
 # ── Season 2 ──
 's01': dict(type='yearcard', y=1877, img='c_rail1877', grade='a', dim=.4, tag=T['c_rail1877']),
 's02': dict(type='yearcard', y=1892, img='c_home92', grade='a', dim=.4, tag=T['c_home92']),
 's03': dict(type='yearcard', y=1937, img='c_sparrows40', grade='b', dim=.45, tag=T['c_sparrows40']),
 's04': dict(type='next'),
}
CARDS = {'y1741': dict(year=1741, place='Bethlehem, Pennsylvania', title='A town named on Christmas Eve', img='c_xmasbr', to='beth'),
         'y1893': dict(year=1893, place='Chicago', title='A wheel for the World\'s Fair', img='c_ferris2', to='chicago'),
         'y1908': dict(year=1908, place='New York', title='Schwab\'s bet', img='c_sky29', to='nyc'),
         'y1910': dict(year=1910, place='South Bethlehem', title='Sunday', img='c_pc1935', to='beth'),
         'y1937': dict(year=1937, place='San Francisco', title='Golden Gate', img='c_ggbcol', to='sf'),
         'y1941': dict(year=1941, place='Bethlehem', title='The union at last', img='c_evans', to='beth'),
         'y1943': dict(year=1943, place='Baltimore', title='The arsenal', img='c_henry41', to='baltimore'),
         'y1972': dict(year=1972, place='Bethlehem', title='The tower with extra corners', img='c_mt', to='beth'),
         'y1995': dict(year=1995, place='Bethlehem', title='The last cast', img='c_lastbf', to='beth'),
         'y2001': dict(year=2001, place='Bethlehem', title='The pension', img='c_evans2', to='beth'),
         'y2009': dict(year=2009, place='Bethlehem', title='Furnaces over a casino', img='c_night11', to='beth')}
CHIP = {k: [v['place'].split(',')[0].upper(), v['year']] for k, v in CARDS.items()}

def fix(d):   # from_/pass_ → from/pass (Python keywords)
    if isinstance(d, dict):
        for a, b in (('from_', 'from'), ('pass_', 'pass')):
            if a in d: d[b] = d.pop(a)
        for v in d.values(): fix(v)
    elif isinstance(d, list):
        for v in d: fix(v)
    return d
fix(S)

scenes, subs, voice, cues, lineT = [], [], [], [], {}
def add(sc, t0): sc = dict(sc); sc['t0'] = round(t0, 3); scenes.append(sc); return sc
def rel(v, vt, t0, d): return round(vt - t0 + (v if v >= 0 else -v * d), 3)
t = 0.6; prev_ch = None; title_t = None
for l in L:
    lid, ch = l['id'], l['chapter']
    d = DUR[lid]
    if ch != prev_ch and ch in CARDS:   # a new chapter: the stamp card carries its first line (the place and year)
        t += PRE_CARD; y = CARDS[ch]
        add(dict(type='stampcard', line=lid, tag=T[y['img']], **y), t); cues.append(dict(k='card', t=round(t + .55, 3)))
        vt = t + CARD_LEAD; voice.append(dict(id=lid, t=round(vt, 3), d=d)); lineT[lid] = round(vt, 3)
        t = max(vt + d + .9, t + 4.2); prev_ch = ch; continue
    if lid == 'r01': t += 2.5   # a short break between the story and the roll call
    if lid == 's01':   # Season 2: the finale's music stops, a beat of black, one new low note
        add(dict(type='type', lines=[]), t + .3); cues.append(dict(k='s2gap', t=round(t + .3, 3))); t += 3.0
    prev_ch = ch; vt = t
    if lid == 'h09':   # "This is Mill Town." — the title clip starts TAG_IN s before the line, as the logo appears
        t0 = round((vt + .2) * 30) / 30; title_t = t0; vt = t0 + TAG_IN; add(dict(type='title'), t0)
        voice.append(dict(id=lid, t=round(vt, 3), d=d)); cues.append(dict(k='title', t=t0)); lineT[lid] = round(vt, 3)
        t = t0 + TITLE + .3; continue
    sh = S.get(lid)
    if sh is None: raise SystemExit(f'no shot for {lid}')
    if sh.get('cont'):
        last = scenes[-1]
        for it in sh.get('items', []): it = dict(it); it['at'] = rel(it.get('at', .4), vt, last['t0'], d); last.setdefault('items', []).append(it)
        for k_, v_ in sh.get('set', {}).items(): last[k_] = rel(v_, vt, last['t0'], d)
    else:
        sc = copy.deepcopy(sh); sc['line'] = lid; sc['vd'] = d; sc['chip'] = CHIP.get(ch)
        add(sc, max(0.0, vt - .25))
    voice.append(dict(id=lid, t=round(vt, 3), d=d)); lineT[lid] = round(vt, 3)
    tot = sum(len(s) for s in l['subs']); a = vt
    for s in l['subs']:
        b = a + d * len(s) / tot; subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=s)); a = b
    t = vt + d + (QGAP if lid in QUIET else GAP)
    if lid == 'r11': t += 1.2   # Bethlehem's furnaces hold a moment before the thank-you
s2 = add(dict(type='s2'), t + .3); cues.append(dict(k='s2card', t=round(t + .3, 3))); t += 5.0
end = add(dict(type='end', img='c_night11'), t + .4); DURT = round(t + .4 + END, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
scenes[0]['t0'] = 0.0
CREDITS = ['What Happened to Bethlehem Steel? It\'s Still Holding Up America',
           'PHOTOGRAPHS · LIBRARY OF CONGRESS (WALKER EVANS, LEWIS HINE, FSA/OWI) · NATIONAL ARCHIVES · U.S. NAVY · MTA',
           'MICHAEL J. CUOZZO · W_LEMAY · ACROTERION · BRETTLEWIS88 · POLLYKANTER · PATRICK J. LYNCH · JACK FROM LEESPORT',
           'MIAMPIETRO · MR. EULER · MR. MATTÉ · BERNARD SPRAGG · BUCKYBALL7 · AND THE PHOTOGRAPHERS OF EPISODES 1–9',
           '(CC BY / CC BY-SA / CC0 / PUBLIC DOMAIN — FULL LIST IN THE DESCRIPTION)',
           'HISTORY · NATIONAL MUSEUM OF INDUSTRIAL HISTORY · PHMC MARKERS · PBGC · U.S. CENSUS · LEHIGH UNIVERSITY "BEYOND STEEL"',
           'MUSIC · ORIGINAL SCORE']
film = dict(dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=CREDITS, lineT=lineT)
json.dump(film, open(os.path.join(D, 'film.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for s in scenes:
    for it in s.get('items', []):
        if it.get('k') in ('stamp', 'count'):
            a = it.get('at', .4); cues.append(dict(k=it['k'], t=round(s['t0'] + (a if a >= 0 else -a * s.get('vd', s['t1'] - s['t0'])), 3)))
    if s['type'] in ('hero', 'pair', 'wall', 'page') and not s.get('noflash'): cues.append(dict(k='shutter', t=s['t0']))
json.dump(dict(dur=DURT, voice=voice, cues=sorted(cues, key=lambda c: c['t']), title=title_t, lineT=lineT,
               scenes=[dict(type=s['type'], t0=s['t0'], t1=s['t1'], line=s.get('line')) for s in scenes]),
          open(os.path.join(D, 'audio/cues.json'), 'w'), indent=0)
print(f'{len(scenes)} scenes, {DURT:.1f} s = {DURT / 60:.2f} min, title at {title_t} (frame {round(title_t * 30)})')
for s in scenes:
    if s['type'] == 'stampcard': print(f"{int(s['t0'] // 60)}:{int(s['t0'] % 60):02d} {s['year']} · {s['title']}")
