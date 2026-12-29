#!/usr/bin/env python3
"""Crop a picture to its panel's shape and save it as a JPEG small enough for MangaLoft (700 KB).

kit crop 3-panels/p1-505.png 4-page/panel-1.jpg --shape 425.2 177.5
kit crop 3-panels/p4-505.png 4-page/panel-4.jpg --shape 425.2 116.8 --focus 0.5 0.2

--shape is the panel's width and height, as MangaLoft's describe_page reports them.
--focus says what to keep: 0 0 is the top left of the picture, 1 1 the bottom right.
"""
import argparse, io, pathlib, sys
from PIL import Image, ImageOps

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("picture")
p.add_argument("target")
p.add_argument("--shape", type=float, nargs=2, required=True, metavar=("WIDTH", "HEIGHT"))
p.add_argument("--focus", type=float, nargs=2, default=(0.5, 0.5), metavar=("X", "Y"))
a = p.parse_args()
target = pathlib.Path(a.target)
if target.suffix.lower() not in (".jpg", ".jpeg"):
    sys.exit("The target's name must end in .jpg")
if target.exists():
    sys.exit(f"{target} exists. Choose another name.")
im, ratio = Image.open(a.picture).convert("RGB"), a.shape[0] / a.shape[1]
w, h = im.size
size = (w, round(w / ratio)) if w / ratio <= h else (round(h * ratio), h)
im = ImageOps.fit(im, size, Image.LANCZOS, centering=a.focus)
for quality in (95, 92, 88, 84, 80, 70, 60):
    data = io.BytesIO()
    im.save(data, "JPEG", quality=quality)
    if data.tell() < 690_000:
        break
else:
    sys.exit("Still over 700 KB. Make the picture smaller first.")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(data.getvalue())
print(target, im.size, f"{data.tell() // 1000} KB")
