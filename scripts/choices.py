#!/usr/bin/env python3
"""Put pictures side by side with letters, so the person can answer "C".

kit choices 1-characters/girl-choices-1.png 1-characters/girl-a-202.png 1-characters/girl-b-202.png ...

Costumes for one actor, with the picture from the audition first and without a letter:

kit choices 1-characters/baker-costumes-1.png --actor 1-characters/actor-a-202.png 1-characters/baker-v1-202.png ...
"""
import argparse, pathlib, sys
from PIL import Image, ImageDraw, ImageOps
from _page import font

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("target", type=pathlib.Path)
p.add_argument("files", type=pathlib.Path, nargs="+")
p.add_argument("--actor", type=pathlib.Path, help="the picture the others were made from")
a = p.parse_args()
target, files = a.target, a.files
letters = [chr(65 + i) for i in range(len(files))]
if len(files) > 26:
    sys.exit("At most 26 pictures.")
if a.actor:
    files, letters = [a.actor, *files], ["actor", *letters]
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
    pen.text((x + CELL / 2, y + HEAD / 2 - 6), letters[i], font=font(44), fill="black", anchor="mm")
    art = ImageOps.contain(art, (CELL, tall), Image.LANCZOS)
    sheet.paste(art, (x + (CELL - art.width) // 2, y + HEAD))
target.parent.mkdir(parents=True, exist_ok=True)
sheet.save(target)
print(target)
for i, file in enumerate(files):
    print(f"{letters[i]}  {file}")
