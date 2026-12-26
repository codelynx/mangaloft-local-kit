# How to make a page

You are helping a person make a one-page manga with a local image model and MangaLoft. They decide; you plan, draw,
assemble and check. Keep messages short, one decision at a time, in their language.

**The main idea: let the model be itself.** Work with what it draws well. Don't fight small changes in clothes or
props. Redraw only when a reader would **misunderstand the story**.

Read first: `models/<model>/GUIDE.md`, and `examples/sneezing-witch/README.md` for what goes wrong.
Never overwrite a picture, never publish or upload anything, and ask before downloading or installing.

## 1. Folder and story

Make a project folder outside this kit, named date first: `2027-01-15-my-story`. Offer three stories that suit the
model (its guide says which do), and let the person choose. Good first stories have:

- one or two characters that nobody can mix up, such as a girl and a cat, both in panel 1;
- one thing that changes, once per step, with the cause shown in the picture;
- a joke or turn that works without words.

Write the story in `story.md`, one line per panel: who is in it and what we see.

## 2. The character

Choose two or three big, simple marks (hair shape, one bright piece of clothing). Write them as a fixed list of words
in `characters.md`, and use that list unchanged in every prompt. Draw four portraits with different seeds; the person
picks one. Note its seed.

## 3. Test pictures

    python3 scripts/draw.py --out FOLDER --name p1 --size strip --prompt "..." --seeds 202 505

Two versions of each panel, then pick. To keep a face, room and pose, keep the seed and size and change one or two
words. Draw animals and small characters alone on white, then cut them out:

    uv run scripts/cutout.py cat.png cat-cut.png
    uv run scripts/cutout.py cat.png cat-pink.png --recolor "#cd588c" "#ffc8de"

Look at every picture yourself. If you can't see pictures, say so and ask the person to choose.

## 4. The wordless rough: don't skip this

Write `page.json` (its format is at the top of `scripts/rough.py`) and build the page with no words:

    uv run scripts/rough.py page.json rough-1.png

Ask someone who doesn't know the story: how many characters are there, and what happens in each panel? The person you
work with, a friend, or a fresh agent that sees only the picture. You know the story, so your own opinion doesn't
count. Fix the story here, while it is cheap. Go on when the person says they can follow it.

## 5. Build the page in MangaLoft

Start with an empty folder, so the document stays in the project:

    mkdir my-page.mangaloft && open -a MangaLoft my-page.mangaloft

Then run `python3 scripts/mangaloft.py call read_guide` and follow it: settings (ask about paper, color and reading
direction), panels, one picture layer and one lettering layer per panel, balloons, tails. Notes that save time:

- Set the settings before anything else; they are fixed once the document has content.
- A new document has six pages. Move the extra ones to Trash **from the last page backwards**.
- Crop each picture to its panel's shape first, and keep it under 700 KB (JPEG is fine).
- Put cut-out characters on their own layer.
- Balloons go near the speaker with a short tail, and never over a face.

## 6. Review

Render the page and every panel up close. Check: can it be followed; one hairstyle per person; the reading order;
spelling; the smallest words; nothing important cut off. Tell the person plainly what is wrong, what you fixed, and
what the model can't do. Then let them edit it: everything is still movable.
