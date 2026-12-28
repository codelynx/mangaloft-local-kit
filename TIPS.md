# Tips and tricks

[日本語](TIPS.ja.md)

An image model draws one beautiful picture and then forgets it. The next picture starts from your words alone, so
**anything small, detailed or hard to describe will change.** Most tips here follow from that. They come from four real
pages made with Animagine XL 4.0. FLUX.2 klein can look at a picture of the character, so much of this is easier with it: see
[its guide](models/flux-2-klein-4b/GUIDE.md). Other models differ too, so add what you learn to `models/<model>/GUIDE.md`.

## Design characters the model can repeat

**Would a child recognize the character from three crayon colors?** Then the model can probably repeat it.

| Choose | Avoid | Why |
|---|---|---|
| One plain, bright piece of clothing: a yellow raincoat | Badges, buckles, logos, brooches, embroidery | They move, change or vanish in the next picture |
| Solid colors | Stripes, checks, flowers, lace | The pattern is different every time |
| A simple hair shape: a black bob | Braids, hairpins, two-color hair | Strands, pins and streaks come and go |
| A plain animal: all black, all white | Tabby stripes, spots, patches | Markings move around |
| Things the model knows: umbrella, book, bench | Invented gadgets, a special pendant | You can't describe them the same way twice |
| Nothing in the hands | Small things being held | Hands and small objects break together |

- Two or three marks per character are enough. Say **"plain"** in the prompt: `plain yellow raincoat`.
- Give two characters different shapes *and* colors: a girl in yellow and an orange kitten, not two girls.
- If the story needs one special object, give it one big close-up, and keep it out of the other panels.

*From our pages:* the witch's hat had a buckle, a badge, a jewel or nothing, depending on the panel. The yellow raincoat
held up in all five panels. The kitten's tabby stripes changed; a plain kitten would have been easier.

## Choose a story that forgives

- One or two characters, all in panel 1.
- Change **one thing at a time**, and show what caused it. A new color *and* length *and* dress looks like a new person.
- The last panel should look clearly different from the first: another pose, face and light.
- No plot that depends on a small detail, a map, a letter or a sign.
- Changes can be part of the story: magic, a dream, another day, a disguise.

- Hiding a character, under snow or a blanket? Leave a gap that shows its own color. A cat covered completely in snow just
  looked like a white cat; with black fur showing around the eyes, it was the same black cat:

![Covered completely, and with a gap](examples/snow-day-cat/covered.jpg)

- Before and after? Draw both from the same seed and nearly the same words: "smile" and "surprised". The place and pose stay
  almost the same, so the reader's eye goes to the one thing that changed.

## Keep the same person

- Keep a fixed list of words for each character and paste it unchanged into every prompt.
- Same seed, same size, one or two words changed: often the same face, room and pose. Best for before and after.
- Draw the sad, happy and surprised faces before you decide on a face.
- Prefer close-ups for feelings and views from behind or far away for places.
- Reuse a good picture: crop it, flip it, zoom in. Panels 1 and 2 of *A Little Rain* come from one drawing.

## Put two characters together: paste, then redraw

Ask for two characters at once and their features mix. Do this instead:

![Drawn alone, pasted, lightly redrawn](examples/a-little-rain/paste-and-redraw.jpg)

- `--strength 0.3` blends and keeps faces. About `0.45` turns a crude shape, such as a flat cloud, into a painting, and
  changes more of the rest.
- Name the pasted thing in the prompt, or it may be painted away.
- A light redraw doesn't change the weather or the time of day. For that, draw a new picture.
- Very small things get lost in a redraw. Redraw first, then paste them. The tiny kitten in panel 1 was done this way.
- Compare with the collage afterwards, faces first. Three of our six witch panels had a mistake: an extra cat in a window,
  a cat's nose on the witch, and a smile turned into a frown.
- Words for one character leak into the other. "Angry cat, frown" also took away the girl's smile. Name both feelings,
  and put the wrong one in `--avoid`.
- Only one spot is wrong? Put that spot back from the collage with `patch.py`, instead of redrawing everything.
- `cutout.py` removes white, so it can also remove white parts of the character. Check the cut-out on a dark color. Here
  the snow on the cat's head disappeared and had to be put back from the original drawing:

![Drawn, cut out, repaired](examples/snow-day-cat/white-on-white.jpg)

- Something far away, such as the moon, must go **behind** the trees, fence and posts. Pasted on top, it looks like a
  ball in front of them. Have the agent paste it only where the sky shows, and choose a view with enough sky.
- Draw an animal once for each feeling, on white: bored, smug, angry. It becomes a character.

## Fix, or leave it?

**Redraw only if a reader would misunderstand the story.**

| Leave it | Redraw it |
|---|---|
| Another button, buckle or stripe | Another hairstyle: looks like another person |
| Hair a little browner in sunlight | A sad face where the story needs a smile |
| A slightly different bench | A stray shape that looks like an object |

- Two pictures per panel, pick one, move on.
- Wrong hair color: draw it again with stronger words, `(black hair:1.3)`. Painting over it looks flat:

![Painted over, and drawn again](examples/a-little-rain/hair.jpg)

- Add the unwanted thing to `--avoid`: `two-tone hair, streaked hair, buckle, badge`.

## Leave these to MangaLoft

Words, balloons, sound effects, surprise marks and panel borders. The model can't spell, and in MangaLoft you can still
move and edit them.

## Optional: a sound effect as a picture

Start with ordinary text in MangaLoft. If a big sound effect needs more punch, the model can add the texture, but not the
letters:

![Letters from code, lightly redrawn, cut out with a white edge](examples/snow-day-cat/sound-effect.jpg)

1. Ask the agent to draw the letters with code, in a heavy font, on a plain green background. Not white: white letters or
   snow would disappear with it. If the letters are green, use another color.
2. Redraw lightly with `--from` and `--strength 0.42`. Describe the material, not the word: `blue ice, thick white snow on
   top, (green background:1.3)`.
3. Read every letter again. Here the small ッ was damaged and was put back from step 1.
4. Remove the green, also inside the letters and along their edges, add a white edge, and place it in MangaLoft as its
   own object. Use `cutout.py --green --rim 8`.

In a heavy Japanese font, the two marks on ブ almost close up, and with snow on top it read as フ. Have the marks drawn
larger and clear of the letter.

You can move and resize it, but no longer edit the letters. Keep the ordinary text on a hidden layer.

## Work with the agent

- Decide one thing at a time, and look at every picture yourself.
- Say what is wrong and what may stay: "Small differences in the stripes are fine." Otherwise it will polish for hours.
- Describe the result, not the method. We asked for "plain black hair", and the agent painted it flat black.
- Show the wordless rough to someone who doesn't know the story. You can't judge it yourself any more.
