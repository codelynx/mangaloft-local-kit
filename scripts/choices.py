#!/usr/bin/env python3
"""Put pictures side by side with letters, so the person can answer "C".

kit choices 2-characters/girl-choices-1.png 2-characters/girl-a-202.png 2-characters/girl-b-202.png ...
"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageOps
from _page import font

if len(sys.argv) < 4 or sys.argv[1].startswith("-") or len(sys.argv) > 28:
    sys.exit(__doc__)
target, *files = map(pathlib.Path, sys.argv[1:])
if target.exists():
    sys.exit(f"{target} exists. Choose another name.")
for file in files:
    if not file.is_file():
        sys.exit(f"{file} isn't there.")
arts = [Image.open(file).convert("RGB") for file in files]
CELL, HEAD, GAP = 600, 64, 24
across = 2 if len(arts) in (2, 4) else 3
tall = round(CELL * max(art.height / art.width for art in arts))
down = -(-len(arts) // across)
sheet = Image.new("RGB", (across * (CELL + GAP) + GAP, down * (tall + HEAD + GAP) + GAP), "white")
pen = ImageDraw.Draw(sheet)
for i, art in enumerate(arts):
    x, y = GAP + i % across * (CELL + GAP), GAP + i // across * (tall + HEAD + GAP)
    pen.text((x + CELL / 2, y + HEAD / 2 - 6), chr(65 + i), font=font(44), fill="black", anchor="mm")
    art = ImageOps.contain(art, (CELL, tall), Image.LANCZOS)
    sheet.paste(art, (x + (CELL - art.width) // 2, y + HEAD))
target.parent.mkdir(parents=True, exist_ok=True)
sheet.save(target)
print(target)
for i, file in enumerate(files):
    print(f"{chr(65 + i)}  {file}")
