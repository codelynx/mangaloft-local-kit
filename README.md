# MangaLoft Local Kit (experimental)

[日本語](README.ja.md)

Make a one-page manga with an image model on your own computer, an AI agent, and [MangaLoft](https://mangaloft.org).

- **The agent** (your "harness": Codex, Claude Code, or another) plans the page and runs the scripts.
- **The local model** draws the pictures, through ComfyUI. No picture leaves your computer.
- **MangaLoft** holds the page: panels, pictures, balloons and words stay separate, so you can keep editing.

This kit is for trying things. It has limits, and it says so. If you want the smoother way, use the
[MangaLoft Production Kit](https://github.com/codelynx/mangaloft-production-kit) with ChatGPT.

## What you need

Step by step: [INSTALL.md](INSTALL.md).

| | Tried with |
|---|---|
| A Mac with Apple silicon | M4 Pro, 64 GB: about 90 seconds a picture. M1 Max, 32 GB: about 75 seconds, with no lag in other apps. **16 GB or less isn't tested, and may struggle.** |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI), running | 0.34.0 and 0.50.0 |
| A model it can use | [Animagine XL 4.0](https://huggingface.co/cagliostrolab/animagine-xl-4.0), the "opt" file, 6.9 GB, in ComfyUI's `models/checkpoints` |
| MangaLoft for Mac, with AI agent access switched on in its Settings | 1.4.0 |
| [uv](https://docs.astral.sh/uv/) and Python 3 | for the scripts |
| An agent that can read files and run commands | see [HARNESSES.md](HARNESSES.md) |

![A Little Rain](examples/a-little-rain/finished.jpg)

## Make your first page

New to this? Follow [TUTORIAL.md](TUTORIAL.md), which shows how the page above was made. [TIPS.md](TIPS.md) says what
to avoid.

Open this folder in your agent and paste:

```
Read AGENTS.md and make a one-page manga with me.
Suggest three stories that suit the model, and wait for me to choose.
Show me the wordless rough before you draw final pictures.
```

## Make it yours

- **Tune a model:** edit `models/<model>/model.json`. No programming.
- **Add a model:** copy `models/_template`, then fill in its `model.json`, `workflow.json` and `GUIDE.md`.
- **Change how the agent works:** edit `AGENTS.md`. It is plain text.
- **Go your own way:** fork it.

`examples/a-little-rain` is a finished page. `examples/sneezing-witch` shows one
story made twice: the version that failed, why, and the version that works.

## Licence

Scripts and settings: MIT. Guides and examples: CC BY 4.0. See [LICENSE.md](LICENSE.md).
