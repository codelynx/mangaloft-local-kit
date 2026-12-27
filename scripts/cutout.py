#!/usr/bin/env python3
# /// script
# dependencies = ["pillow", "numpy", "scipy"]
# ///
"""Cut one character out of a plain white background, and optionally recolor its dark parts.

uv run scripts/cutout.py cat.png cat-cut.png
uv run scripts/cutout.py cat.png cat-pink.png --recolor "#cd588c" "#ffc8de"

--recolor takes the shadow color and the light color. Use it when the SAME character must change color.
"""
import argparse, pathlib, sys
import numpy as np
from PIL import Image, ImageColor, ImageFilter
from scipy import ndimage as nd

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("source")
p.add_argument("target")
p.add_argument("--recolor", nargs=2, metavar=("SHADOW", "LIGHT"))
p.add_argument("--keep-shadow", action="store_true", help="keep the soft gray shadow under the feet")
a = p.parse_args()
if pathlib.Path(a.target).exists():
    sys.exit(f"{a.target} exists. Choose another name.")
im = Image.open(a.source).convert("RGB")
px = np.array(im).astype(int)
high, low = px.max(2), px.min(2)
near = (low > 232) & (high - low < 16)
if not a.keep_shadow:
    rows = np.arange(px.shape[0])[:, None] > px.shape[0] * 0.8
    near |= (low > 120) & (px[..., 2] >= px[..., 0]) & (high - low < 90) & rows
label, count = nd.label(near)
size = np.bincount(label.ravel())
size[0] = 0
edge = set(np.unique(np.r_[label[0], label[-1], label[:, 0], label[:, -1]])) - {0}
if not edge:
    sys.exit("The background isn't plain white. Draw it again with 'simple background, white background'.")
back = np.isin(label, list(edge | {i for i in range(1, count + 1) if size[i] > 400}))
figure = ~nd.binary_dilation(back)
parts, _ = nd.label(figure)
size = np.bincount(parts.ravel())
size[0] = 0
figure = parts == size.argmax()
if a.recolor:
    shadow, light = (np.array(ImageColor.getrgb(c), float) for c in a.recolor)
    dark = (high < 118) & (high - low < 60)
    mask = np.array(Image.fromarray((dark * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1))) / 255
    tone = np.clip(px.mean(2) / 255 * 1.9, 0, 1)[..., None]
    mixed = px * (1 - mask[..., None]) + (shadow * (1 - tone) + light * tone) * mask[..., None]
    im = Image.fromarray(mixed.clip(0, 255).astype("uint8"))
im.putalpha(Image.fromarray((figure * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8)))
pathlib.Path(a.target).parent.mkdir(parents=True, exist_ok=True)
im.crop(im.getchannel("A").getbbox()).save(a.target)
print(a.target)
