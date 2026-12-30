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
  for them. It goes off each time MangaLoft starts, and by itself after 32 hours. You need it only for step 5, so go on
  with the story meanwhile, and ask again before step 5 if it is still off.
- **Something isn't installed:** follow `SETUP.md`.

**Two folders.** This kit is the toolbox: read it, don't change it. Each manga has its own folder, and you work there. In the
commands below, `kit` means the file `kit` in this kit's folder, for example `~/.mangaloft/local-production-kit/kit`. Run it from the
manga's folder.

Run small scripts of your own with `kit run scripts/my-script.py`. They then share the kit's environment (numpy, pillow,
scipy); a new environment for each script can hang for minutes on a Mac.

## Which model

| | **Anima Turbo with its add-on** | FLUX.2 klein 4B | Anima Turbo, then klein | Anima Turbo alone | Animagine XL 4.0 |
|---|---|---|---|---|---|
| Choose it for | **our first choice for black and white:** strong ink, and the same clothes and hair. Experimental: one finished page | color; quiet scenes, two people talking | strong ink, when Anima got a costume badly wrong | the fastest black and white; simple costumes | light, magic, mood; one character, or one and an animal |
| Faces and clothes | clothes and hair stay the same, faces change a little | stay close to the sheet | big mistakes corrected, small ones stay | clothes drift between panels | drift between panels |
| It reads | tags and sentences, and one or two pictures of the characters | sentences, and pictures of the characters | words, then pictures of the characters | tags and sentences | tags |
| Commercial use of the model | **no** | see its guide | **no,** because of Anima | **no** | see its guide |

There is no default. `kit check` lists the models that are installed. Recommend one way for the story and **ask the person, as a question they can't miss**;
say the licence before they choose Anima. If only one model is installed, use that; don't make them download another. Write the choice in
`story.md`, then let this Mac remember it:

    kit use anima-turbo

From then on `kit draw` and `kit storyboard` use it without `--model`. For Anima then klein, remember `anima-turbo` and add `--model flux-2-klein-4b` where klein
draws. The add-on lets Anima look at the character sheets (`--like`). It is another project's program: ask before you install it. `kit check` shows whether it is there. If a manga's `story.md` names another model than `kit use` shows, follow `story.md` and add `--model` to every command.

**With Anima and its add-on,** read its guide. Draw the finished designs with Anima, then the other views and the feelings from the picked full body with `--like`, and the
storyboard's ink pictures too. The approved ink pictures are already the panels.

**With Anima, then klein:** Anima draws the scenes, klein corrects the people. Follow klein's way for the characters below. In step 3, draw each scene
with Anima in ink and give it to its panel as `"sketch"`; in step 4, klein redraws the approved ones. `models/anima-turbo/GUIDE.md` has the words for both.

**With klein,** read its guide and follow these differences:

- **Characters:** cast an actor, then try costumes. The picked full body is standing, arms down, calm, on white. That picture is the
  character's **reference**. Draw the other views and the feelings from it, one at a time, with `--like`.
- **Storyboard:** write each `draw` as a sentence, with the characters' fixed words in it. Don't use their pictures here: the
  reference's standing pose comes along and spoils poses such as a bow.
- **Panels:** finish each approved sketch with `--like`: the sketch first, then the characters in it, also when there are two. No
  cutting out and pasting. The guide has the prompt.

**With Anima alone,** read its guide. It works like Animagine: finished designs at once, fixed words, no
pictures of the characters unless its add-on is installed, and no `--avoid`; ask for a calm face in the prompt instead.

## The steps

| Step | You make | The person approves |
|---|---|---|
| 1. Story | `story.md` | what happens, and why it is worth telling; color, reading direction, model |
| 2. Characters | `1-characters/` | who they are and how they look, one at a time |
| 3. Storyboard | `2-storyboard/` | the structure, the layout, the poses and the words |
| 4. Panels | `3-panels/` | that the finished pictures alone tell the story |
| 5. Page | `4-page/` | the page, which they finish in MangaLoft |

Every step works the same way:

- **Loop:** make it quickly, look at it yourself, show it, ask what to change, make the next number. Never overwrite.
- **Ask simply:** one picture, one question, and what you recommend. Before anything slow, say how long it takes, and draw in
  the background.
- **"Go to the end":** if the person says so, go on without stopping, and stop only for something only they can do. Write in `story.md`
  that they asked for it; don't tick steps they didn't see.
- **Whole before parts:** fix what the reader wouldn't understand first, details last.
- **Go back, don't patch:** a problem belongs to the step that caused it. If the story fails in the panels, return to the storyboard.
  Then check the later steps again.
- **Write it down:** tick the approval in `story.md` only after the person says yes, with what they decided. A yes covers only what you
  asked: an OK to the panel order doesn't approve the pictures. If something else is still open, ask again. If you go back, untick it. A later agent must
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

Write the story in `story.md`, one line per panel: who is in it, what they feel and what we see.

**Ask these together with the story,** because every later step needs them, and recommend an answer: color or black and white; the language of
the words; left to right or right to left (left to right for English, unless the person says otherwise); which model or models, if there is a choice. The paper size can wait for step 5.

## 2. Characters

**Purpose:** settle who each character is and how they look, so the storyboard can show the real people.

Finish **one character at a time**, the main one first: choose, make the sheet, get the approval, then the next. If the person brings
a design, use it and start at the sheet.

**With klein, also after Anima, cast an actor first,** as for a film. A face is easier to judge without a costume, and the actor can become anybody:

1. **Audition.** Draw about six actors: really different people in age, face, hair and build, who could play many parts. All wear the
   same plain white T-shirt, with no role and no props. The person picks one, or asks for another shuffle.

       kit choices 1-characters/baker-audition-1.png 1-characters/actor-a-202.png 1-characters/actor-b-202.png ...

2. **Costume.** From the actor's picture, draw about four versions of the character: other outfits, another age, whatever the part
   could be. Full body, `--size tall`, so that the hat, the trousers and the shoes are chosen too. Say which you recommend and why. The person picks,
   mixes, or goes round again.

       kit choices 1-characters/baker-costumes-1.png --actor 1-characters/actor-a-202.png 1-characters/baker-v1-202.png ...

**With Anima alone or Animagine, choose the finished design at once,** because a word added after the pick can change the face. Draw about six designs for
this character: what kinds of people could play this role, and how would each change the story? Put skin, hair and clothes in the
words before you draw, and with Animagine add `--avoid "frown, angry, furrowed brow"`.

For every set of choices:

- **Real choices.** They differ in who they are, and it shows in the face, eyes, hair and build. Another seed of the same description
  is not another choice. Don't use a fixed list of types.
- **Calm faces only,** the whole head, hat too, with space around it, on white. A frown, sweat or tears on the picked face come back
  in every picture after it.
- **One drawing style for the whole cast,** the same style words in every prompt. It is hard to change later.
- **Big, simple marks,** two or three (hair shape, one plain piece of clothing). No badges, buckles, patterns or small
  accessories: the model can't repeat them. If the person wants one, say so before drawing.
- **The story's own time and place.** Name it in every costume prompt ("ancient Roman wool tunic, rope belt, laced sandals"), and check
  that clothes, shoes and fastenings suit it before you show the choices. Watch for modern-looking boots, belt buckles, T-shirts and zips.
- **Look at all of them together before you show them.** If two could be mistaken for each other, replace one. Redraw a wrong one once; if
  it is still wrong, change the idea. A redraw needs a new name (`girl-b2`), because pictures are never overwritten. Keep what the
  story or the person has already decided.
- Say in one line who each one is, with age and whether it is a man, a woman, a boy or a girl, and which you recommend. The person can mix: "B's hair, F's eyes".

**The sheet.** Write the design as fixed words in `characters.json`
and use them unchanged in every prompt, with the neckline or collar. Before you show a sheet, check that **the clothes are the same in every picture on it**;
a round neckline in one and a crossed collar in the next will change from panel to panel too. If the person changes a character later, change these words, the sheet, and every `draw` in
`storyboard.json` before you draw again.

- **klein:** every character with a name gets the same sheet, however small the part: front, side and back, standing, and about three feelings, the ones in the story's panel list first. Each is drawn from the picked full body;
  the guide has the words that work.
- **Animagine** keeps a face by the same seed, size and words: change only the feeling. Another size or framing is another drawing,
  so a full body shows the same design but not quite the same face. Draw one only if a panel needs it, and put words for trousers and
  shoes in that prompt alone; in a close-up they can change the face.

      kit sheet characters.json 1-characters/girl-sheet-1.png Girl

If the storyboard needs another feeling later, add it then. If the page is black and white, make everything pure gray with `kit gray` before you show it, and use
the gray copies from then on.

**For the next character, start again from their role.** Choose people who stand apart from the characters already chosen, and don't
reuse the kinds of people you offered before, picked or not. When all are approved, show everybody together (`kit sheet` without a
name): could a reader mix up any two? The sheet draws everybody at one height, so write in `story.md` who is taller.

Draw animals once per feeling, alone: on white, or, with Animagine, on green (`(green background:1.3)`) if they are white themselves.

**The sheet is for people, not for the model.** Use it to agree on the character, to check every panel against, and as a store of
drawings to cut out and paste.

## 3. Storyboard

**Purpose:** see the story as a whole and shape its structure, layout and pace, by trial and error while changes are cheap.
The image model sketches the page in rough pencil, with the approved characters. Put each character's fixed words in every
`draw`, but only for what the panel shows. In a close-up, leave out trousers, skirts and shoes, or the model draws the whole body to
show them. If they are in the picture, name them, or it invents jeans.

Fill in `storyboard.json` from `story.md`, with the reading direction (its settings are explained by `kit storyboard -h`), then sketch the page:

    kit storyboard storyboard.json 2-storyboard/storyboard-1.png

It takes about a minute a panel the first time, so tell the person first. Later pages redraw only the panels you changed. **Show the person sketched
pages only.** The guide shapes in `storyboard.json` are for the model; don't show them or talk about them.

The page shows clean sketches, with what happens and who says what in the notes beside them. There are no balloons yet; they come in
MangaLoft. Ask for empty space in the picture where the words will go.

Look at the whole first: does the story read from start to end, is anything missing or repeated, does the space given to
each moment match its weight? Then the parts: is everybody introduced, is the cause of each change visible, does everything the
story needs appear, is there room for the words in reading order? Say in the
prompt how tall people are beside each other, and close the eyes of somebody who bows, or they seem to look at something. Fix what fails before you show it.

Then look at every sketch at full size, beside the character sheets:

- **The right people:** correct what makes somebody look like another person, another age or another build, or changes the action or the
  meaning. klein copies it into the finished panel. Leave harmless differences in folds, shading and small accessories.
- **Hands and objects: count them,** against the story. If it says one melon in two halves, there must be two halves and nothing else. Fix a wrong thing the story
  depends on now; don't recommend keeping it. Also the number of hands and swords, the length of a sword, a hat that sits on the head. Is everybody there whom the words need?
- **Order:** where time or place changes between two panels, could a new reader follow it? If the pictures alone leave it unclear, plan a
  short caption ("One day", 「ある日」). Give it to its panel under `say`, by `caption`.
- **Room:** decide where every balloon and caption goes, and check that the space is really empty, away from faces and hands. Vertical Japanese needs a
  tall space, about a fifth of a half-width panel's width. If there is none, sketch again with the people lower or to one side.
  Write the places in `story.md`, by panel ("Panel 3: grandmother upper right, knight lower left"), and use them in step 5.

Show it, say in one or two sentences what you were trying to do, and ask what to change. Change the structure first (add, drop,
merge or reorder panels), then the sizes, then the poses. **With klein, the finished panel copies the sketch:** pose, framing, people, things and also the
expression. Get them right here, where a try costs one minute, not three. Only small differences in a face can wait.

You can correct a sketch yourself, for example by painting a rough shape or pasting a part from the sheet. Give the corrected picture
to its panel as `"sketch"`.

When there is a real choice, show versions together instead of describing them. A story of several pages is shown the same
way, all pages in order, and approved as a whole:

    kit storyboard a.json b.json 2-storyboard/compare-1.png

**Done when** the person approves the structure, the layout, the poses and the words. Write down what they chose in `story.md`.

## 4. Panels

**Purpose:** turn each panel of the storyboard into one finished picture, and check that the pictures tell the story without words.
Don't skip the check.

    kit draw --out 3-panels --name p1 --size strip --prompt "..." --seeds 202 505

What the person approved in the storyboard is what they get: who, how close, which pose, looking where.

- **klein** finishes the sketch itself (its guide, "From the sketch to the panel"). Draw one, and a second only if it is wrong. For
  one small mistake, correct that spot and leave the rest: a redraw makes new mistakes elsewhere.
- **Anima, then klein:** the approved ink picture is klein's `image 1`; klein corrects big mistakes in clothes. Small ones, such as a wrong collar, stay, and so do objects and hands: pick a picture where they are right.
- **Anima alone** can ink its own sketch, or its ink sketch is already the panel (its guide has both).
- **Animagine** can't look at the sketch. Describe what it shows, draw two versions and pick. To keep a face, room and pose, keep the
  seed and size and change one or two words. Draw small characters and animals alone, then cut them out:

      kit cutout cat.png cat-cut.png
      kit cutout cat.png cat-pink.png --recolor "#cd588c" "#ffc8de"
      kit cutout white-rabbit.png rabbit-cut.png --plain

Look at every picture yourself, beside its sketch. If you can't see pictures, say so and ask the person to choose. Then write
`page.json` (its format is at the top of `kit rough`) and build the page with no words:

    kit rough page.json 3-panels/rough-1.png

**If something was pasted,** it looks like a sticker. Let the model redraw the whole panel a little; faces and poses stay, and light,
shadows and edges become one picture:

    kit rough page.json 3-panels/rough-2.png 3-panels/collages
    kit draw --from 3-panels/collages/panel-1.png --strength 0.3 --out 3-panels --name p1-final --prompt "..." --seeds 202

Name everything in the panel in the prompt, the pasted things too. Start at 0.3. Go to 0.45 for crude shapes such as a quick cloud. A
white character pasted into a dark scene stays too white: tint the cut-out with the scene's light first. Paste very small things after
the redraw. A redraw can soften an expression or add something odd in the background, so compare it closely with the collage, faces
first. If only one spot is wrong, put that spot back from the collage with `kit patch`. Then build the page with no words again.

**The check:** ask someone who doesn't know the story how many characters there are, and what happens in each panel. The person you
work with, a friend, or a fresh agent that sees only the picture. You know the story, so your own opinion doesn't
count. If they can't follow it, go back to the storyboard. A silent panel must be clear from the faces alone.

**Done when** the person can follow the page and is happy with the pictures.

## 5. Page

**Purpose:** build the page in MangaLoft, with everything still movable.

Start with an empty folder, so the document stays in the project:

    mkdir 4-page/my-story.mangaloft && open -a MangaLoft 4-page/my-story.mangaloft

Then run `kit mangaloft call read_guide` and follow it: settings (ask about the paper, and confirm it by its exact name in MangaLoft, such as
"B4 Commercial Manga", because "magazine size" can mean B4 or B5; color and reading direction are in `story.md`), panels, one picture layer and one lettering layer per panel, balloons, tails. Notes that save time:

- Set the settings before anything else; they are fixed once the document has content.
- A new document has six pages. Move the extra ones to Trash **from the last page backwards**.
- Crop each picture to its panel's shape first with `kit crop`; it also keeps the file under 700 KB.
- A redrawn panel is one picture. Keep a character on its own layer only if the person wants to move it later.
- Add surprise marks and sound effects in MangaLoft, not in the picture. For a big sound in a narrow space, type is too wide: draw the
  letters as shapes with `draw`, tall and jagged, and group them. They can be moved and resized, but not retyped.
- Balloons go near the speaker with a short tail, and never over a face or the thing the panel is about. A tail starts from the middle of
  the balloon and may cross a head; give `add_tail` a `head` point nearer the speaker's side.
- Two lines in a small balloon look loose: try `linePitch` 0.85 to 0.95.
- Give ordinary speech `maxFontSize` 12 yourself: MangaLoft 1.3 goes up to 32 without it. Go larger only for shouting.

Render the page and every panel up close. Check: can it be followed; one hairstyle per person; the reading order;
spelling; the smallest words; nothing important cut off. Then ask a fresh reader again, now with the words, without telling them the reading
direction: in which order did you read the panels and balloons, and what happens? If they hesitate, first
move a balloon. After any move or mirroring, correct the places in `story.md`. If the panel layout has to change, return to step 3 for approval. A new caption or other words change what the person approved, so propose them and wait for a yes; then update
`story.md` and `storyboard.json`, and check the page again. Tell the person plainly what is wrong, what you fixed, and
what the model can't do. Then let them edit it: everything is still movable. A picture of the page:

    kit mangaloft call render_page '{"documentId": "...", "index": 0}' --save 4-page/my-story.png

**A translation** goes into the same document, over the same pictures: add the language with `set_document_settings`, tag the first language's lettering layers with
`set_layer_languages`, and put the new words on layers of their own with that language's tag. Keep a copy of the approved document first. **Ask about the reading direction again:**
readers of Japanese expect right to left. Another direction needs a new document with the panels and balloons arranged again. Don't mirror the pictures: a kimono would close
the wrong way.

At the end, ask the person to save with ⌘S, close the document and open it again: are the pictures, balloons and words still there, and editable?
