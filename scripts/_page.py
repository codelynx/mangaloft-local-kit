"""Shared by rough.py, storyboard.py, choices.py and sheet.py: where the panels go, and how words are drawn."""
import pathlib
from PIL import Image, ImageDraw, ImageFont

W, H, MARGIN, GAP = 1400, 1980, 70, 24
FONTS = ["/System/Library/Fonts/ヒラギノ角ゴシック W5.ttc", "/System/Library/Fonts/Hiragino Sans GB.ttc",
         "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", "C:/Windows/Fonts/YuGothM.ttc"]


def font(size):
    for name in FONTS:
        if pathlib.Path(name).exists():
            return ImageFont.truetype(name, round(size))
    return ImageFont.load_default(round(size))


def layout(page):
    """Yield (number in reading order, panel, (x, y, width, height)). Rows and panels are written in reading order."""
    rows, ltr = page["rows"], page.get("direction") == "ltr"
    unit = (H - 2 * MARGIN - GAP * (len(rows) - 1)) / sum(r.get("height", 1) for r in rows)
    y, number = MARGIN, 0
    for row in rows:
        h, count = round(unit * row.get("height", 1)), len(row["panels"])
        room = W - 2 * MARGIN - GAP * (count - 1)
        total, x = sum(p.get("width", 1) for p in row["panels"]), MARGIN
        for panel in row["panels"]:
            number += 1
            w = int(room * panel.get("width", 1) / total)
            yield number, panel, (x if ltr else W - x - w, y, w, h)
            x += w + GAP
        y += h + GAP


def wrap(pen, text, face, width):
    """Break lines at spaces, or between any two letters when there are no spaces to use."""
    lines = []
    for part in text.split("\n"):
        line = ""
        for word in (part.replace(" ", " \0").split("\0") if part.isascii() else part):
            if line and word not in "、。！？!?」）" and pen.textlength(line + word, font=face) > width:
                lines.append(line)
                line = ""
            line += word
        lines.append(line)
    return lines


def upright(text, size, ink="black", edge=0):
    """Japanese words set from top to bottom; a new line starts a new column to the left."""
    face, columns = font(size), text.replace("!?", "⁉").replace("！？", "⁉").replace("!!", "‼").split("\n")
    step = round(size * 1.08)
    sheet = Image.new("RGBA", (round(len(columns) * size * 1.25), max(map(len, columns)) * step), (0, 0, 0, 0))
    for c, column in enumerate(columns):
        x = round(sheet.width - (c + 1) * size * 1.25 + size * 0.125)
        for r, letter in enumerate(column):
            cell = Image.new("RGBA", (step, step), (0, 0, 0, 0))
            shift = size * 0.12 if letter in "っゃゅょぁぃぅぇぉッャュョァィゥェォ" else size * 0.55 if letter in "、。" else 0
            ImageDraw.Draw(cell).text((step / 2 + shift, step / 2 - shift), letter, font=face, fill=ink, anchor="mm", stroke_width=edge, stroke_fill="white")
            if letter in "ー…‥〜～—（）「」":
                cell = cell.rotate(-90)
            sheet.alpha_composite(cell, (max(0, min(x, sheet.width - step)), r * step))
    return sheet
