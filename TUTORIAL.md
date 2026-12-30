# Tutorial: make "The Strongest Knight"

[日本語](TUTORIAL.ja.md)

![The finished page](examples/strongest-knight/finished.jpg)

This six-panel page was made on 2026-12-29 with Claude Code, FLUX.2 klein 4B and MangaLoft, on a Mac mini with an M4 Pro and 64 GB of
memory. It took a little over three hours from the first faces to the finished page, in English and Japanese. The person chose and commented; the agent did the rest. Your pictures will be different. Use your own story.

**You need [FLUX.2 klein](INSTALL.md#flux2-klein-keeps-characters-the-same) to follow it exactly.** With only Animagine, the steps are the same,
but some work differently: see [With Animagine](#with-animagine) below.

Boxes marked **Say** are examples of what you type to your agent. **Behind it** shows some of the commands from our own
production, for readers who want to know what the agent does. They use files made along the way, so they are not a complete sequence to run by hand.

The agent stops after each step and asks you:

| Step | What you get | What you check |
|---|---|---|
| 1. Story | `story.md` | which story, color, reading direction, model |
| 2. Characters | `1-characters/` | who they are and how they look, one at a time |
| 3. Storyboard | `2-storyboard/` | the story, the layout, the poses and the words |
| 4. Panels | `3-panels/` | can the page be followed without words? |
| 5. Page | `4-page/` | the page, which you finish in MangaLoft |

In a hurry? Say `go to the end` at any point. The agent then goes on without asking.

## Before you start

Follow [INSTALL.md](INSTALL.md). Then, with ComfyUI and MangaLoft open, run this in the kit's folder. It should say **Ready**, and
it lists the image models you have:

    ./kit check

Make an empty folder for your manga and start your agent there. With Codex, open that folder in the app.

    mkdir -p ~/Documents/strongest-knight && cd ~/Documents/strongest-knight
    claude

The kit stays where it is. If the agent asks whether it may read the kit's folder, allow it.

## 1. Choose a story

**Say** (with the place where you put the kit)

```
Read ~/.mangaloft/local-production-kit/AGENTS.md and make a one-page manga with me.
Suggest three stories that suit the model, and wait for me to choose.
```

We chose this one, in black and white, left to right, with klein:

1. A giant knight strides home from a victory. His tiny grandmother waves at the door.
2. At the table, he can't open a jar of pickles.
3. He tries his sword, then his hammer. The jar wins.
4. His grandmother reaches for the jar.
5. Pop. It opens. He can't believe it.
6. He kneels before her as if she were his queen.

The joke works without words, and nobody can mix up the people: one is huge and black, the other tiny and white. klein suits it, because
the knight is in every panel.

**Behind it:** `kit new` fills the folder. The story and everything you approve are written in `story.md`, so you can stop here and
carry on another day: start your agent in the same folder.

## 2. Cast the characters

One character at a time. Here is the knight.

**First the actor.** The agent draws about six different people in the same white T-shirt. Without a costume, you look only at the face.

![Six actors](examples/strongest-knight/actors.jpg)

**Say**

```
C
```

None of them right? Say `show me six other people`.

**Then the costume.** The same actor, dressed in different ways:

![The actor and four versions of the knight](examples/strongest-knight/costumes.jpg)

**Say**

```
B
```

You can also mix: `B's armor with D's fur collar`. Plain clothes in one strong tone are the easiest to keep the same in every panel.

**Then the sheet.** Front, side, back, and the feelings the story needs:

![The knight's sheet](examples/strongest-knight/sheet.jpg)

Check that it is the same person everywhere, and that the feelings from your story are there.

**Say**

```
Good. Go on with the next character.
```

**Behind it:** each picture is drawn from the one you picked, with `--like`. `kit` is the file `kit` in the kit's folder; by hand, type its whole
place, such as `~/.mangaloft/local-production-kit/kit draw ...`.

    kit draw --model flux-2-klein-4b --like 1-characters/knight-actor-c-202-gray.png --size tall --out 1-characters --name knight-v2 --seeds 202 \
      --prompt "The same man from the reference image, now dressed as a giant black knight in plain solid black plate armor with thin white
      highlights, huge round shoulder plates, and a long plain white cape hanging from his shoulders down to his ankles. No helmet, bare head.
      Full body from head to shoes, standing straight, facing the viewer. Both arms hang down at his sides, empty hands. The whole figure is
      visible with space above and below. Keep his age of about 45, giant big round heavy body, chubby cheeks, bushy full black beard, thick
      black eyebrows, bulbous nose and curly black hair exactly as in the reference. Calm face. Black and white Japanese manga illustration,
      crisp ink lines, solid blacks, light grey screentone, no color, plain white background."
    kit gray 1-characters/knight-v2-202.png
    kit sheet characters.json 1-characters/knight-sheet-1.png Knight

Don't leave out the sentence that starts with `Keep`. In another page, without it, a plump baker of 65 became a slim young woman.

klein leaves a little color in black and white pictures. `kit gray` takes it out.

## 3. Read the storyboard

![The storyboard](examples/strongest-knight/storyboard.jpg)

The image model sketches the whole page with your characters. The words are in the notes at the side; balloons come later, in MangaLoft.

This is the best place to change things, because **the finished panels copy these sketches**: the poses, the distances, and the faces too. Look for:

- Does the story read from start to end?
- Is everybody introduced, and do you see why each thing happens?
- Is there empty space for the words?
- Is the feeling on each face right?

The picture above is our second version. In the first, the knight was going bald and the kitchen was modern. Three things still bothered us:

**Say**

```
Panel 3: the broken sword looks like a kitchen knife. Make it a long sword snapped in two.
Panel 4: he looks angry at her. He should look worn out.
Panel 6: a fist on his heart, like a knight's oath.
The rest is good.
```

klein changed the face at once, but not the sword or the pose. The agent then snapped the sword with a small script, and drew the kneeling
knight alone and placed him in the sketch. When asking twice doesn't help, ask for another way.

**Behind it:** the panels, poses and words are in `storyboard.json`. Only the panels you change are drawn again.

    kit storyboard storyboard.json 2-storyboard/storyboard-1.png --model flux-2-klein-4b

## 4. Finish the panels

klein gets the sketch and the characters' pictures, and draws the finished panel. That takes two to three minutes each.

![A sketch, and the finished panel](examples/strongest-knight/sketch-to-panel.jpg)

Then the agent puts them on a page without words:

![The page without words](examples/strongest-knight/rough.jpg)

**Show it to somebody who doesn't know the story,** and ask what happens in each panel. We asked a second agent that saw only an earlier
version of this page. It understood the story and the joke, but noticed that in panel 1 the grandmother was waving at her own door. We turned her around:

![Before, she waves at the door; after, at the knight](examples/strongest-knight/turned-around.jpg)

Only that spot was changed. Drawing the whole panel again would have made new mistakes somewhere else.

**Say**

```
I can follow the story, and I'm happy with the pictures. Go on to the page.
```

**Behind it**

    kit draw --model flux-2-klein-4b --like 2-storyboard/edits/p4-tired-202.png 1-characters/knight-v2-202-gray.png \
      1-characters/granny-v1-202-gray.png --size wide --out 3-panels --name p4 --seeds 202 \
      --prompt "Redraw image 1 as a clean finished picture, with exactly the same poses, faces, feelings, framing and places. ..."
    kit rough page.json 3-panels/rough-1.png

[klein's guide](models/flux-2-klein-4b/GUIDE.md) has the whole prompt.

## 5. Finish it in MangaLoft

**Say**

```
Build the page in MangaLoft: B5 Doujinshi, black and white, left to right.
The words are in story.md. Make the sounds big and heavy.
```

Check the words in `story.md` first: they go on the page exactly as they are written there.

The same pictures can speak another language. For [our Japanese page](examples/strongest-knight/finished-ja.jpg), the agent mirrored every picture, so it reads from
right to left. That works because there is no writing in the pictures.

Panels, pictures, balloons and words are separate objects. Now it's your turn:

- move a balloon, or make it bigger;
- change the words;
- draw a sound effect by hand;
- draw on top with a pen.

A little work by hand is what makes the page look like yours.

At the end, save with ⌘S, close the document and open it again. Check that the pictures, balloons and words are still there and can be edited.

## With Animagine

Animagine reads words only. It can't look at a sketch or at a picture of your character.

- **Characters:** no actors and costumes. You choose from about six finished designs, and the sheet shows mostly feelings.
- **Panels:** the agent describes the sketch in words, draws two versions of each panel, and you or the agent pick one. Clothes and faces change a little from panel to panel.
- **Two characters together:** each is drawn alone, pasted into the picture, and then the whole picture is redrawn lightly:

![Drawn alone, pasted, lightly redrawn](examples/a-little-rain/paste-and-redraw.jpg)

Choose a story with one person, or one person and an animal. These pages were made that way: [A Little Rain](examples/a-little-rain/finished.jpg) and
[The Rabbit That Bit the Moon](examples/moon-rabbit/finished.jpg) (in Japanese). [TIPS.md](TIPS.md) helps most with this model.

## If something goes wrong

| What you see | Try |
|---|---|
| "ComfyUI isn't answering" | Start ComfyUI and wait until its page opens |
| "ComfyUI refused the recipe" | A model file is missing or has another name. `./kit check --model NAME` says which |
| "MangaLoft isn't answering" | Open MangaLoft and switch on AI agent access. It goes off each time MangaLoft starts |
| The agent can't reach either one | Its sandbox may block this computer's own addresses. Allow it when it asks |
| "No model chosen yet" | Run `./kit use NAME` once in the kit's folder, for example `./kit use flux-2-klein-4b` |
| The agent didn't ask which model | Tell it: `use klein` |
| "isn't empty. Start in a new folder." | `kit new` needs an empty folder. Make a new one and start there |
| A finished panel has the wrong pose or face | Correct the sketch, not the panel |
| "The background isn't plain white" | Draw the character again; add `simple background, white background` |
| A picture is over 700 KB | Use `kit crop`; it cuts the picture to the panel's shape and keeps it small |
| The character looks like someone else | With klein, use the approved picture with `--like`. With Animagine, see [TIPS.md](TIPS.md), "Design characters the model can repeat" |

Then try your own story, and tell us what broke.
