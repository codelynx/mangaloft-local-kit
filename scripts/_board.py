"""Used by storyboard.py: the hidden shapes that guide the model, the words on top, and the page."""
import sys
from PIL import Image, ImageDraw, ImageOps
from _page import H, MARGIN, W, font, layout, upright, wrap

FEELINGS = ("calm", "happy", "sad", "angry", "surprised", "smug", "full")


def known(value, choices, what):
    if value not in choices:
        sys.exit(f"Unknown {what} '{value}'. Use: {', '.join(choices)}")
    return value


def face(pen, x, y, r, look, feeling, ink):
    """Eyes, brows and mouth in a head with its middle at x, y."""
    if look == "back":
        return
    x += {"left": -0.32, "right": 0.32}.get(look, 0) * r
    y += (-0.3 if look == "up" else 0.08) * r
    line, eye = max(2, round(r * 0.07)), r * (0.17 if feeling == "surprised" else 0.1)
    for side in (-1, 1):
        ex = x + side * r * 0.36
        if feeling in ("happy", "full"):
            pen.arc((ex - eye * 1.6, y - eye, ex + eye * 1.6, y + eye * 2.2), 180, 360, fill=ink, width=line)
        elif feeling == "smug":
            pen.line((ex - eye * 1.7, y, ex + eye * 1.7, y), fill=ink, width=line)
        else:
            pen.ellipse((ex - eye, y - eye, ex + eye, y + eye), fill=ink)
        if feeling != "calm":
            lift = r * (0.42 if feeling == "surprised" else 0.3)
            tilt = {"angry": 1, "sad": -1}.get(feeling, 0) * r * 0.1
            inner, outer = ex - side * r * 0.16, ex + side * r * 0.16
            pen.line((inner, y - lift + tilt, outer, y - lift - tilt), fill=ink, width=line)
    my, wide = y + r * 0.42, r * 0.24
    if feeling in ("happy", "smug"):
        pen.arc((x - wide, my - wide, x + wide, my + wide * 0.8), 10, 170, fill=ink, width=line)
    elif feeling in ("sad", "angry"):
        pen.arc((x - wide, my, x + wide, my + wide * 1.6), 190, 350, fill=ink, width=line)
    elif feeling == "surprised":
        pen.ellipse((x - wide * 0.7, my - wide * 0.6, x + wide * 0.7, my + wide), outline=ink, width=line)
    else:
        pen.line((x - wide * 0.6, my, x + wide * 0.6, my), fill=ink, width=line)


def figure(pen, w, h, who, cast):
    """Draw one person or animal; returns the middle and the size of the head."""
    if who["name"] not in cast:
        sys.exit(f"'{who['name']}' isn't in the cast.")
    one = cast[who["name"]]
    look = known(who.get("look", "front"), ("left", "right", "front", "up", "back"), "look")
    feeling = known(who.get("feeling", "calm"), FEELINGS, "feeling")
    x, bottom, tall = who["x"] * w, who.get("bottom", 1) * h, who["height"] * h
    line, color, top = 4, one["color"], bottom - tall
    if known(one.get("kind", "person"), ("person", "animal"), "kind") == "person":
        r = tall * 0.19
        y = top + r * 1.1
        hair = one.get("hair", "#444444")
        pen.ellipse((x - r * 1.18, y - r * 1.18, x + r * 1.18, y + r * 1.35), fill=hair)
        pen.polygon([(x - r * 0.75, y + r), (x + r * 0.75, y + r), (x + r * 1.5, bottom), (x - r * 1.5, bottom)], fill=color, outline="black", width=line)
        skin = hair if look == "back" else "#ffe6d2"
        pen.ellipse((x - r, y - r * 0.85, x + r, y + r), fill=skin, outline="black", width=line)
        if look != "back":
            pen.chord((x - r, y - r * 0.85, x + r, y + r), 205, 335, fill=hair)
        face(pen, x, y + r * 0.12, r, look, feeling, "black")
    else:
        r = tall * 0.27
        ears = known(one.get("ears", "pointed"), ("pointed", "long", "round"), "ears")
        y = top + r * (2.1 if ears == "long" else 1.35)
        pen.ellipse((x - r * 1.05, y + r * 0.6, x + r * 1.05, bottom), fill=color, outline="black", width=line)
        for side in (-1, 1):
            ex = x + side * r * 0.52
            if ears == "long":
                pen.ellipse((ex - r * 0.24, y - r * 2.1, ex + r * 0.24, y - r * 0.4), fill=color, outline="black", width=line)
            elif ears == "round":
                pen.ellipse((ex - r * 0.36, y - r * 1.3, ex + r * 0.36, y - r * 0.5), fill=color, outline="black", width=line)
            else:
                pen.polygon([(ex - r * 0.4, y - r * 0.6), (ex + side * r * 0.2, y - r * 1.35), (ex + r * 0.4, y - r * 0.6)], fill=color, outline="black", width=line)
        puff = 1.3 if feeling == "full" else 1
        pen.ellipse((x - r * puff, y - r * 0.85, x + r * puff, y + r * 0.85), fill=color, outline="black", width=line)
        dark = sum(Image.new("RGB", (1, 1), color).getpixel((0, 0))) < 300
        face(pen, x, y, r, look, feeling, "#ffd84a" if dark else "black")
    return x, y, r


def thing(pen, w, h, item):
    shape = known(item.get("shape", "box"), ("circle", "box", "none"), "shape")
    x, y, half = item["x"] * w, item["y"] * h, item.get("size", 0.2) * h / 2
    wide = half * item.get("wide", 1)
    if shape != "none":
        draw = pen.ellipse if shape == "circle" else pen.rectangle
        draw((x - wide, y - half, x + wide, y + half), fill=item.get("color", "#dddddd"), outline="black", width=3)
    if item.get("bite"):
        for bx, by in ((0.62, -0.62), (0.95, -0.2), (0.25, -0.95)):
            pen.ellipse((x + wide * bx - half * 0.36, y + half * by - half * 0.36, x + wide * bx + half * 0.36, y + half * by + half * 0.36), fill=item.get("behind", "#ffffff"))
    pen.text((x, y), item.get("name", ""), font=font(24), fill="black", anchor="mm", stroke_width=3, stroke_fill="white")


def say(art, pen, w, h, words, heads):
    size = 34
    if words["text"].isascii():
        lines = wrap(pen, words["text"], font(size), w * 0.36)
        block = Image.new("RGBA", (round(max(pen.textlength(l, font=font(size)) for l in lines)), len(lines) * 42), (0, 0, 0, 0))
        for i, one in enumerate(lines):
            ImageDraw.Draw(block).text((block.width / 2, i * 42 + 21), one, font=font(size), fill="black", anchor="mm")
    else:
        block = upright(words["text"], size)
    rx, ry = block.width * 0.68 + 18, block.height * 0.6 + 22
    x = min(max(words["x"] * w, rx + 6), w - rx - 6)
    y = min(max(words["y"] * h, ry + 6), h - ry - 6)
    if words.get("by") in heads:
        hx, hy, r = heads[words["by"]]
        tx, ty = x + (hx - x) * 0.6, y + (hy - y) * 0.6
        far = max(1, ((tx - x) ** 2 + (ty - y) ** 2) ** 0.5)
        sx, sy = -(ty - y) / far * 18, (tx - x) / far * 18
        tail = [(x + sx, y + sy), (tx, ty), (x - sx, y - sy)]
        pen.polygon(tail, fill="white")
        pen.line(tail, fill="black", width=4)
    pen.ellipse((x - rx, y - ry, x + rx, y + ry), fill="white", outline="black", width=4)
    if words.get("by") in heads:
        pen.polygon([(px + (x - px) * 0.12, py + (y - py) * 0.12) for px, py in tail[:1]] + [(tx, ty)] + [(px + (x - px) * 0.12, py + (y - py) * 0.12) for px, py in tail[2:]], fill="white")
    art.alpha_composite(block, (round(x - block.width / 2), round(y - block.height / 2)))


def picture(panel, cast, w, h, words=True, over=None):
    """One panel. Without words: shapes only. over: a finished picture to put under the words instead of the shapes."""
    art = Image.new("RGBA", (w, h), panel.get("back", "#ffffff"))
    pen, heads = ImageDraw.Draw(art), {}
    for item in panel.get("things", []):
        thing(pen, w, h, item if words else {**item, "name": ""})
    for who in panel.get("who", []):
        heads[who["name"]] = figure(pen, w, h, who, cast)
    if over:
        art.paste(ImageOps.fit(over.convert("RGB"), (w, h), Image.LANCZOS))
    for noise in panel.get("sound", []) if words else []:
        pen.text((noise["x"] * w, noise["y"] * h), noise["text"], font=font(64 * noise.get("size", 1)), fill="black", anchor="mm", stroke_width=5, stroke_fill="white")
    for one in panel.get("say", []) if words else []:
        say(art, pen, w, h, one, heads)
    return art.convert("RGB")


NOTES = 620


def draw_page(page, over=()):
    sheet = Image.new("RGB", (W, H), "white")
    pen = ImageDraw.Draw(sheet)
    for number, panel, (x, y, w, h) in layout(page):
        sheet.paste(picture(panel, page["cast"], w, h, over=over[number - 1] if over else None), (x, y))
        pen.rectangle((x, y, x + w, y + h), outline="black", width=7)
        pen.text((x + 14, y + 10), str(number), font=font(30), fill="black", stroke_width=4, stroke_fill="white")
    return sheet


def with_notes(page, over=()):
    sheet = Image.new("RGB", (W + NOTES, H), "white")
    sheet.paste(draw_page(page, over), (0, 0))
    notes = ImageDraw.Draw(sheet)
    line_at = MARGIN
    for line in wrap(notes, page.get("title", ""), font(40), NOTES - 70):
        notes.text((W, line_at), line, font=font(40), fill="black")
        line_at += 52
    line_at += 28
    for number, panel, _ in layout(page):
        for i, line in enumerate(wrap(notes, panel.get("happens", ""), font(28), NOTES - 110)):
            notes.text((W + (0 if i == 0 else 40), line_at), (f"{number}. " if i == 0 else "") + line, font=font(28), fill="black")
            line_at += 40
        line_at += 24
    return sheet


def side_by_side(pages, art):
    """Pages in reading order, small enough to see them all at once."""
    w, h, top = W * 3 // 5, H * 3 // 5, 80
    sheet = Image.new("RGB", (w * len(pages), h + top), "white")
    for i, page in enumerate(pages):
        x = w * (i if page.get("direction") == "ltr" else len(pages) - 1 - i)
        sheet.paste(draw_page(page, art[i]).resize((w, h), Image.LANCZOS), (x, top))
        ImageDraw.Draw(sheet).text((x + w / 2, top / 2 + 14), page.get("title", ""), font=font(34), fill="black", anchor="mm")
    return sheet
