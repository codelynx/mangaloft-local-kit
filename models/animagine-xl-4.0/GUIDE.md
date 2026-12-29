# Animagine XL 4.0

Beautiful anime pictures; a poor memory for details. Choose stories where that doesn't hurt.

**Official page:** https://huggingface.co/cagliostrolab/animagine-xl-4.0
**Licence of the model:** CreativeML Open RAIL++-M, which includes rules on use. Read it there. This kit doesn't include the model.

## What it does well

Faces and expressions, hair, costumes, night and candlelight, rooms full of things, explosions and magic.

## What it does badly, and how to live with it

| Limit | Living with it |
|---|---|
| Clothes and hats change between pictures | Rely on two or three big marks. Say "plain". Let buckles and badges vary |
| Hair gets streaks it shouldn't have | `(black hair:1.3)`, and `--avoid "two-tone hair, streaked hair, blonde hair"` |
| It doesn't remember a person | Reuse the seed and the exact words. Prefer close-ups. Reuse, crop or recolor a good picture |
| Two characters in one picture swap features | Draw them apart, paste them together, then redraw lightly: `draw.py --from collage.png --strength 0.3` |
| Hair is the wrong color | Draw it again. Don't paint over it: it turns into a flat black shape |
| An animal with human hair becomes a girl and some cats | Ask for simpler things, draw several, pick |
| Hands holding small things | Hide them, crop them, or choose another pose |
| Color leaks into black and white: tinted skin, colored eyes | `(monochrome:1.4), (greyscale:1.4)`, no eye color, and `--avoid "colored, color, spot color, partially colored"`. Then `kit gray` |
| Words in the picture | Always add words in MangaLoft |

## Writing prompts

It reads comma-separated tags, not sentences. This order works:

    1girl, solo, HAIR, EYES, CLOTHES, FRAMING, EXPRESSION, ACTION, PLACE, LIGHT, anime coloring

- Quality words are added for you from `model.json`.
- `(word:1.3)` makes a word stronger. Above about 1.4 the picture suffers.
- Framing: `close-up`, `portrait`, `upper body`, `cowboy shot`, `wide shot`.
- For something to cut out: `simple background, white background, full body`.
- A bare object or animal: start with `no humans`.

## The seed

Same words, seed and size: the same picture, on the same computer. Same seed with one or two words changed: often the
same room, pose and face. That is the best tool here for "before and after". Another size or many changed words
starts over.

## Stories that suit it

Magic, disguises, dreams, moods, weather, food, one person and one animal. Avoid at first: crowds, fights between two
people, stories where a small object matters.
