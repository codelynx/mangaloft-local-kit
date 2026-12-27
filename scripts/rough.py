#!/usr/bin/env python3
"""Build a page without words, to check that the story can be followed.

kit rough page.json rough-1.png

kit rough page.json rough-1.png collages

The optional last folder also gets each panel as one uncropped picture, ready for draw.py --from.

page.json (paths are relative to it):
{"direction": "rtl", "rows": [
  {"height": 1, "panels": [{"image": "p1.png", "focus": 0.35,
     "add": [{"image": "cat-cut.png", "x": 0.2, "bottom": 0.66, "height": 0.45, "flip": false}]}]},
  {"height": 1, "panels": [{"image": "p2.png"}, {"image": "p3.png"}]}]}

Panels are in READING order. focus: 0 keeps the top of the picture, 1 the bottom.
add: x, bottom and height are fractions of the panel's picture, before it is cropped.
"""
import json, pathlib, sys
from PIL import Image, ImageDraw, ImageOps
from _page import H, W, layout

if len(sys.argv) not in (3, 4):
    sys.exit(__doc__)
source, target = map(pathlib.Path, sys.argv[1:3])
collages = pathlib.Path(sys.argv[3]) if len(sys.argv) == 4 else None
if target.exists():
    sys.exit(f"{target} exists. Choose another name.")
if collages:
    collages.mkdir(parents=True, exist_ok=True)
    if any(collages.iterdir()):
        sys.exit(f"{collages} isn't empty. Choose another folder.")
page = json.loads(source.read_text())
sheet = Image.new("RGB", (W, H), "white")
pen = ImageDraw.Draw(sheet)
for number, panel, (x, y, w, h) in layout(page):
    art = Image.open(source.parent / panel["image"]).convert("RGBA")
    for extra in panel.get("add", []):
        figure = Image.open(source.parent / extra["image"]).convert("RGBA")
        if extra.get("flip"):
            figure = ImageOps.mirror(figure)
        tall = round(art.height * extra["height"])
        figure = figure.resize((round(figure.width * tall / figure.height), tall), Image.LANCZOS)
        layer = Image.new("RGBA", art.size)
        layer.paste(figure, (round(art.width * extra["x"] - figure.width / 2), round(art.height * extra["bottom"] - tall)))
        art.alpha_composite(layer)
    if collages:
        art.convert("RGB").save(collages / f"panel-{number}.png")
    sheet.paste(ImageOps.fit(art.convert("RGB"), (w, h), Image.LANCZOS, centering=(0.5, panel.get("focus", 0.5))), (x, y))
    pen.rectangle((x, y, x + w, y + h), outline="black", width=7)
target.parent.mkdir(parents=True, exist_ok=True)
sheet.save(target)
print(target)
