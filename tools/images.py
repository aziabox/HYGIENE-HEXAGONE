#!/usr/bin/env python3
"""Génère les déclinaisons AVIF/WebP de src/media vers public/images et le manifeste src/content/images.json."""
import json, os, concurrent.futures as cf
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = ROOT + '/src/media', ROOT + '/public/images'
CAT = ROOT + '/src/content/images.json'
WIDTHS = [400, 800, 1200, 1600]

def one(item):
    name, meta = item
    im = Image.open(f"{SRC}/{meta['file']}")
    im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') and name.startswith('logo') else 'RGB')
    w, h = im.size
    ws = [x for x in WIDTHS if x < w] + ([w] if w < WIDTHS[-1] else [WIDTHS[-1]])
    for x in ws:
        r = im if x == w else im.resize((x, round(h * x / w)), Image.LANCZOS)
        for ext, q in (('avif', 55), ('webp', 76)):
            p = f'{OUT}/{name}-{x}.{ext}'
            if not os.path.exists(p):
                r.save(p, quality=q, **({'speed': 7} if ext == 'avif' else {'method': 4}))
    # image de partage 1200x630 (JPEG, compatible avec tous les réseaux)
    if not name.startswith('logo'):
        p = f'{OUT}/{name}-og.jpg'
        if not os.path.exists(p):
            t = 1200 / 630
            box = (0, (h - w / t) / 2, w, (h + w / t) / 2) if w / h < t else ((w - h * t) / 2, 0, (w + h * t) / 2, h)
            im.crop(tuple(map(round, box))).resize((1200, 630), Image.LANCZOS).save(p, quality=78, optimize=True, progressive=True)
    return name, dict(meta, w=w, h=h, widths=ws)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    cat = json.load(open(CAT, encoding='utf8'))
    with cf.ProcessPoolExecutor() as ex:
        res = dict(ex.map(one, cat.items()))
    json.dump(res, open(CAT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(len(res), 'images')
