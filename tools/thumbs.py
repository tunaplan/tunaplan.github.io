#!/usr/bin/env python3
"""보관 격자 · 도면용 작은 그림 만들기: archive/pub-*.jpg → archive/t/pub-*.jpg (긴 변 480px)
쓰는 법: python3 tools/thumbs.py   (이미 있는 것은 건너뛴다)"""
import pathlib
from PIL import Image, ImageOps
root = pathlib.Path(__file__).resolve().parent.parent / 'archive'
(root / 't').mkdir(exist_ok=True); n = 0
for f in sorted(root.glob('pub-*.jpg')):
    o = root / 't' / f.name
    if o.exists() and o.stat().st_mtime >= f.stat().st_mtime: continue
    im = ImageOps.exif_transpose(Image.open(f)).convert('RGB'); im.thumbnail((480, 480), Image.LANCZOS)
    im.save(o, 'JPEG', quality=74, progressive=True); n += 1
print('작은 그림', n, '장 새로 만듦')
