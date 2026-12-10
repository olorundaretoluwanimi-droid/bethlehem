#!/usr/bin/env python3
"""raw/ → assets/: stills as sRGB JPEG (long side ≤ 2400), a few crops (NARA record cards → photo only), the ten roll-call pictures
from Episodes 1–9 (raw/roll/<episode>__<name>.jpg → roll_<episode>), the Mill Town logo; then assets/sizes.json and clips.json."""
import os, glob, json
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D); A = 'assets'; os.makedirs(A, exist_ok=True)
CROP = {'c_gun18': (467, 32, 1850, 1135), 'c_armor18': (503, 0, 1910, 1173)}
AUTO = {'c_evans', 'c_evans2', 'c_sky29', 'c_home92', 'c_penn81b', 'c_women43', 'c_ggb34'}
def save(src, name, maxs=2400):
    im = Image.open(src)
    if im.mode in ('RGBA', 'LA', 'P'): im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (21, 17, 13, 255)); bg.alpha_composite(im); im = bg
    im = im.convert('RGB')
    if name in CROP: im = im.crop(CROP[name])
    if name in AUTO: im = ImageOps.autocontrast(im, cutoff=.5)
    if max(im.size) > maxs: im.thumbnail((maxs, maxs), Image.LANCZOS)
    im.save(f'{A}/{name}.jpg', quality=88)
for f in glob.glob('raw/c_*.jpg'): save(f, os.path.basename(f)[:-4])
for f in glob.glob('raw/roll/*.jpg'): save(f, 'roll_' + os.path.basename(f).split('__')[0])
im = Image.open('title/brand/' + [n for n in os.listdir('title/brand') if 'logo' in n.lower() and n.endswith('.png')][0]); im.save(f'{A}/ml_logo.png')
sizes = {}
for f in glob.glob(f'{A}/*.jpg') + glob.glob(f'{A}/*.png'):
    with Image.open(f) as im: sizes[os.path.basename(f)[:-4]] = list(im.size)
json.dump(sizes, open(f'{A}/sizes.json', 'w'), indent=0); json.dump({}, open(f'{A}/clips.json', 'w')); print(len(sizes), 'stills')
