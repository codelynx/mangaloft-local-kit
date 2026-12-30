#!/usr/bin/env python3
"""Check that everything the kit needs is ready. Installs nothing and changes no settings.

kit check
"""
import argparse, json, pathlib, platform, shutil, subprocess, sys, urllib.request
from _model import addon_ready, available, chosen, remembered

ROOT = pathlib.Path(__file__).resolve().parent.parent
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("--model", help="a folder name in models/: check this one only, and name its missing files")
p.add_argument("--server", default="http://127.0.0.1:8188", help="ComfyUI's address")
a = p.parse_args()
if a.model:
    chosen(a.model)
missing = 0


def report(good, name, detail):
    global missing
    missing += not good
    print(("ok       " if good else "MISSING  ") + name + ": " + detail)


def ask(url):
    return json.load(urllib.request.urlopen(url, timeout=10))


if platform.system() == "Darwin":
    memory = int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True).stdout or 0) // 2**30
    report(platform.machine() == "arm64", "Mac", f"{platform.machine()}, {memory} GB of memory")
report(bool(shutil.which("uv")), "uv", shutil.which("uv") or "see INSTALL.md, step 1")
python = ROOT / ".venv/bin/python"
if python.exists():
    print("...      checking the script tools (the first time can take a few minutes)", flush=True)
    tools = subprocess.run([str(python), "-c", "import numpy, PIL, scipy.ndimage"], capture_output=True, text=True)
    report(tools.returncode == 0, "Script tools", "ready" if tools.returncode == 0 else "run `uv sync` in the kit folder")
else:
    report(False, "Script tools", "run `uv sync` in the kit folder (INSTALL.md, step 5)")
try:
    version = ask(a.server + "/api/system_stats")["system"].get("comfyui_version", "unknown version")
    report(True, "ComfyUI", f"{version} at {a.server}")
    found, folders = [], [a.model] if a.model else available()
    for folder in folders:
        model, absent = json.loads((ROOT / "models" / folder / "model.json").read_text()), []
        for need in model.get("files") or [{"node": "CheckpointLoaderSimple", "input": "ckpt_name", "file": model["checkpoint"]}]:
            known = ask(f"{a.server}/api/object_info/{need['node']}")[need["node"]]["input"]["required"][need["input"]]
            names = known[0] if isinstance(known[0], list) else known[1].get("options", [])
            absent += [need["file"]] * (need["file"] not in names)
        if not absent:
            found.append(folder)
            report(True, "Image model", f"{model['name']}, --model {folder}")
            if addon := model.get("addon"):
                print(f"ok       Add-on: {addon['name']}, for --like" if addon_ready(a.server, addon) else f"-        Add-on: {addon['name']} isn't installed; optional, for --like")
        elif a.model:
            report(False, "Image model", f"ComfyUI doesn't see {', '.join(absent)}; see INSTALL.md, step 3")
        else:
            print(f"-        Image model: {model['name']} isn't installed")
    if not found and not a.model:
        report(False, "Image model", "install at least one; see INSTALL.md, step 3")
    if not a.model and found:
        mine = remembered()
        if mine and mine not in found:
            report(False, "Your model", f"{mine} isn't installed; install it, or choose another with `kit use NAME`")
        else:
            print(f"ok       Your model: {mine}" if mine else "-        Your model: not chosen yet. Ask the person, then run `kit use NAME`")
except OSError:
    report(False, "ComfyUI", f"no answer at {a.server}; start it (INSTALL.md, step 2)")
answer = subprocess.run([sys.executable, str(ROOT / "scripts/mangaloft.py"), "call", "list_documents"], capture_output=True, text=True)
report(answer.returncode == 0, "MangaLoft", "connected" if answer.returncode == 0 else (answer.stderr or answer.stdout).strip()[:200])
print("\nReady." if not missing else f"\n{missing} thing(s) to fix.")
sys.exit(1 if missing else 0)
