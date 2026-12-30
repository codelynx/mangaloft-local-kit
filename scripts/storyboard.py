#!/usr/bin/env python3
"""Sketch the storyboard with the image model: a whole page of rough pencil panels, with the words in the notes beside it.

kit storyboard storyboard.json 2-storyboard/storyboard-1.png

Compare versions, or see a story's pages together, side by side in reading order:

kit storyboard a.json b.json 2-storyboard/compare-1.png

A new panel takes about a minute. Panels that didn't change are reused, so new words, resizing a little or changing the
order takes a second. Sketches are kept in the folder "sketches" beside the page.

storyboard.json: "direction" is ltr or rtl. Rows and panels are in READING order; templates/project has an example.
rows      height: how tall the row is beside the others; a panel's width: how wide it is beside its neighbors
draw      the panel's prompt: who, how close, the pose, the feeling, the place. No colors or style
seed      another number gives another sketch of the same panel
happens   one line about what the reader sees, shown beside the page
sketch    a picture to use as this panel's sketch instead of drawing one, such as a sketch you corrected. The path is
          relative to this file; "draw" isn't needed then
say       text, and by: who says it. Shown in the notes; the balloons come later, in MangaLoft
sound     text

A hidden guide, never shown, puts people and things in their places. Sizes and places are fractions of the panel:
cast      kind: person or animal; color; for a person hair; for an animal ears: pointed, long or round
who       x: the middle; bottom and height: 1 is the whole panel, more is a close-up; look: left, right, front, up, back
          feeling: calm, happy, sad, angry, surprised, smug, full
things    shape: circle, box or none; name; x, y, size, wide, color; bite: true takes a bite out
back      the background color: dark for night, light for day
strength  how freely the model leaves the guide: 0.8 follows it closely, 1 ignores it. The default is in model.json.
          The guide can only stand or sit up. For a pose such as lying down, leave the person out or use 1
"""
import argparse, hashlib, json, pathlib, subprocess, sys
from PIL import Image, ImageOps
from _board import draw_page, picture, side_by_side
from _model import chosen
from _page import layout

HERE = pathlib.Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("files", type=pathlib.Path, nargs="+", metavar="FILE", help="one or more storyboards, then the page to make")
p.add_argument("--model", help="a folder name in models/; without it, the one chosen with `kit use`")
p.add_argument("--server", default="http://127.0.0.1:8188", help="ComfyUI's address")
a = p.parse_args()
*sources, target = a.files
if not sources or target.suffix == ".json":
    sys.exit("Give a storyboard, then the name of the page to make.")
if target.exists():
    sys.exit(f"{target} exists. Choose another name.")
a.model = chosen(a.model)
model = json.loads((HERE.parent / "models" / a.model / "model.json").read_text())
if "sketch" not in model:
    sys.exit(f"{a.model} has no sketch settings in its model.json.")
style, sizes = model["sketch"], list(model["sizes"].values())
pages = [json.loads(s.read_text()) for s in sources]
for source, page in zip(sources, pages):
    if page.get("direction") not in ("ltr", "rtl"):
        sys.exit(f'{source}: set "direction" to "ltr" (left to right) or "rtl" (right to left).')
if len({page["direction"] for page in pages}) > 1:
    sys.exit("These pages read in different directions.")
for source, page in zip(sources, pages):
    for number, panel, _ in layout(page):
        if panel.get("sketch"):
            panel["sketch"] = source.parent / panel["sketch"]
            if not panel["sketch"].is_file():
                sys.exit(f"Panel {number} of {source}: {panel['sketch']} isn't there.")
        elif not panel.get("draw"):
            sys.exit(f'Panel {number} of {source} has no "draw".')
        if not 0 < panel.get("strength", style["strength"]) <= 1:
            sys.exit(f"Panel {number} of {source}: strength must be more than 0 and at most 1.")

folder = target.parent / "sketches"
folder.mkdir(parents=True, exist_ok=True)
used = []


def sketch(page, number, panel, w, h):
    if panel.get("sketch"):
        used.append((number, panel["sketch"]))
        return ImageOps.grayscale(Image.open(panel["sketch"]))
    size = min(sizes, key=lambda s: abs(s[0] / s[1] - w / h))
    guide = ImageOps.grayscale(ImageOps.fit(picture(panel, page["cast"], w, h), size))
    strength, seed = panel.get("strength", style["strength"]), panel.get("seed", 202)
    # Words and small changes of size aren't in the recipe, so they never cost a new sketch.
    shapes = [panel.get(k) for k in ("back", "who", "things")] + [page["cast"]] if strength < 1 else []
    recipe = json.dumps([panel["draw"], strength, size, a.model, style, shapes])
    name = f"p{number}-{hashlib.sha256(recipe.encode()).hexdigest()[:6]}"
    # The same panel under another number is still the same sketch.
    if ready := sorted(folder.glob(f"p*-{name.split('-')[1]}-{seed}.png")):
        used.append((number, ready[0]))
        return ImageOps.grayscale(Image.open(ready[0]))
    hidden = folder / f"{name}.guide.png"
    guide.save(hidden)
    done = subprocess.run([sys.executable, HERE / "draw.py", "--model", a.model, "--server", a.server, "--from", hidden,
                           "--strength", str(strength), "--steps", str(style["steps"]), "--out", folder, "--name", name,
                           "--prompt", panel["draw"] + style["add"], "--avoid", style["avoid"], "--seeds", str(seed)])
    hidden.unlink()
    if done.returncode:
        sys.exit(done.returncode)
    used.append((number, folder / f"{name}-{seed}.png"))
    return ImageOps.grayscale(Image.open(folder / f"{name}-{seed}.png"))


art = [[sketch(page, number, panel, w, h) for number, panel, (_, _, w, h) in layout(page)] for page in pages]
(draw_page(pages[0], art[0]) if len(pages) == 1 else side_by_side(pages, art)).save(target)
print(target)
for number, file in used:
    print(f"panel {number}: {file}")
