# MangaLoft Local Kit (experimental)

[日本語](README.ja.md)

Make a one-page manga with an image model on your own computer, an AI agent, and [MangaLoft](https://mangaloft.org).

- **The agent** (your "harness": Codex, Claude Code, or another) plans the page and runs the scripts.
- **The local model** draws the pictures, through ComfyUI. No picture leaves your computer.
- **MangaLoft** holds the page: panels, pictures, balloons and words stay separate, so you can keep editing.

This kit is for trying things. It has limits, and it says so. If you want the smoother way, use the
[MangaLoft Production Kit](https://github.com/codelynx/mangaloft-production-kit) with ChatGPT.

## What you need

Let your agent do it: *"Read SETUP.md in this kit and set it up on this Mac. Ask me before each download."*
By hand, step by step: [INSTALL.md](INSTALL.md).

| | Tried with |
|---|---|
| A Mac with Apple silicon | M4 Pro, 64 GB: about 90 seconds a picture. M1 Max, 32 GB: about 75 seconds, with no lag in other apps. **16 GB or less isn't tested, and may struggle.** |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI), running | 0.34.0 and 0.50.0 |
| A model it can use | [Animagine XL 4.0](https://huggingface.co/cagliostrolab/animagine-xl-4.0), the "opt" file, 6.9 GB, in ComfyUI's `models/checkpoints` |
| Optional: [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), which keeps a character's face and clothes the same | 16 GB more, see [INSTALL.md](INSTALL.md). Tried on the M4 Pro only |
| Optional: [Anima Turbo](https://huggingface.co/circlestone-labs/Anima), fast black and white ink. **The model is for non-commercial use only** | 5.6 GB more, see [INSTALL.md](INSTALL.md). Tried on the M4 Pro only |
| MangaLoft for Mac, with AI agent access switched on in its Settings | 1.4.0 |
| [uv](https://docs.astral.sh/uv/) and Python 3 | for the scripts |
| An agent that can read files and run commands | see [HARNESSES.md](HARNESSES.md) |

![The Strongest Knight](examples/strongest-knight/finished.jpg)

## Make your first page

New to this? Follow [TUTORIAL.md](TUTORIAL.md), which shows how the page above was made. [TIPS.md](TIPS.md) says what
to avoid.

Make an empty folder for your manga, and start your agent there:

```
mkdir -p ~/Documents/my-first-manga && cd ~/Documents/my-first-manga
claude
```

(With Codex, open that folder in the app.) Then paste this, with the place where you put the kit:

```
Read ~/mangaloft-local-kit/AGENTS.md and make a one-page manga with me.
Suggest three stories that suit the model, and wait for me to choose.
Show me the characters and the storyboard before you draw any panels.
```

You approve each step: story, characters, storyboard, panels without words. Then you finish the page in MangaLoft.

## What a manga folder looks like

The agent fills it in with `kit new`. The kit stays outside and isn't changed. Next time, just open this folder: its
`AGENTS.md` tells any agent where the kit is and to carry on where you stopped.

```
my-first-manga/
  AGENTS.md         where the kit is, for the agent (CLAUDE.md points to it)
  story.md          the story, the words, what you approved
  characters.json   who each character is, their fixed words and chosen drawings
  storyboard.json   panels, poses and words
  page.json         which picture goes in which panel
  1-characters/     auditions, costumes, a sheet for each character
  2-storyboard/     the storyboard
  3-panels/         the finished pictures and the page without words
  4-page/           the MangaLoft document
  scripts/          anything the agent wrote for this page only
```

Every picture also has a `.json` beside it with its exact recipe, so it can be drawn again.

## Make it yours

- **Tune a model:** edit `models/<model>/model.json`. No programming.
- **Add a model:** copy `models/_template`, then fill in its `model.json`, `workflow.json` and `GUIDE.md`.
- **Change how the agent works:** edit `AGENTS.md`. It is plain text.
- **Go your own way:** fork it.

`examples/strongest-knight` is the tutorial's page, and `examples/lighthouse-letter` another with two people; both were made with FLUX.2 klein.
`examples/a-little-rain` and `examples/moon-rabbit` were made with Animagine. `examples/sneezing-witch` shows one
story made twice: the version that failed, why, and the version that works.

## Licence

Scripts and settings: MIT. Guides and examples: CC BY 4.0. See [LICENSE.md](LICENSE.md).
