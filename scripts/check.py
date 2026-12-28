#!/usr/bin/env python3
"""Check that everything the kit needs is ready. Installs nothing and changes no settings.

kit check
"""
import argparse, json, pathlib, platform, shutil, subprocess, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("--model", default="animagine-xl-4.0", help="a folder name in models/")
p.add_argument("--server", default="http://127.0.0.1:8188", help="ComfyUI's address")
a = p.parse_args()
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
    model = json.loads((ROOT / "models" / a.model / "model.json").read_text())
    for need in model.get("files") or [{"node": "CheckpointLoaderSimple", "input": "ckpt_name", "file": model["checkpoint"]}]:
        found = ask(f"{a.server}/api/object_info/{need['node']}")[need["node"]]["input"]["required"][need["input"]]
        names = found[0] if isinstance(found[0], list) else found[1].get("options", [])
        report(need["file"] in names, "Image model", need["file"] if need["file"] in names else f"ComfyUI doesn't see {need['file']}; see INSTALL.md, step 3")
except OSError:
    report(False, "ComfyUI", f"no answer at {a.server}; start it (INSTALL.md, step 2)")
answer = subprocess.run([sys.executable, str(ROOT / "scripts/mangaloft.py"), "call", "list_documents"], capture_output=True, text=True)
report(answer.returncode == 0, "MangaLoft", "connected" if answer.returncode == 0 else (answer.stderr or answer.stdout).strip()[:200])
print("\nReady." if not missing else f"\n{missing} thing(s) to fix.")
sys.exit(1 if missing else 0)
