# Install

[日本語](INSTALL.ja.md)

For a Mac with Apple silicon (M1 or later). Allow about 10 GB of free disk space: about 7 GB for the image model and
2 GB for ComfyUI. It takes about half an hour, most of it waiting for the model.

> **Tried on 2026-12-26** on a MacBook Pro (M1 Max, 32 GB) that already had Apple's tools and Homebrew: no problems, 20
> minutes plus reading. A brand-new Mac hasn't been tried. If a step fails, please tell us which.

You can type these into Terminal yourself, or ask your agent: *"Read SETUP.md and install what is missing. Ask me
before each download."*

**New to Terminal?** It is an app: press Command-Space, type *Terminal*, press Return. Paste one block at a time and press
Return. A command has finished when the line ending in `%` comes back. To go to a folder, type `cd ` with a space after
it, drag the folder from Finder into the window, and press Return.

## 1. Tools

Apple's command line tools give you `git` and `python3`. If they are missing, this opens Apple's installer:

    xcode-select --install

[uv](https://docs.astral.sh/uv/getting-started/installation/) runs the kit's Python scripts:

    curl -LsSf https://astral.sh/uv/install.sh | sh

Close Terminal and open it again.

## 2. ComfyUI, the program that runs the model

    git clone --depth 1 https://github.com/Comfy-Org/ComfyUI.git ~/ComfyUI
    cd ~/ComfyUI
    uv venv --python 3.12
    uv pip install torch torchvision torchaudio
    uv pip install -r requirements.txt

Start it, now and every time you want to draw:

    cd ~/ComfyUI && .venv/bin/python main.py

The first start takes about a minute. Yellow warnings are normal, even one that says "assuming Nvidia". When it says to
open <http://127.0.0.1:8188>, it is ready.

**Leave that window open, and open a new one (Command-N) for everything else.** Commands typed into ComfyUI's window do
nothing. Press Control-C there to stop it. After a restart of the Mac, start it again with the same line.

*Prefer an ordinary app?* [Comfy Desktop](https://docs.comfy.org/installation/desktop/macos) is easier to install, but
we haven't tried it with this kit. If its address isn't `http://127.0.0.1:8188`, add `--server ADDRESS` to `draw.py`
and `check.py`.

## 3. The image model

Read the [model's page](https://huggingface.co/cagliostrolab/animagine-xl-4.0) and its licence first. Then download one
file, `animagine-xl-4.0-opt.safetensors` (6.94 GB), either from the page's **Files** tab or with:

    curl -L -C - -o ~/ComfyUI/models/checkpoints/animagine-xl-4.0-opt.safetensors.part \
      https://huggingface.co/cagliostrolab/animagine-xl-4.0/resolve/main/animagine-xl-4.0-opt.safetensors

It belongs in `~/ComfyUI/models/checkpoints`. Expect 15 minutes or more, and keep the Mac awake.
If the download stops, run the same command again; it continues. To check that the file is complete:

    shasum -a 256 ~/ComfyUI/models/checkpoints/animagine-xl-4.0-opt.safetensors.part

The answer should start with `6327eca98bfb6538`. Then take `.part` off the name. ComfyUI doesn't see the file until
you do, so a half-finished download can't be used by mistake:

    cd ~/ComfyUI/models/checkpoints && mv -n animagine-xl-4.0-opt.safetensors.part animagine-xl-4.0-opt.safetensors

### Optional: a second model that keeps characters the same

[FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) can look at a picture of your character and
draw the same person again ([its guide](models/flux-2-klein-4b/GUIDE.md)). It needs 16 GB more disk space, in three files:

| File | Size | From | Into `~/ComfyUI/models/` | SHA-256 starts with |
|---|---|---|---|---|
| `flux-2-klein-4b.safetensors` | 7.75 GB | [the model's page](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/tree/main) | `diffusion_models` | `ec3d4e733a771f61` |
| `qwen_3_4b.safetensors` | 8.04 GB | [Comfy-Org](https://huggingface.co/Comfy-Org/flux2-klein-4B/tree/main/split_files/text_encoders) | `text_encoders` | `6c671498573ac2f7` |
| `flux2-vae.safetensors` | 0.34 GB | [Comfy-Org](https://huggingface.co/Comfy-Org/flux2-klein-4B/tree/main/split_files/vae) | `vae` | `868fe7b343cc8f3a` |

Check each one with `shasum -a 256`, restart ComfyUI, then run `./kit check --model flux-2-klein-4b`.

### Optional: a fast model for black and white ink

[Anima Turbo](https://huggingface.co/circlestone-labs/Anima) draws strong black and white manga in half the time ([its guide](models/anima-turbo/GUIDE.md)).
**Read its licence first: the model is for non-commercial use only,** although the pictures you make may be sold. It needs 5.6 GB, in three files:

| File | Size | From | Into `~/ComfyUI/models/` | SHA-256 starts with |
|---|---|---|---|---|
| `anima-turbo-v1.2.safetensors` | 4.18 GB | [the model's page](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/diffusion_models) | `diffusion_models` | `61399914175858db` |
| `qwen_3_06b_base.safetensors` | 1.19 GB | [the model's page](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/text_encoders) | `text_encoders` | `cd2a512003e2f9f3` |
| `qwen_image_vae.safetensors` | 0.25 GB | [the model's page](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/vae) | `vae` | `a70580f0213e6796` |

Check each one with `shasum -a 256`, restart ComfyUI, then run `./kit check --model anima-turbo`.

## 4. MangaLoft

Get [MangaLoft](https://mangaloft.org) for Mac, open it, and switch on AI agent access in its Settings.

## 5. Script tools and check

Go to this kit's folder (`cd `, then drag it into the window) and run:

    uv sync
    python3 scripts/check.py

The first line downloads the three packages the scripts share, about 30 MB. The second lists what is ready and what is
missing, and changes no settings. The first check can take a few minutes, because macOS inspects the new packages. When it says **Ready**, go to [TUTORIAL.md](TUTORIAL.md).

## Remove it

Delete `~/ComfyUI`; the model is inside it. `uv cache clean` removes the packages uv kept. `uv` itself can stay.

Light redraws (`draw.py --from`) and reference pictures (`--like`) leave copies of your pictures in `~/ComfyUI/input`, named `mangaloft-kit-…`. Delete them
whenever you like.
