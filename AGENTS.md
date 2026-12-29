# How to make a page

You are helping a person make a one-page manga with a local image model and MangaLoft. They decide; you plan, draw,
assemble and check. Keep messages short, one decision at a time, in their language.

**The main idea: let the model be itself.** Work with what it draws well. Don't fight small changes in clothes or
props. Redraw only when a reader would **misunderstand the story**.

Read first: `TIPS.md`, `models/<model>/GUIDE.md`, and `examples/sneezing-witch/README.md` for what goes wrong.
Never overwrite a picture, never publish or upload anything, and ask before downloading or installing.

Before you begin, run `kit check`, and put these right first:

- **ComfyUI isn't answering:** if it is installed, start it yourself in the background and wait until it answers
  (`SETUP.md`, step 3 has the command). If `~/.mangaloft/comfyui-start.txt` exists, use the
  command written there instead.
- **MangaLoft isn't answering:** open it, then ask the person plainly, as a question of its own, to turn on *MangaLoft ▸
  Settings ▸ AI Agents ▸ Allow AI agents to connect* (設定 ▸ AIエージェント ▸「AIエージェントの接続を許可」). Don't switch it on
  for them. It goes off each time MangaLoft starts, and by itself after 32 hours. You need it only for step 6, so go on
  with the story meanwhile, and ask again before step 6 if it is still off.
- **Something isn't installed:** follow `SETUP.md`.

**Two folders.** This kit is the toolbox: read it, don't change it. Each manga has its own folder, and you work there. In the
commands below, `kit` means the file `kit` in this kit's folder, for example `~/mangaloft-local-kit/kit`. Run it from the
manga's folder.

Run small scripts of your own with `kit run scripts/my-script.py`. They then share the kit's environment (numpy, pillow,
scipy); a new environment for each script can hang for minutes on a Mac.

## Which model

| | Animagine XL 4.0, the default | FLUX.2 klein 4B |
|---|---|---|
| Choose it for | light, magic, mood; one character, or one and an animal | the same people in the same clothes; two people talking |
| It reads | tags | sentences, and pictures of the characters |

If both are installed, recommend one for the story and let the person choose. If the person has only one, use that; don't make
them download another. Write the choice in `story.md`. The commands below use Animagine. **For klein, add `--model flux-2-klein-4b` to every
`kit check`, `kit storyboard` and `kit draw`,** read its guide, and follow these differences:

- **Storyboard:** write each `draw` as a sentence.
- **Characters:** the full body is standing, arms down, calm, on white, in the clothes of the story. That picture is the
  character's **reference**. Draw the feelings from it, one at a time, with `--like`.
- **Panels:** draw every panel with `--like` and the references of everybody in it, also when there are two. No cutting out and
  pasting. The reference carries the face and clothes, so the prompt is about pose, feeling, framing and place.
- **Final pictures:** nothing was pasted, so no light redraw. Fix a mistake as the guide says, and compare with the picture before.

## The steps

| Step | You make | Done when the person approves |
|---|---|---|
| 1. Story | `story.md` | what happens, and why it is worth telling |
| 2. Storyboard | `1-storyboard/` | the structure, the layout and the words |
| 3. Characters | `2-characters/` | who they are and how they look |
| 4. Panels | `3-panels/` | that the pictures alone tell the story |
| 5. Final pictures | `4-final/` | every picture |
| 6. Page | `5-page/` | the page, which they finish in MangaLoft |

Every step works the same way:

- **Loop:** make it quickly, look at it yourself, show it, ask what to change, make the next number. Never overwrite.
- **Whole before parts:** fix what the reader wouldn't understand first, details last.
- **Go back, don't patch:** a problem belongs to the step that caused it. If the story fails in the panels, return to the storyboard.
  Then check the later steps again.
- **Write it down:** tick the approval in `story.md` only after the person says yes, with what they decided. If you go back, untick it. A later agent must
  be able to open the folder and know where things stand.

The person may bring their own story, storyboard or characters. Use them, and start at the first step that is still open.

## 1. Story

**Purpose:** agree on what happens before anything is drawn.

    kit new

Run this in the new, empty folder where the person started you. If they started you in the kit's folder, ask where the manga
should go, make a folder there named date first (`2027-01-15-my-story`), and work in it from then on. A folder that already
has a `story.md` is a manga in progress: carry on from its first unticked step, and keep its folder names if they differ from these.

`kit new` makes the same places every time. Put pictures only in the numbered folders, and scripts you write yourself
in `scripts/`.

If the person has no story yet, offer three that suit the model (its guide says which do), and let the person choose. Good first stories have:

- one or two characters that nobody can mix up, such as a girl and a cat, both in panel 1;
- one thing that changes, once per step, with the cause shown in the picture;
- a joke or turn that works without words;
- a last panel that looks clearly different from the first: another pose, face and light.

Write the story in `story.md`, one line per panel: who is in it and what we see.

## 2. Storyboard

**Purpose:** see the story as a whole and shape its structure, layout and pace, by trial and error while changes are cheap.
The image model sketches the page in rough pencil. It is a guideline for the panels, not finished art.

Fill in `storyboard.json` from `story.md` (its settings are explained by `kit storyboard -h`), then sketch the page:

    kit storyboard storyboard.json 1-storyboard/storyboard-1.png

It takes about a minute a panel the first time, so tell the person first. Later pages redraw only the panels you changed. **Show the person sketched
pages only.** The guide shapes in `storyboard.json` are for the model; don't show them or talk about them.

Look at the whole first: does the story read from start to end, is anything missing or repeated, does the space given to
each moment match its weight? Then the parts: is everybody introduced, is the cause of each change visible, does everything the
story needs appear, is there room for the words in reading order? Move words and tails
off the faces; that takes a second. Fix what fails before you show it.

Show it, say in one or two sentences what you were trying to do, and ask what to change. Change the structure first (add, drop,
merge or reorder panels), then the sizes, then the poses. Faces, clothes and small things will differ from panel to panel; that is settled in the next
step, so redraw a panel only if a reader would misunderstand it.

When there is a real choice, show versions together instead of describing them. A story of several pages is shown the same
way, all pages in order, and approved as a whole:

    kit storyboard a.json b.json 1-storyboard/compare-1.png

**Done when** the person approves the story, the layout and the words. Write down what they chose in `story.md`.

## 3. Characters

**Purpose:** settle who each character is and how they look, then draw what the storyboard needs.

Finish **one character at a time**, the main one first. If the person brings a design, use it and start at 4.

1. **Offer real choices.** Show about six designs for this one character; fewer for a small part. Invent them for this story: what
   kinds of people could play this role, and how would each change it? Make them differ in who they are, and let that show in the
   face, eyes, hair and build. Another seed of the same description is not another choice.
   - **Calm faces only,** the whole head and shoulders with space around them, on white. Show personality in the design, not in a passing expression: a frown,
     sweat or tears on the picked face come back in every picture after it. With Animagine, add `--avoid "frown, angry, furrowed brow"`.
   - **Decide skin, hair and clothes now,** and put them in the words before you draw. With Animagine, a word added after the pick can
     change the face.
   - **One drawing style for the whole cast,** the same style words in every prompt. It is hard to change later.
   - **Big, simple marks,** two or three (hair shape, one plain piece of clothing). No badges, buckles, patterns or small
     accessories: the model can't repeat them. If the person wants one, say so before drawing.

         kit choices 2-characters/girl-choices-1.png 2-characters/girl-a-202.png 2-characters/girl-b-202.png ...

2. **Look at all of them together before you show them.** If two could be mistaken for each other, or a choice wouldn't matter to
   the story, replace it. Redraw a design once if it came out wrong; if it is still wrong, change the idea. A redraw
   needs a new name (`girl-b2`), because pictures are never overwritten. Keep what the story or
   the person has already decided.
3. **The person picks** by letter, mixes ("B's hair, F's eyes") or asks for new ones. Say in one line who each one is, and which
   you recommend.
4. **Draw what the storyboard needs** of the picked one, and no more. Write the design as fixed words in `characters.json` and use
   them unchanged in every prompt. How to keep the face depends on the model:
   - **Animagine** keeps it by the same seed, size and words: change only the feeling. Another size or framing is another drawing,
     so a full body shows the same design but not quite the same face. Draw one only if a panel needs it, and put words for trousers and
     shoes in that prompt alone; in a close-up they can change the face.
   - **klein** draws it from the picture: first the full body from the picked face, then each feeling from the full body.
5. **Make the sheet** and ask for approval:

         kit sheet characters.json 2-characters/girl-sheet-1.png Girl

**For the next character, start again from their role.** Design them to stand apart from the characters already chosen, and don't
reuse the kinds of people you offered before, picked or not. When all are approved, show everybody together (`kit sheet` without a
name): could a reader mix up any two?

Draw animals once per feeling, alone: on white, or, with Animagine, on green (`(green background:1.3)`) if they are white themselves.

**The sheet is for people, not for the model.** Use it to agree on the character, to check every panel against, and as a store of
drawings to cut out and paste.

## 4. Panels

**Purpose:** draw each panel of the storyboard, and check that the pictures tell the story without words. Don't skip the check.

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
count. If they can't follow it, go back to the storyboard. Go on when the person says they can follow it.

## 5. Final pictures

**Purpose:** make each panel one finished picture.

A pasted cat looks like a sticker. Paste it, then let the model redraw the whole panel a little; faces and poses stay,
and light, shadows and edges become one picture:

    kit rough page.json 4-final/rough-2.png 4-final/collages
    kit draw --from 4-final/collages/panel-1.png --strength 0.3 --out 4-final --name p1 --prompt "..." --seeds 202

Name everything in the panel in the prompt, the pasted things too. A redraw takes as long as a new picture. Start at 0.3. Go to 0.45 for crude shapes such as a
quick cloud. A white character pasted into a dark scene stays too white: tint the cut-out with the scene's light first. Paste very small things after the redraw. A redraw can soften an expression or add something odd in the
background, so compare it closely with the collage, faces first. If only one spot is wrong, put that spot back from the
collage with `kit patch`. When nothing was pasted, use the picture as it is. Show the person
all the final pictures before you build the page.

## 6. Page

**Purpose:** build the page in MangaLoft, with everything still movable.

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
- Give ordinary speech `maxFontSize` 12 yourself: MangaLoft 1.3 goes up to 32 without it. Go larger only for shouting.

Render the page and every panel up close. Check: can it be followed; one hairstyle per person; the reading order;
spelling; the smallest words; nothing important cut off. Tell the person plainly what is wrong, what you fixed, and
what the model can't do. Then let them edit it: everything is still movable.
