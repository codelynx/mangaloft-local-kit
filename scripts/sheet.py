#!/usr/bin/env python3
"""Put a character on one sheet: the chosen face, the other expressions, the colors and the fixed words.

kit sheet characters.json 1-characters/sheet-1.png

characters.json (paths are relative to it). The first picture is shown large:
[{"name": "Girl", "words": "1girl, solo, ...", "marks": ["red kimono", "black ponytail"],
  "colors": {"kimono": "#c0392b", "hair": "#222222"},
  "pictures": [{"image": "1-characters/smile-202.png", "label": "happy"}]}]
"""
import json, pathlib, sys
from PIL import Image, ImageDraw, ImageOps
from _page import font, wrap

if len(sys.argv) != 3:
    sys.exit(__doc__)
source, target = map(pathlib.Path, sys.argv[1:])
if target.exists():
    sys.exit(f"{target} exists. Choose another name.")
people = json.loads(source.read_text())
W, TALL, GAP = 1900, 900, 30
sheet = Image.new("RGB", (W, len(people) * TALL + GAP), "white")
pen = ImageDraw.Draw(sheet)
for n, person in enumerate(people):
    top = n * TALL + GAP
    pictures = person["pictures"]
    if not pictures:
        sys.exit(f"{person['name']} has no pictures yet.")

    def show(picture, x, y, size):
        art = ImageOps.contain(Image.open(source.parent / picture["image"]).convert("RGB"), (size, size), Image.LANCZOS)
        sheet.paste(art, (x + (size - art.width) // 2, y + (size - art.height) // 2))
        pen.rectangle((x, y, x + size, y + size), outline="#bbbbbb", width=2)
        pen.text((x + size / 2, y + size + 8), picture.get("label", ""), font=font(26), fill="black", anchor="ma")

    pen.text((GAP, top), person["name"], font=font(44), fill="black")
    show(pictures[0], GAP, top + 70, 620)
    for i, picture in enumerate(pictures[1:7]):
        show(picture, 690 + i % 3 * 295, top + 70 + i // 3 * 345, 280)
    x, y = 1590, top + 70
    for label, color in person.get("colors", {}).items():
        pen.rectangle((x, y, x + 60, y + 60), fill=color, outline="#888888", width=2)
        pen.text((x + 76, y + 30), label, font=font(26), fill="black", anchor="lm")
        y += 76
    for mark in person.get("marks", []):
        for i, line in enumerate(wrap(pen, mark, font(26), W - x - GAP - 24)):
            pen.text((x, y + 8), ("・" if i == 0 else "　") + line, font=font(26), fill="black")
            y += 36
    for i, line in enumerate(wrap(pen, person["words"], font(24), W - 2 * GAP)[:2]):
        pen.text((GAP, top + 768 + i * 34), line, font=font(24), fill="#555555")
target.parent.mkdir(parents=True, exist_ok=True)
sheet.save(target)
print(target)
