"""Used by storyboard.py: the hidden shapes that guide the model, and the page with its notes."""
import sys
from PIL import Image, ImageDraw, ImageOps
from _page import H, MARGIN, W, font, layout, wrap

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


def picture(panel, cast, w, h):
    """The shapes that guide the model for one panel."""
    art = Image.new("RGB", (w, h), panel.get("back", "#ffffff"))
    pen = ImageDraw.Draw(art)
    for item in panel.get("things", []):
        thing(pen, w, h, item)
    for who in panel.get("who", []):
        figure(pen, w, h, who, cast)
    return art


NOTES = 620


def notes(page):
    """The title, then for each panel what happens and who says what."""
    sheet = Image.new("RGB", (NOTES, H * 4), "white")
    pen, y = ImageDraw.Draw(sheet), MARGIN

    def write(text, size, color="black", first="", indent=0):
        nonlocal y
        for i, line in enumerate(wrap(pen, first + text, font(size), NOTES - 70 - indent)):
            pen.text((indent, y), line, font=font(size), fill=color)
            y += round(size * 1.4)

    write(page.get("title", ""), 40)
    y += 28
    for number, panel, _ in layout(page):
        write(panel.get("happens", ""), 28, first=f"{number}. ")
        for one in panel.get("say", []):
            words = one["text"].replace("\n", " " if one["text"].isascii() else "")
            words = f"“{words}”" if one["text"].isascii() else f"「{words}」"
            write(words, 28, "#1f4e9e", f"{one['by']}: " if one.get("by") else "", 40)
        for noise in panel.get("sound", []):
            write(noise["text"], 28, "#b03a2e", "sound: ", 40)
        y += 24
    return sheet.crop((0, 0, NOTES, max(H, y + MARGIN)))


def draw_page(page, art):
    """The page of sketches, with the notes beside it."""
    beside = notes(page)
    sheet = Image.new("RGB", (W + NOTES, beside.height), "white")
    sheet.paste(beside, (W, 0))
    pen = ImageDraw.Draw(sheet)
    for number, _, (x, y, w, h) in layout(page):
        sheet.paste(ImageOps.fit(art[number - 1].convert("RGB"), (w, h), Image.LANCZOS), (x, y))
        pen.rectangle((x, y, x + w, y + h), outline="black", width=7)
        pen.text((x + 14, y + 10), str(number), font=font(30), fill="black", stroke_width=4, stroke_fill="white")
    return sheet


def side_by_side(pages, art):
    """Pages in reading order, small enough to see them all at once."""
    sheets = [draw_page(page, one) for page, one in zip(pages, art)]
    sheets = [s.resize((s.width * 3 // 5, s.height * 3 // 5), Image.LANCZOS) for s in sheets]
    if pages[0]["direction"] == "rtl":
        sheets.reverse()
    whole = Image.new("RGB", (sum(s.width for s in sheets), max(s.height for s in sheets)), "white")
    x = 0
    for one in sheets:
        whole.paste(one, (x, 0))
        x += one.width
    return whole
