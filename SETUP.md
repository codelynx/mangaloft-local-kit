# Setup guide for the agent

You are setting up the MangaLoft Local Kit on this Mac for someone who may never have used Terminal.
Do the work yourself. Speak their language, in short plain sentences. Show results, not commands.

## Rules

- **Look first.** Install only what is missing. Never replace, move or delete something that is already there; the one exception is the kit's own folder, below.
- **Ask before each download**: its name, where it comes from, its size and where it goes. Wait for a yes.
- No `sudo`. Don't change security settings. Never ask for a password; Apple's own windows are for the person to fill in.
- If a step fails, say which one and what you will try. Don't work around a refusal.

## The kit's own folder

The kit belongs in `~/.mangaloft/local-production-kit`. If it is somewhere else and the person chose that place, leave it there and use that path below.
Before 2026-12-30 the folder was `~/.mangaloft/local-kit`. If only the old one exists, tell the person, then rename it (if you are also updating a ZIP kit, skip this and follow the ZIP step below):

    mv -n ~/.mangaloft/local-kit ~/.mangaloft/local-production-kit

If both exist, ask. A manga folder made before the change still names the old place in its `AGENTS.md`, and perhaps in its `scripts`: its scripts stop working
once the folder is renamed. Offer to correct them right away, or do it when you open the manga. Replace only the old kit folder's path with the new one, also where
a script builds it from parts, such as `".mangaloft" / "local-kit"`. Keep every other path, file name and line as it is, and ask if one is unclear.

**To update the kit,** ask first, then:

- **It has a `.git` folder:** `git pull --ff-only` in it. If git refuses, because files were changed, show them which ones and ask.
- **It came as a ZIP:** download the newest one, https://github.com/codelynx/mangaloft-local-kit/releases/latest/download/mangaloft-local-kit.zip, and
  unpack it in a new temporary folder. Rename the old kit, whichever of the two names it has, to `local-production-kit-old`, or another name if that is taken,
  and move the new one to `local-production-kit`, or to the place they chose. Delete nothing of theirs; your own temporary folder can go at the end.
  If the old kit has files they added, such as a model guide, or kit files they changed, tell them and offer to copy their additions into the new kit.

Then run `uv sync` (it may download about 31 MB, so name it when you ask) and `kit check` in it. If `kit check` says that no model is chosen yet, ask which of
the installed ones to use and run `kit use NAME`; drawing stops without one. ComfyUI, the image models, the chosen model and their manga are outside the kit, so they stay.

## 1. Look

Check these and show one short list: ready, or missing and how big it is.

- Apple silicon (`uname -m` says `arm64`), memory, free disk space. Stop on an Intel Mac. Below 32 GB of memory, say
  it hasn't been tested. Compare the free space with the models they choose, plus 5 GB; if it isn't enough, ask them to make room first.
- `git` and `python3` (`xcode-select -p`), and `uv` (also look in `~/.local/bin`).
- ComfyUI: does `http://127.0.0.1:8188` answer? Is there a `~/ComfyUI`? If not, ask whether they already have it
  somewhere else, and use that one. Everything below that says `~/ComfyUI` then means their folder.
- The model files named in INSTALL.md, step 3, in ComfyUI's `models` folder. `mdfind -name FILE` finds a copy that is already on this Mac;
  don't download it twice.
- MangaLoft 1.3 or later in `/Applications`.

## 2. Install what is missing, in this order

1. **Apple's command line tools:** `xcode-select --install`. They press Install in Apple's window. Wait until it's done.
2. **uv:** the official installer in INSTALL.md, step 1. Use `~/.local/bin/uv` until a new Terminal window finds it.
3. **ComfyUI** (about 2 GB): INSTALL.md, step 2.
4. **The image models.** There is no default. Show these choices, recommend one, and ask. Download only what they choose:

   | Choice | Download | Good to know |
   |---|---|---|
   | **Anima Turbo with its add-on** | 5.8 GB | our recommendation for black and white: strong ink, and clothes and hair stay the same. Experimental; the add-on is another project's program. **Non-commercial use only** |
   | FLUX.2 klein alone | 16 GB | faces and clothes stay close to the sheet; calmer pictures |
   | Anima Turbo and FLUX.2 klein | 22 GB | Anima's strong ink, and klein to correct big costume mistakes. **Non-commercial use only,** because of Anima |
   | Anima Turbo alone | 5.6 GB | fastest and smallest; clothes change between panels. **Non-commercial use only** |
   | Animagine XL 4.0 | 6.9 GB | light and mood; faces and clothes change between panels |

   klein has only been tried with 64 GB of memory, Anima and its add-on with 32 and 64 GB; say so if this Mac has less.
   With Comfy Desktop, models and add-ons go into other folders: see the end of the add-on's part in INSTALL.md.
   Show the model's page and say that it has its own licence. Then follow INSTALL.md, step 3.
   Download in the background, each file under its name with `.part` at the end. Once it is running, measure the speed and tell them about how long is left, that the
   Mac must stay awake, and that they can ask you how far it is. Continue the same file if it stops.
   Check the start of its SHA-256 against INSTALL.md. Only then take `.part` off its name.
   The add-on is in INSTALL.md, step 3. Say that it is another project's program, and install it only if they choose it or say yes.
   When `kit check --model NAME` says the model is there, run `kit use NAME` (for Anima, with its add-on or with klein: `kit use anima-turbo`), so this Mac remembers it.
5. **MangaLoft:** they get it from the App Store themselves.
6. **The kit's own tools** (about 30 MB): `uv sync` in the kit's folder.

The model can download while you do the other steps.

## 3. Switch on

1. Start ComfyUI in the background, so that it keeps running after you finish:
   `cd ~/ComfyUI && nohup .venv/bin/python main.py > ~/ComfyUI/kit-start.log 2>&1 &`
   If ComfyUI isn't in `~/ComfyUI`, or they start it their own way, write the command that
   starts it in `~/.mangaloft/comfyui-start.txt`, so the next agent can use it.
   It is ready when `http://127.0.0.1:8188` answers, usually within a minute or two.
2. Open MangaLoft. Then ask them plainly to do this one thing, and wait:
   *MangaLoft ▸ Settings ▸ AI Agents ▸ turn on "Allow AI agents to connect"*
   (設定 ▸ AIエージェント ▸「AIエージェントの接続を許可」). Say what it means: while it is on, any program on this Mac can
   read and edit the documents open in MangaLoft. Don't switch it on for them.

## 4. Try it

1. Run `~/.mangaloft/local-production-kit/kit check`. Fix what it names until it says **Ready**.
2. Draw one test picture and show it. Now they know it works. Put it in a new folder of its own, not in the kit
   (`kit draw -h` explains how).
3. Offer to make a folder for their first manga, such as `~/Documents/my-first-manga`.
4. Give them this to paste in a new chat opened on that folder, in their language:

       Read ~/.mangaloft/local-production-kit/AGENTS.md and make a one-page manga with me.
       Suggest three stories that suit the model, and wait for me to choose.
       Show me each step when it's done, and wait for my yes.

Tell them one more thing: that switch goes off each time MangaLoft starts, and by itself after 32 hours. They turn it on
again when an agent asks. The agent starts ComfyUI by itself.
