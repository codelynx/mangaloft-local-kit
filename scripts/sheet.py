#!/usr/bin/env python3
"""Make a character sheet: the standing views side by side, the feelings beside them, and one line about who this is.

kit sheet characters.json 1-characters/girl-sheet-1.png Girl     one character
kit sheet characters.json 1-characters/everybody-1.png           everybody, one below the other

characters.json (paths are relative to it):
[{"name": "Girl", "who": "sprinter: quick, blunt, hates asking for help",
  "words": "the fixed words for every prompt; not shown",
  "pictures": [{"image": "1-characters/girl-body-202.png", "label": "front"},
               {"image": "1-characters/girl-side-202.png", "label": "side"},
               {"image": "1-characters/girl-moved-202.png", "label": "moved"}]}]

The first picture and all tall ones are standing views, drawn at one height; the others are feelings.

"colors": {"kimono": "#c0392b"} is optional and adds color samples, useful on a page in color.
"""
import json, pathlib, sys
from PIL import Image, ImageDraw, ImageOps
from _page import font

if len(sys.argv) not in (3, 4) or sys.argv[1].startswith("-"):
    sys.exit(__doc__)
source, target = map(pathlib.Path, sys.argv[1:3])
if target.exists():
    sys.exit(f"{target} exists. Choose another name.")
people = json.loads(source.read_text())
if len(sys.argv) == 4:
    names = [person["name"] for person in people]
    people = [person for person in people if person["name"] == sys.argv[3]]
    if not people:
        sys.exit(f"'{sys.argv[3]}' isn't in {source}. There: {', '.join(names)}")
GAP, HEAD, NOTE, TALL = 40, 130, 50, 1100


def standing(picture):
    """At full height, without most of the empty white at the sides."""
    picture = ImageOps.contain(picture, (TALL, TALL), Image.LANCZOS)
    inked = picture.convert("L").point(lambda v: 255 if v < 225 else 0).getbbox()
    if inked:
        picture = picture.crop((max(0, inked[0] - 40), 0, min(picture.width, inked[2] + 40), picture.height))
    return picture


def one(person):
    if not person["pictures"]:
        sys.exit(f"{person['name']} has no pictures yet.")
    large, faces = [], []
    for i, p in enumerate(person["pictures"]):
        art = ImageOps.exif_transpose(Image.open(source.parent / p["image"])).convert("RGB")
        if i == 0 or art.height > art.width * 1.2:
            large.append((standing(art), p.get("label", "")))
        else:
            faces.append((art, p.get("label", "")))
    small, across = (TALL - NOTE - 10) // 2, 2 if len(faces) <= 4 else 3
    down, beside = -(-len(faces) // across), min(across, len(faces))
    height = max(TALL, down * (small + NOTE + 10) - NOTE - 10)
    wide = GAP + sum(art.width + GAP for art, _ in large)
    sheet = Image.new("RGB", (max(1500, wide + beside * (small + GAP)), HEAD + height + NOTE + GAP), "white")
    pen = ImageDraw.Draw(sheet)

    def show(picture, label, x, y, w, h):
        sheet.paste(picture, (x + (w - picture.width) // 2, y + (h - picture.height) // 2))
        pen.text((x + w / 2, y + h + 8), label, font=font(30), fill="black", anchor="ma")

    pen.text((GAP, 90), person["name"], font=font(56), fill="black", anchor="ls")
    x = GAP + pen.textlength(person["name"], font=font(56)) + 30
    who, size = person.get("who", ""), 30
    while size > 16 and pen.textlength(who, font=font(size)) > sheet.width - GAP - x:
        size -= 1
    pen.text((x, 90), who, font=font(size), fill="#555555", anchor="ls")
    x = sheet.width - GAP
    for label, color in reversed(list(person.get("colors", {}).items())):
        x -= pen.textlength(label, font=font(26))
        pen.text((x, 26), label, font=font(26), fill="black", anchor="lm")
        pen.rectangle((x - 46, 8, x - 10, 44), fill=color, outline="#888888", width=2)
        x -= 80
    x = GAP
    for art, label in large:
        show(art, label, x, HEAD, art.width, TALL)
        x += art.width + GAP
    for i, (art, label) in enumerate(faces):
        show(ImageOps.contain(art, (small, small), Image.LANCZOS), label,
             wide + i % across * (small + GAP), HEAD + i // across * (small + NOTE + 10), small, small)
    return sheet


sheets = [one(person) for person in people]
page = Image.new("RGB", (max(s.width for s in sheets), sum(s.height for s in sheets)), "white")
y = 0
for sheet in sheets:
    page.paste(sheet, (0, y))
    y += sheet.height
target.parent.mkdir(parents=True, exist_ok=True)
page.save(target)
print(target)
