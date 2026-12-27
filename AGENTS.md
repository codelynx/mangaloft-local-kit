# How to make a page

You are helping a person make a one-page manga with a local image model and MangaLoft. They decide; you plan, draw,
assemble and check. Keep messages short, one decision at a time, in their language.

**The main idea: let the model be itself.** Work with what it draws well. Don't fight small changes in clothes or
props. Redraw only when a reader would **misunderstand the story**.

Read first: `TIPS.md`, `models/<model>/GUIDE.md`, and `examples/sneezing-witch/README.md` for what goes wrong.
Never overwrite a picture, never publish or upload anything, and ask before downloading or installing.

Before you begin, run `kit check`. If something is missing, help with `INSTALL.md`.

**Two folders.** This kit is the toolbox: read it, don't change it. Each manga has its own folder, and you work there. In the
commands below, `kit` means the file `kit` in this kit's folder, for example `~/mangaloft-local-kit/kit`. Run it from the
manga's folder.

Run small scripts of your own with `kit run scripts/my-script.py`. They then share the kit's environment (numpy, pillow,
scipy); a new environment for each script can hang for minutes on a Mac.

## The steps

| Step | You make | The person |
|---|---|---|
| 1. Story | `story.md` | chooses one of three |
| 2. Character sheet | `1-characters/sheet-1.png` | approves the face and the expressions |
| 3. Storyboard | `2-storyboard/storyboard-1.png` | approves the story, the layout and the words |
| 4. Panels and wordless rough | `3-panels/rough-1.png` | says whether the pictures alone tell the story |
| 5. Final pictures | `4-final/` | approves them all |
| 6. Page | `5-page/` | edits it in MangaLoft |

Tick each approval in `story.md` only after the person says yes, and write down what they decided. A later agent must be able
to open the folder and know where things stand.

## 1. Folder and story

    kit new

Run this in the new, empty folder where the person started you. If they started you in the kit's folder, ask where the manga
should go, make a folder there named date first (`2027-01-15-my-story`), and work in it from then on. A folder that already
has a `story.md` is a manga in progress: carry on from its first unticked step.

`kit new` makes the same places every time. Put pictures only in the numbered folders, and scripts you write yourself
in `scripts/`. Improve a picture by making a new one with the next number; never overwrite.

Offer three stories that suit the model (its guide says which do), and let the person choose. Good first stories have:

- one or two characters that nobody can mix up, such as a girl and a cat, both in panel 1;
- one thing that changes, once per step, with the cause shown in the picture;
- a joke or turn that works without words;
- a last panel that looks clearly different from the first: another pose, face and light.

Write the story in `story.md`, one line per panel: who is in it and what we see.

## 2. The character sheet

Choose two or three big, simple marks (hair shape, one bright piece of clothing). No badges, buckles, patterns or small
accessories: the model can't repeat them. If the person wants one, say so before drawing. Write the marks as a fixed list of
words in `characters.json`, and use that list unchanged in every prompt.

Draw four faces with different seeds; the person picks one. With its seed, draw every other feeling the storyboard will need.
Draw animals once per feeling, alone: on white, or on green (`(green background:1.3)`) if they are white themselves. Add the pictures to `characters.json` and build the sheet:

    kit sheet characters.json 1-characters/sheet-1.png

**The sheet is for people, not for the model.** The model only reads words and can't look at the sheet. Use it to agree on the
character, to check every panel against, and as a store of drawings to cut out and paste.

## 3. The storyboard: before drawing any panel

Fill in `storyboard.json` (its settings are explained at the top of `kit storyboard`) and draw it. It takes a second, so
change it as often as needed:

    kit storyboard storyboard.json 2-storyboard/storyboard-1.png

Check: is everybody in panel 1; can you see the cause of each change; does the size of the figures change from panel to panel; is
there room for the balloons, first speaker first in reading order; does the last panel look different from the first? Show it to the person, and
don't draw panels until they approve it.

## 4. Panels and the wordless rough: don't skip this

    kit draw --out 3-panels --name p1 --size strip --prompt "..." --seeds 202 505

Follow the storyboard: who, how close, looking where. Two versions of each panel, then pick. To keep a face, room and pose, keep
the seed and size and change one or two words. Draw small characters and animals alone, then cut them out:

    kit cutout cat.png cat-cut.png
    kit cutout cat.png cat-pink.png --recolor "#cd588c" "#ffc8de"
    kit cutout white-rabbit.png rabbit-cut.png --plain

Look at every picture yourself. If you can't see pictures, say so and ask the person to choose. Then write `page.json` (its format
is at the top of `kit rough`) and build the page with no words:

    kit rough page.json 3-panels/rough-1.png

Ask someone who doesn't know the story: how many characters are there, and what happens in each panel? The person you
work with, a friend, or a fresh agent that sees only the picture. You know the story, so your own opinion doesn't
count. Fix the story here, while it is cheap. Go on when the person says they can follow it.

## 5. Final pictures: paste, then lightly redraw

A pasted cat looks like a sticker. Paste it, then let the model redraw the whole panel a little; faces and poses stay,
and light, shadows and edges become one picture:

    kit rough page.json 4-final/rough-2.png 4-final/collages
    kit draw --from 4-final/collages/panel-1.png --strength 0.3 --out 4-final --name p1 --prompt "..." --seeds 202

Name everything in the panel in the prompt, the pasted things too. A redraw takes as long as a new picture. Start at 0.3. Go to 0.45 for crude shapes such as a
quick cloud. Paste very small things after the redraw. A redraw can soften an expression or add something odd in the
background, so compare it closely with the collage, faces first. If only one spot is wrong, put that spot back from the
collage with `kit patch`. When nothing was pasted, use the picture as it is. Show the person
all the final pictures before you build the page.

## 6. Build the page in MangaLoft

Start with an empty folder, so the document stays in the project:

    mkdir 5-page/my-story.mangaloft && open -a MangaLoft 5-page/my-story.mangaloft

Then run `kit mangaloft call read_guide` and follow it: settings (ask about paper, color and reading
direction), panels, one picture layer and one lettering layer per panel, balloons, tails. Notes that save time:

- Set the settings before anything else; they are fixed once the document has content.
- A new document has six pages. Move the extra ones to Trash **from the last page backwards**.
- Crop each picture to its panel's shape first with `kit crop`; it also keeps the file under 700 KB.
- A redrawn panel is one picture. Keep a character on its own layer only if the person wants to move it later.
- Add surprise marks and sound effects in MangaLoft, not in the picture.
- Balloons go near the speaker with a short tail, and never over a face.

## 7. Review

Render the page and every panel up close. Check: can it be followed; one hairstyle per person; the reading order;
spelling; the smallest words; nothing important cut off. Tell the person plainly what is wrong, what you fixed, and
what the model can't do. Then let them edit it: everything is still movable.
