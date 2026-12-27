#!/usr/bin/env python3
"""Cut one character out of a plain white background, and optionally recolor its dark parts.

kit cutout cat.png cat-cut.png
kit cutout cat.png cat-pink.png --recolor "#cd588c" "#ffc8de"

kit cutout letters.png letters-cut.png --green --rim 8
kit cutout white-rabbit.png rabbit-cut.png --plain

--green is for a strong, plain green background, also inside letters.
--plain is for a plain background of any color, such as a white rabbit on pale green. White inside stays.
--rim adds a white edge this many pixels wide.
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
p.add_argument("--green", action="store_true", help="the background is plain green instead of white")
p.add_argument("--plain", action="store_true", help="the background is one plain color; find it by itself")
p.add_argument("--rim", type=int, default=0, metavar="PIXELS", help="add a white edge")
a = p.parse_args()
if a.green + a.plain + bool(a.recolor) > 1:
    p.error("use only one of --green, --plain and --recolor")


def finish(im):
    if a.rim:
        pad = a.rim + 4
        px = np.pad(np.array(im).astype(float), ((pad, pad), (pad, pad), (0, 0)))
        alpha = px[..., 3] / 255
        both = np.maximum(alpha, np.clip(a.rim + 0.5 - nd.distance_transform_edt(alpha < 0.5), 0, 1))
        color = (px[..., :3] * alpha[..., None] + 255 * (both - alpha)[..., None]) / np.maximum(both, 0.01)[..., None]
        im = Image.fromarray(np.dstack([color, both * 255]).clip(0, 255).astype("uint8"))
    pathlib.Path(a.target).parent.mkdir(parents=True, exist_ok=True)
    im.crop(im.getchannel("A").point(lambda v: 255 * (v > (12 if a.green else 0))).getbbox()).save(a.target)
    print(a.target)


def cut_plain(im):
    px = np.array(im).astype(float)
    border = np.concatenate([px[:8].reshape(-1, 3), px[-8:].reshape(-1, 3), px[:, :8].reshape(-1, 3), px[:, -8:].reshape(-1, 3)])
    back = np.median(border, axis=0)
    if (np.abs(border - back).max(1) < 40).mean() < 0.9:
        sys.exit("The background isn't one plain color. Draw it again with 'simple background, (green background:1.3)'.")
    parts, _ = nd.label(np.abs(px - back).max(2) < 26)
    edge = set(np.unique(np.r_[parts[0], parts[-1], parts[:, 0], parts[:, -1]])) - {0}
    figure = ~nd.binary_dilation(np.isin(parts, list(edge)), iterations=2)
    parts, _ = nd.label(nd.binary_opening(figure, iterations=2))
    size = np.bincount(parts.ravel())
    size[0] = 0
    if not size.any():
        sys.exit("Nothing found in front of the background.")
    figure &= nd.binary_dilation(parts == size.argmax(), iterations=3)
    im = im.copy()
    im.putalpha(Image.fromarray((figure * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8)))
    return im


def cut_green(im):
    px = np.array(im).astype(float)
    back = np.median(np.concatenate([px[:8].reshape(-1, 3), px[-8:].reshape(-1, 3)]), axis=0)
    full = back[1] - max(back[0], back[2])
    if full < 60:
        sys.exit("The background isn't plain green.")
    green = px[..., 1] - np.maximum(px[..., 0], px[..., 2])
    alpha = 1 - np.clip((green / full - 0.08) / 0.72, 0, 1)
    parts, _ = nd.label(alpha > 0.3)
    size = np.bincount(parts.ravel())
    size[0] = 0
    alpha *= nd.binary_dilation(np.isin(parts, np.nonzero(size > 300)[0]), iterations=3)
    if not alpha.any():
        sys.exit("Nothing but green in this picture.")
    color = (px - back * (1 - alpha[..., None])) / np.maximum(alpha, 0.05)[..., None]
    color[..., 1] = np.minimum(color[..., 1], np.maximum(color[..., 0], color[..., 2]) * 1.02)
    return Image.fromarray(np.dstack([color, alpha * 255]).clip(0, 255).astype("uint8"))


if pathlib.Path(a.target).exists():
    sys.exit(f"{a.target} exists. Choose another name.")
im = Image.open(a.source).convert("RGB")
if a.green or a.plain:
    finish(cut_green(im) if a.green else cut_plain(im))
    sys.exit()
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
finish(im)
