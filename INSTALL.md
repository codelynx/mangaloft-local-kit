# Install

[日本語](INSTALL.ja.md)

For a Mac with Apple silicon (M1 or later). Allow 2 GB of free disk space for ComfyUI, and 6 to 22 GB for the image models you
choose in step 3. It takes about half an hour, most of it waiting for the model.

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

*Prefer an ordinary app?* [Comfy Desktop](https://docs.comfy.org/installation/desktop/macos) is easier to install, and
one finished page was made with it. Its folders are different (see the end of the Anima part in step 3). If its address isn't `http://127.0.0.1:8188`, add `--server ADDRESS` to `draw.py`
and `check.py`.

## 3. The image models

Choose first, and install only what you choose. You can add another later.

| Choice | Download | Good to know |
|---|---|---|
| **Anima Turbo with its add-on** | 5.8 GB | our recommendation for black and white: strong ink, and clothes and hair stay the same. Experimental; the add-on is another project's program. **Non-commercial use only** |
| FLUX.2 klein alone | 16 GB | faces and clothes stay close to the sheet; calmer pictures |
| Anima Turbo and FLUX.2 klein | 22 GB | Anima's strong ink, and klein to correct big costume mistakes. **Non-commercial use only,** because of Anima |
| Anima Turbo alone | 5.6 GB | fastest and smallest; clothes change between panels. **Non-commercial use only** |
| Animagine XL 4.0 | 6.9 GB | light and mood; faces and clothes change between panels |

Tried with 64 GB of memory; Anima, also with its add-on, with 32 GB too.

### Anima Turbo: fast black and white ink

[Anima Turbo](https://huggingface.co/circlestone-labs/Anima) draws strong black and white manga in half the time ([its guide](models/anima-turbo/GUIDE.md)).
**Read its licence first: the model is for non-commercial use only,** although the pictures you make may be sold. It needs 5.6 GB, in three files:

| File | Size | From | Into `~/ComfyUI/models/` | SHA-256 starts with |
|---|---|---|---|---|
| `anima-turbo-v1.2.safetensors` | 4.18 GB | [the model's page](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/diffusion_models) | `diffusion_models` | `61399914175858db` |
| `qwen_3_06b_base.safetensors` | 1.19 GB | [the model's page](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/text_encoders) | `text_encoders` | `cd2a512003e2f9f3` |
| `qwen_image_vae.safetensors` | 0.25 GB | [the model's page](https://huggingface.co/circlestone-labs/Anima/tree/main/split_files/vae) | `vae` | `a70580f0213e6796` |

Check each one with `shasum -a 256`, restart ComfyUI, then run `./kit check --model anima-turbo`.

**The add-on (optional, experimental): let Anima look at your characters.** An add-on for ComfyUI, [Ref Adapter v2](https://github.com/ArcAnima/ComfyUI-Anima-Ref-Adapter), keeps
clothes more alike from panel to panel. It is a young project by other people, and its program runs on your Mac, so install it only if you want that. Its file (0.18 GB) is
for non-commercial use, like Anima. This is the version we tried, with ComfyUI 0.34.0 and 0.31.1:

    cd ~/ComfyUI/custom_nodes && git clone https://github.com/ArcAnima/ComfyUI-Anima-Ref-Adapter && cd ComfyUI-Anima-Ref-Adapter && git checkout f02d54dd34593b4d4ce27b38de2a996049aeac58

Then download `anima_ref_adapter_v2_r64.safetensors` from [its page](https://huggingface.co/ElectronGirl/anima-ref-adapter/tree/main) into `~/ComfyUI/models/loras`
(SHA-256 starts with `71dda6079e18d354`) and restart ComfyUI. `./kit check --model anima-turbo` then shows the add-on.

*With Comfy Desktop* the folders are different. On the Mac we tried, the add-on's program went into `~/ComfyUI-Installs/NAME/ComfyUI/custom_nodes` (NAME is your installation's
name) and its file into `~/ComfyUI-Shared/models/loras`. Look for those folders first, and use them instead of `~/ComfyUI` above.

### FLUX.2 klein: keeps characters the same

[FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) can look at a picture of your character and
draw the same person again ([its guide](models/flux-2-klein-4b/GUIDE.md)). It needs 16 GB, in three files:

| File | Size | From | Into `~/ComfyUI/models/` | SHA-256 starts with |
|---|---|---|---|---|
| `flux-2-klein-4b.safetensors` | 7.75 GB | [the model's page](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/tree/main) | `diffusion_models` | `ec3d4e733a771f61` |
| `qwen_3_4b.safetensors` | 8.04 GB | [Comfy-Org](https://huggingface.co/Comfy-Org/flux2-klein-4B/tree/main/split_files/text_encoders) | `text_encoders` | `6c671498573ac2f7` |
| `flux2-vae.safetensors` | 0.34 GB | [Comfy-Org](https://huggingface.co/Comfy-Org/flux2-klein-4B/tree/main/split_files/vae) | `vae` | `868fe7b343cc8f3a` |

Check each one with `shasum -a 256`, restart ComfyUI, then run `./kit check --model flux-2-klein-4b`.

### Animagine XL 4.0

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

### Tell the kit

The kit has no default model. Name the one it should draw with; it remembers. For Anima, with its add-on or with klein, name Anima:

    ./kit use anima-turbo

The other names are `flux-2-klein-4b` and `animagine-xl-4.0`. `./kit use` alone shows your choice.

## 4. MangaLoft

Get [MangaLoft](https://mangaloft.org) for Mac, open it, and switch on AI agent access in its Settings.

## 5. Script tools and check

Go to this kit's folder (`cd `, then drag it into the window) and run:

    uv sync
    python3 scripts/check.py

The first line downloads the three packages the scripts share, about 30 MB. The second, the same as `./kit check`, lists what is ready and what is
missing, and changes no settings. The first check can take a few minutes, because macOS inspects the new packages. When it says **Ready**, go to [TUTORIAL.md](TUTORIAL.md).

## Remove it

Delete `~/ComfyUI`; the model is inside it. `uv cache clean` removes the packages uv kept. `uv` itself can stay.

Light redraws (`draw.py --from`) and reference pictures (`--like`) leave copies of your pictures in `~/ComfyUI/input`, named `mangaloft-kit-…`. Delete them
whenever you like.
