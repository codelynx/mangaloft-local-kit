# Anima Turbo 1.2

Strong ink lines and solid blacks, close to printed manga, in half of Animagine's time. It reads tags, sentences or both. By itself it
can't look at pictures of your characters, so faces and clothes drift from panel to panel. An optional add-on helps with clothes (below).

**Official page:** https://huggingface.co/circlestone-labs/Anima
**Licence of the model:** CircleStone Labs Non-Commercial License 1.2. Read it there. As we understand it, the pictures may be used
commercially, within the licence's restrictions, but the model may be **run** only for non-commercial, non-production purposes, such as a personal
hobby. **Tell the person this before they choose it.** For paid work, or for a company, choose another model or ask CircleStone Labs for a commercial licence. This kit doesn't include the model.
**Tried on:** M4 Pro, 64 GB, 2026-12-29: about 42 seconds a picture. A Mac with 32 GB, 2026-12-30: about 60 seconds, or 80 to 96 with the add-on. Two finished pages with Anima alone and one
with the add-on, black and white only. Not tried with less than 32 GB;
its files are 5.6 GB together.

## What it does well

Black and white ink, action, streets and shops full of detail. Two different people in one picture without mixing them up: in our
trial they stayed apart every time, where Animagine gave the girl the man's glasses.

Also wolves, growling or asleep, firelight, night and snow, and two people with several wolves in one picture, and a comedy with a chase. One character with a
strong, simple shape (a huge witch hat, a black hime cut) stayed recognizable through a whole sheet and a whole page.

## What it does badly, and how to live with it

| Limit | Living with it |
|---|---|
| Color leaks into black and white: golden bread, brown eyes | `(monochrome:1.4), (greyscale:1.4), manga` in the prompt, and **no eye color**. Then `kit gray` |
| It doesn't remember a person | The same fixed words every time, and the add-on or klein (below) |
| Close-ups come out too wide, down to the waist | Leave out skirts, aprons and shoes. Crop, or choose Animagine for a big emotional face |
| Bread, balls and other round things float, or are too big | Draw two or three, and pick by hands and objects first |
| Clothes drift between panels: a dress becomes trousers, a cape changes from dark to light, armor grows on arms and legs | One plain piece of clothing for each person, and "loose white cloth sleeves" instead of "no arm armor". Pick by clothes too when you choose between tries |
| It draws what you name, also when you say it shouldn't be there | Leave the word out. For a back view leave out eyes and face: `(from behind:1.4), (back view:1.3), facing away, back of head` |
| "Sleeping" people stand with open eyes when their full costume is described | Pose first: `sitting, leaning on another, head on shoulder, closed eyes`, and few words about clothes |
| Many small glowing eyes become a crowd of little figures | Ask for one or two whole animals |
| Hands that point or hold go wrong | Choose another pose, or hide them |
| Swords are too long, upside down or cross somebody | "a short sword, its blade only as long as her forearm". Draw three and pick by the sword and the hands |
| Two halves of a cut fruit become a half and a whole one | Ask for one half alone, cut it out, mirror it and paste both. Turn or change one a little, or they look copied |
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

**Draw the storyboard in ink with `kit draw`,** as below, two or three tries a panel, and give the picked ones to `storyboard.json` as `"sketch"`. `kit storyboard`'s own pencil
sketches came out with doll faces and flat gray skies on another page, and had to be drawn again. If you do have a pencil sketch, Anima can ink it,
with the same pose and framing:

    kit draw --model anima-turbo --from 2-storyboard/sketches/p1-1a2b3c-202.png --strength 0.7 --out 3-panels --name p1 --seeds 202 \
      --prompt "the panel's words, crisp ink lines, (monochrome:1.4), (greyscale:1.4), manga"

We tried this once.

You may not need it. With `(monochrome:1.4), (greyscale:1.4), manga, crisp ink lines, solid blacks` at the start of the panel's words, the
ink pictures of our two pages with Anima alone were good enough to become the panels, after small painted repairs (an eye, a pouch,
a hand). Before you spend time on another drawing pass, and before you show the storyboard, **check every sketch at full size:** hands,
swords, hats on heads, clothes, and who is missing. If somebody says "Stay behind me!", there must be somebody behind them.

## The add-on: Anima looks at the character

**Our first choice for black and white, but still experimental:** one finished page. Ref Adapter v2 lets Anima look at one or two approved full-body pictures. A little slower than Anima alone (55 to 62 seconds with 64 GB,
80 to 96 with 32 GB). It is somebody else's program, for non-commercial use like Anima. `kit check` shows whether it is installed; INSTALL.md, step 3, says how. **Ask the person before you install it.**

    kit draw --model anima-turbo --like 1-characters/ren-202.png 1-characters/mio-202.png --size strip --out 2-storyboard/edits --name p1 --seeds 202 505 \
      --prompt "(monochrome:1.4), (greyscale:1.4), manga, crisp ink lines, solid blacks, the panel's words, with both characters' fixed words"

- **Give the pictures in the order the people stand,** left to right. Still describe both people; we never tried it without.
- **Good at:** clothes, hair and build. In six pictures of three panels, a round neckline that Anima alone had wrong every time was right every time.
  On a finished six-panel page, two girls kept their hair and clothes throughout, even a braid.
- **Action:** one person with one clear action went well: a sword stroke was better with it than without. A crowded chase became stiff, and the wolf ran beside the people
  instead of behind them. For a panel like that, draw it both ways and pick.
- **Faces** still change a little.
- **Side and back views for the sheet** work too, from the full body: `(from side:1.3), profile, full body, standing`, and for the back the words in the table above.
- **Swords multiply in side views:** both girls got an extra handle or scabbard on the sheet, and so did two of three wide panels. Count the swords in every picture.

## Anima draws, klein corrects the people

For big costume mistakes, if [klein](../flux-2-klein-4b/GUIDE.md) is installed too. Make the characters
with klein, as its guide says, or use an approved Anima sheet. Then draw each scene with Anima in ink, two or three times, and pick:

    kit draw --model anima-turbo --size panel --out 2-storyboard/edits --name p1 --seeds 202 505 \
      --prompt "(monochrome:1.4), (greyscale:1.4), manga, crisp ink lines, solid blacks, the panel's words"

Give the picked picture to its panel as `"sketch"` in `storyboard.json`, so the person approves the storyboard with it. Don't use `kit storyboard`'s own
pencil sketches here: klein keeps the pencil shading. After the approval, klein redraws each panel:

    kit draw --model flux-2-klein-4b --like 2-storyboard/edits/p1-505.png 1-characters/captain-202.png 1-characters/baker-202.png \
      --size panel --out 3-panels --name p1 --seeds 202 --prompt "Redraw image 1 with the right people. The running man on the right is the man
      from image 2: his ... The woman on the left is the woman from image 3: her ...; she is shouting furiously. Keep the drawing style of
      image 1: bold black ink lines, solid blacks, the same background, the same poses, the same camera angle and the same strong
      expressions. Black and white, no color."

Two to four and a half minutes a panel. In our eight panels, from three stories:

- **Kept:** the ink, the background, the poses.
- **Corrected in two stories:** faces, hats, jackets, and hair most of the time. Trousers became the dress on the sheet again, and a missing cape and shoulder guards came back.
- **Not corrected:** small things. In the third story a wrong collar stayed in all three panels, although the prompt described the right one, and the face hardly changed.
  Objects too. Floating or oversized bread stayed, and once a second bun appeared. The picture you pick must already have the
  right objects and hands.
- **Weaker:** strong feelings, in one story. Anger faded and tears vanished, so describe the face again in klein's prompt, or give it the picture of that
  feeling. In a black close-up the ink got softer, and a black hat almost vanished in the night.

## The seed

Same words, seed and size: exactly the same picture, on the same computer. With a word or two changed, the pose and the place often stay.

## Stories that suit it

Chases, comedy, two very different people, streets and shops, in black and white. Wolves and a quiet, dramatic scene also went well on one finished page.
Not yet tried: color, and big magic effects; one small spark worked.
