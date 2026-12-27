# Tutorial: make "A Little Rain"

![The finished page](examples/a-little-rain/finished.jpg)

This five-panel page was made on 2026-12-26 with Codex, Animagine XL 4.0 and MangaLoft 1.4.0, on a Mac mini with an
M4 Pro. It took a little under two hours from the first faces to the finished page. The person chose and commented; the
agent did the rest. You won't get the same pictures, and you don't need to. Use your own story.

Read right to left. Boxes marked **Say** are what you type to your agent. **Behind it** shows what the agent runs, in
case you want to do it by hand.

## Before you start

1. Install what [README.md](README.md#what-you-need) lists.
2. Start ComfyUI. Open <http://127.0.0.1:8188>; you should see its page.
3. Open MangaLoft and switch on AI agent access in its Settings.
4. In the kit folder, check both connections. The first line should draw a cat, the second should list tools:

```
python3 scripts/draw.py --out ../my-test --name cat --prompt "no humans, solo, black cat, sitting, white background" --seeds 1
python3 scripts/mangaloft.py tools
```

## 1. Choose a story

**Say**

```
Read AGENTS.md and make a one-page manga with me.
Suggest three stories that suit the model, and wait for me to choose.
Show me the wordless rough before you draw final pictures.
```

We got three ideas and chose the one with a girl, a kitten and a rain cloud. The kitten came in later, out of nowhere,
so we asked for it in panel 1:

```
2. Please put the kitten in panel 1 too, small and in the distance.
```

The story, one line per panel:

1. A girl sits alone under a tiny rain cloud. Far down the path, a kitten.
2. The kitten walks up to her boots.
3. It jumps up. She is surprised.
4. It falls asleep in her arms. She smiles.
5. The rain is gone. She looks up at a rainbow.

## 2. Choose a face

![Four faces](examples/a-little-rain/faces.jpg)

**Say**

```
C. Go ahead with the wordless rough.
```

We chose C: lonely, clean black hair, and facing left, the way the page is read. B has a gray streak in her hair, and
that kind of mistake tends to come back. Her fixed words were:

    1girl, solo, (black hair:1.3), bob cut, plain yellow raincoat, hood down

**Behind it**

    python3 scripts/draw.py --out ../a-little-rain/portraits --name girl --size square --seeds 202 505 708 913 \
      --prompt "1girl, solo, (black hair:1.3), bob cut, plain yellow raincoat, hood down, portrait, three-quarter view, pensive, looking down, park bench, soft overcast light, pale green trees, anime coloring"

*Better next time:* ask to see her smile and her surprise too, before you choose.

## 3. Read the wordless rough

![The rough](examples/a-little-rain/rough.jpg)

Cover the story with your hand. Can you follow the pictures? Better, show them to someone else.

We could follow it, and four things were wrong: she still looked sad in the last panel, her surprise was hidden, her
hair was painted flat black, and the cloud and rainbow looked like stickers.

**Say**

```
Yes, I can follow the story. Please go on to the final pictures, with these changes:
- Panel 5: she looks up at the rainbow and smiles, and the park is brighter. Don't reuse the sad pose from panel 1.
- Panel 3: show her surprised face clearly.
- Hair: natural black with a soft shine. Redraw it instead of painting it black.
- Cloud, rain and rainbow: same painted style as the rest.
Small differences in the kitten's stripes are fine.
Show me the final pictures before you build the page in MangaLoft.
```

**Behind it:** `page.json` says which picture goes where; `scripts/rough.py` builds the page. Copy
`examples/sneezing-witch/page.json` to start one.

## 4. Final pictures

The kitten was drawn alone on white, pasted next to the girl, and then the whole picture was redrawn lightly:

![Drawn alone, pasted, lightly redrawn](examples/a-little-rain/paste-and-redraw.jpg)

**Behind it**

    python3 scripts/draw.py --out ../a-little-rain/tests --name walking --size square --seeds 505 708 \
      --prompt "no humans, solo, orange tabby kitten, white chest, walking, tail up, side view, simple background, white background, full body, anime coloring"
    uv run scripts/cutout.py ../a-little-rain/tests/walking-708.png ../a-little-rain/tests/walking-cut.png
    uv run scripts/rough.py ../a-little-rain/page.json ../a-little-rain/rough-2.png ../a-little-rain/collages
    python3 scripts/draw.py --from ../a-little-rain/collages/panel-2.png --strength 0.33 --out ../a-little-rain/final --name p2 --seeds 505 \
      --prompt "lower body, feet, black rubber rain boots, yellow raincoat, orange tabby kitten, white chest, walking, side view, puddles, reflective wet ground, rain, park, anime coloring"

(Codex wrote its own script for the redraw. The kit's `--from` was added afterwards and does the same.)

Look at each picture and decide: does anything make the story unclear? We removed one stray yellow shape in panel 3 and
left everything else.

## 5. Build the page in MangaLoft

**Say**

```
I'm happy with these. One fix: in panel 3, remove the torn yellow shape above the kitten.
Then build the page in MangaLoft: B5, color, read right to left.
Keep each picture as its own object inside its own panel, so I can still move them.
No dialogue. Add only a few small Japanese sound effects as editable text: しとしと in panel 1, ぴょん in panel 3.
Show me the finished page.
```

しとしと is soft rain and ぴょん is a little hop. For a page with dialogue, give the exact words and who says them.

## 6. Make it yours

Open the document in MangaLoft. The panels, pictures and words are separate: move a picture inside its panel, make a
sound effect bigger, draw on top with a pen. That last part, by hand, is where it stops looking like everybody else's.

## If something goes wrong

| What you see | Try |
|---|---|
| "ComfyUI isn't answering" | Start ComfyUI and wait until its page opens |
| "ComfyUI refused the recipe" | The model file is missing or has another name. Compare it with `checkpoint` in `model.json` |
| "MangaLoft isn't answering" | Open MangaLoft and switch on AI agent access |
| The agent can't reach either one | Its sandbox may block this computer's own addresses. Allow it when it asks |
| "The background isn't plain white" | Draw the character again; add `simple background, white background` |
| A picture is over 700 KB | Save it as JPEG |
| The character looks like someone else | [TIPS.md](TIPS.md), "Design characters the model can repeat" |

Then try your own story, and tell us what broke.
