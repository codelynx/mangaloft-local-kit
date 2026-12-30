"""Which image model to use: the one named with --model, or the one this Mac remembers (kit use)."""
import json, pathlib, sys, urllib.request

MODELS = pathlib.Path(__file__).resolve().parent.parent / "models"
MEMORY = pathlib.Path.home() / ".mangaloft/local-production-kit-model.txt"
OLD_MEMORY = MEMORY.with_name("local-kit-model.txt")  # its name before 2026-12-30


def available():
    return sorted(x.name for x in MODELS.iterdir() if (x / "model.json").is_file() and x.name[0] != "_")


def remembered():
    return next((f.read_text().strip() for f in (MEMORY, OLD_MEMORY) if f.is_file()), "")


def chosen(name=None):
    """The folder name of the model, or stop and say what to do."""
    name = name or remembered()
    if not name:
        sys.exit(f"No model chosen yet. Ask the person, then run `kit use NAME` once, or add --model NAME.\nModels: {', '.join(available())}")
    if name not in available():
        sys.exit(f"Unknown model '{name}'. Models: {', '.join(available())}")
    return name


def title(name):
    return json.loads((MODELS / name / "model.json").read_text())["name"]


def addon_ready(server, addon):
    """Does ComfyUI have the add-on's node and its file? The node itself also lists files that aren't downloaded yet, so ask another one."""
    def ask(node):
        return json.load(urllib.request.urlopen(f"{server}/api/object_info/{node}", timeout=30)).get(node)
    return bool(ask(addon["node"])) and addon["file"] in ask("LoraLoaderModelOnly")["input"]["required"]["lora_name"][0]
