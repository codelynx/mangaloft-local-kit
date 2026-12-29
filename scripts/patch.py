#!/usr/bin/env python3
"""Put single spots back from another picture of the same size, with a soft edge.

kit patch 3-panels/p2-505.png 3-panels/collages/panel-2.png 3-panels/p2-fixed.png --spot 350 520 100 85

--spot is the middle (x, y) and the reach to each side (x, y), in pixels. Repeat it for more spots.
"""
import argparse, pathlib, sys
from PIL import Image, ImageDraw, ImageFilter

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("picture", help="the picture to repair")
p.add_argument("source", help="the picture that has the right spot")
p.add_argument("target")
p.add_argument("--spot", type=int, nargs=4, action="append", required=True, metavar=("X", "Y", "RX", "RY"))
p.add_argument("--soft", type=float, default=12, help="how soft the edge is, in pixels")
a = p.parse_args()
if pathlib.Path(a.target).exists():
    sys.exit(f"{a.target} exists. Choose another name.")
picture, source = (Image.open(f).convert("RGB") for f in (a.picture, a.source))
if picture.size != source.size:
    sys.exit(f"The pictures have different sizes: {picture.size} and {source.size}.")
mask = Image.new("L", picture.size)
for x, y, rx, ry in a.spot:
    ImageDraw.Draw(mask).ellipse((x - rx, y - ry, x + rx, y + ry), fill=255)
picture.paste(source, (0, 0), mask.filter(ImageFilter.GaussianBlur(a.soft)))
pathlib.Path(a.target).parent.mkdir(parents=True, exist_ok=True)
picture.save(a.target)
print(a.target)
