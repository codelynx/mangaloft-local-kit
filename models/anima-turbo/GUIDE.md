# Anima Turbo 1.2

Strong ink lines and solid blacks, close to printed manga, in half of Animagine's time. It reads tags, sentences or both. It can't
look at pictures of your characters, so faces and clothes drift from panel to panel.

**Official page:** https://huggingface.co/circlestone-labs/Anima
**Licence of the model:** CircleStone Labs Non-Commercial License 1.2. Read it there. As we understand it, you may use the pictures for
anything, also to sell them, but you may **run** the model only for non-commercial purposes, such as a hobby. **Tell the person this before they
choose it.** If the page is paid work, or for a company, choose another model or ask the makers for a commercial licence. This kit doesn't include the model.
**Tried on:** M4 Pro, 64 GB, 2026-12-29: about 42 seconds a picture. About 30 pictures, black and white only. Not tried with less memory;
its files are 5.6 GB together.

## What it does well

Black and white ink, action, streets and shops full of detail. Two different people in one picture without mixing them up: in our
trial they stayed apart every time, where Animagine gave the girl the man's glasses.

## What it does badly, and how to live with it

| Limit | Living with it |
|---|---|
| Color leaks into black and white: golden bread, brown eyes | `(monochrome:1.4), (greyscale:1.4), manga` in the prompt, and **no eye color**. Then `kit gray` |
| It doesn't remember a person | The same fixed words every time, or let klein put the right people in (below) |
| Close-ups come out too wide, down to the waist | Leave out skirts, aprons and shoes. Crop, or choose Animagine for a big emotional face |
| Bread, balls and other round things float, or are too big | Draw two or three, and pick by hands and objects first |
| Hands that point or hold go wrong | Choose another pose, or hide them |
| "Panel" can give two panels in one picture | Don't use the word |
| Made-up writing on shop signs | Look for it, and paint it out |

There is no `--avoid`: this fast version ignores it. Say what you want instead.

## Writing prompts

Style first, then who and how many, then sentences that give everybody a place in the picture:

    (monochrome:1.4), (greyscale:1.4), manga, 1boy, 1girl, old man, old woman, wide shot, running, dynamic angle, speed lines.
    On the right a big stout old man of about 60 with short grey hair, a thick grey walrus moustache and a plain black sweater
    runs away toward the viewer. Behind him on the left a short plump old woman in a tall white chef's hat chases him, shouting.

For one person, tags alone are enough: `1girl, solo, HAIR, CLOTHES, FRAMING, EXPRESSION, ACTION, PLACE`, then the style. Write at least two sentences
or a full row of tags; short prompts give surprises. Quality words are added for you.

## From the sketch to the panel

`kit storyboard --model anima-turbo` works. Anima can then ink its own sketch, with the same pose and framing:

    kit draw --model anima-turbo --from 2-storyboard/sketches/p1-1a2b3c-202.png --strength 0.7 --out 3-panels --name p1 --seeds 202 \
      --prompt "the panel's words, crisp ink lines, (monochrome:1.4), (greyscale:1.4), manga"

We tried this once.

## Anima draws, klein puts the right people in

For action and drama with characters who must stay the same, if [klein](../flux-2-klein-4b/GUIDE.md) is installed too. Make the characters
with klein first, as usual. Then draw the scene with Anima, two or three times, and pick. klein redraws it:

    kit draw --model flux-2-klein-4b --like 3-panels/p1-anima-505.png 1-characters/captain-202.png 1-characters/baker-202.png \
      --size panel --out 3-panels --name p1 --seeds 202 --prompt "Redraw image 1 with the right people. The running man on the right is the man
      from image 2: his ... The woman on the left is the woman from image 3: her ...; she is shouting furiously. Keep the drawing style of
      image 1: bold black ink lines, solid blacks, the same background, the same poses, the same camera angle and the same strong
      expressions. Black and white, no color."

About four and a half minutes a panel with two people. In our two panels:

- **Kept:** the ink, the background, the poses.
- **Corrected:** faces, hats, jackets, and hair in three cases out of four.
- **Not corrected:** objects. Floating or oversized bread stayed, and once a second bun appeared. The picture you pick must already have the
  right objects and hands.
- **Weaker:** strong feelings. Anger faded and tears vanished, so describe the face again in klein's prompt, or give it the picture of that feeling.

## The seed

Same words, seed and size: exactly the same picture, on the same computer. With a word or two changed, the pose and the place often stay.

## Stories that suit it

Chases, comedy, two very different people, streets and shops, in black and white. Not yet tried: color, animals as characters, magic.
