# FLUX.2 klein 4B

It can look at pictures. Give it one picture of a character and it draws the same person, face and clothes, in another
pose, place and mood. It reads sentences, not tags. Its drawing is plainer than Animagine's.

**Official page:** https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
**Licence of the model:** Apache 2.0, says that page. Read it there. This kit doesn't include the model.
**Tried on:** M4 Pro, 64 GB, 2026-12-28: about 25 seconds a picture from words, 70 with one reference, 115 with two.
Not tried with less memory; its files are 16 GB together.

![One picture of each character, and the page drawn from them](../../examples/lighthouse-letter/references.jpg)

These two pictures were all it needed for [this page](../../examples/lighthouse-letter/finished.jpg).

## What it does well

The same face, hair and clothes in every panel. Two characters in one picture, each from their own picture. Ink, solid
blacks and screentone. Color too. Backgrounds. Changing a picture it already drew.

## What it does badly, and how to live with it

| Limit | Living with it |
|---|---|
| The reference's pose comes along: a hand at the chin stays there | Use a plain reference: standing, arms down, calm face, white background |
| Its expression comes along too: angry eyebrows and sweat stayed even in the happy pictures | Offer the first faces calm; asking for a calm face afterwards helped only partly |
| A whole character sheet at once goes wrong: missing views, stray shoes | Draw each view and feeling alone, then `kit sheet` |
| Back views from the front picture: the head turns, the jacket doesn't | Draw the side view first, then the back view from the side view (below) |
| Three-quarter views: only the head turns, or it becomes a side view. Three tries, three failures | Leave it off the sheet. In a panel, the sketch sets the pose |
| Making somebody younger goes only part of the way: 65 asked to be 35 looked 45. Older worked: 30 to 70 | Describe the new skin and hair, and keep fewer words about the old face |
| "No color" still leaves a little color | `kit gray` |
| "Manga panel" gives drawn frames, or two panels in one | Say `illustration`. The kit adds "no frame, no border" |
| Feelings come out mild | Describe the face: `very narrow half-closed eyes, one eyebrow raised high, crooked frown` |
| Miscounts: a cup too many, both hands on the hips | Draw two, pick one, or fix it (below) |
| A small thing changes or is lost: eye color, glasses, a badge | Name it in the prompt. Work in black and white, where color can't drift |
| Words in the picture | Always add words in MangaLoft |

## Drawing a person from their picture

    kit draw --model flux-2-klein-4b --like 1-characters/nao-202.png --out 3-panels --name p4 --size panel --prompt "..." --seeds 202 505

- With several pictures, the prompt calls them `image 1`, `image 2`, in the order given. Up to 4; we tried 4, a sketch and three people.
- Say what to keep: `Keep her face, black bob, cap, scarf and jacket as in the reference.`
- Always use the approved pictures, not the last panel, or small mistakes add up. For a close-up with a strong feeling, the approved
  picture of that feeling works better than the calm full body.
- There is no `--avoid`. Say what you want, not what you don't.

## An actor, a costume, a sheet

The audition, from words, `--size square`: `A short plump woman of about 65, round face, soft double chin, small button nose, short wavy
dark grey hair. Wearing a plain white crew-neck T-shirt. Calm neutral face, mouth closed, looking at the viewer. Head and shoulders portrait, the whole
head visible with space around it, plain white background.` Then the style.

The costume, from the actor's picture, `--size tall`: `The same woman from the reference image, now dressed as ...`, the clothes from hat to shoes, `Full body from
head to shoes, standing straight, facing the viewer. Both arms hang down at her sides, empty hands. The whole figure is visible with space above
and below. Keep her age of about 65, short plump body, round face, soft double chin, small nose and short wavy dark grey hair exactly as in the reference.`
Don't leave the last sentence out: without it the same actor came back about 30 and slim. To change the age on purpose, change it there.

- **Side,** from the front picture: `seen exactly from the side, in full profile facing left: only one eye, one ear and one arm are visible, her nose
  and chin point to the left, and both shoes point to the left.`
- **Back,** from the **side** picture: `Rear view of the same girl, who has turned her back to us and is facing the far wall. We see the back of her head,
  the back of her jacket, and the backs of her shoes with their heels nearest to us, the toes pointing away and hidden. No face, no buttons.`

Six actors took 3 minutes, a costume or a view about 70 seconds.

## From the sketch to the panel

The approved storyboard sketch is `image 1`, then everybody in it. `kit storyboard` prints which sketch belongs to which panel:

    kit draw --model flux-2-klein-4b --like 2-storyboard/sketches/p1-1a2b3c-202.png 1-characters/boy-202.png 1-characters/girl-202.png \
      --size strip --out 3-panels --name p1 --seeds 202 --prompt "Redraw image 1 as a finished picture, with the same poses, the same
      framing and the same places. The bowing boy at the left is the boy from image 2. The girl at the right is the girl from image 3. ..."

- After that, describe the place and the light, then name everybody's hair and clothes again (`Keep his face, short messy black hair and
  plain black school uniform as in image 2`), then the style.
- The sketch wins over the character pictures. If it shows the wrong clothes or distance, fix the sketch, not the panel.
- It wins over your words too. A calm face in the sketch stayed calm although the prompt said `very surprised`, and pencil shading stayed
  although it said `no pencil lines`. Put the expression into the sketch: a round eye and an open mouth painted in roughly were enough.
- Without the sketch, a deep bow failed four times. With it, it came out at once. About three minutes a picture with two
  people, four with three.

## Writing prompts

Whole sentences. Who, what they do, how close, where in the picture, the place, then what to keep, then the style:

    The same young woman from the reference image, close-up of head and shoulders, at the left side of the picture, leaning
    forward with a doubtful look, hand on her chin. Dark stone wall behind her, empty space at the right. Keep her face,
    black bob, cap, scarf and jacket as in the reference. Black and white Japanese manga illustration, crisp ink lines,
    solid blacks, grey screentone, no color.

Ask for `empty space at the upper left` where the words will go. Use the same style sentence for every panel.
`storyboard.json` needs sentences too: `One girl and one black cat sit in a garden`, not `1girl, black cat, garden`.

## Fixing a picture

Give it the picture itself, and say what to change and that nothing else may change:

    kit draw --model flux-2-klein-4b --like 3-panels/p6-202.png 1-characters/toma-505.png --size wide --out 3-panels --name p6-fix \
      --prompt "Edit image 1: the man wears round glasses, like the man in image 2. Change nothing else." --seeds 202

Use the `--size` it was drawn with. It may change more than you asked: here the glasses came back, but the tea table was
cleared. Another time we asked it to take a man's glasses off, and his eyes went with them. What it kept stayed in the same place, so the good part of each could be joined with a small script:

![Before, after, joined](../../examples/lighthouse-letter/fix.jpg)

`--from` with `--strength` also runs, but only four steps make it coarse. We used it for storyboards only.

## The seed

With a reference, the picture keeps the person, so the seed isn't needed for that. Another seed is another try.

## Stories that suit it

Two people who talk, the same clothes from start to end, different places and distances. This is the model for
conversations, which Animagine can't do well. Magic, light and mood look better with Animagine.
