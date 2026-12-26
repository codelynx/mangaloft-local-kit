#!/usr/bin/env python3
"""Draw pictures with a local model through ComfyUI. Needs only Python 3.

python3 scripts/draw.py --out my-manga/panels --name p1 --size strip --prompt "1girl, solo, ..." --seeds 202 505

Never overwrites: a picture that exists is skipped. A .json with the exact recipe is saved beside every picture.
"""
import argparse, json, pathlib, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def fill(node, values):
    """Replace "{{name}}" in the workflow, keeping numbers as numbers."""
    if isinstance(node, dict):
        return {k: fill(v, values) for k, v in node.items()}
    if isinstance(node, list):
        return [fill(v, values) for v in node]
    if isinstance(node, str) and node.startswith("{{") and node.endswith("}}"):
        return values[node[2:-2]]
    return node


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", default="animagine-xl-4.0", help="a folder name in models/")
    p.add_argument("--out", required=True, help="folder for the pictures")
    p.add_argument("--name", required=True)
    p.add_argument("--prompt", required=True)
    p.add_argument("--avoid", default="", help="more words to avoid, for this picture only")
    p.add_argument("--size", default="panel", help="a size name from model.json")
    p.add_argument("--seeds", type=int, nargs="+", default=[202, 505])
    p.add_argument("--server", default="http://127.0.0.1:8188", help="ComfyUI's address")
    a = p.parse_args()
    folder = ROOT / "models" / a.model
    model = json.loads((folder / "model.json").read_text())
    workflow = json.loads((folder / "workflow.json").read_text())
    if a.size not in model["sizes"]:
        sys.exit(f"Unknown size '{a.size}'. This model has: {', '.join(model['sizes'])}")
    width, height = model["sizes"][a.size]
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    def get(path):
        return urllib.request.urlopen(a.server + path, timeout=30)

    try:
        get("/system_stats")
    except OSError:
        sys.exit(f"ComfyUI isn't answering at {a.server}. Start it, then run this again.")
    for seed in a.seeds:
        target = out / f"{a.name}-{seed}.png"
        if target.exists():
            print("exists, skipped:", target)
            continue
        avoid = ", ".join(x for x in (model["avoid"], a.avoid) if x)
        graph = fill(workflow, {**model, "prompt": a.prompt + model["add"], "avoid": avoid, "width": width, "height": height, "seed": seed})
        started = time.time()
        request = urllib.request.Request(a.server + "/prompt", json.dumps({"prompt": graph}).encode(), {"Content-Type": "application/json"})
        try:
            job = json.load(urllib.request.urlopen(request, timeout=30))["prompt_id"]
        except urllib.error.HTTPError as error:
            sys.exit("ComfyUI refused the recipe. Is the model file installed?\n" + error.read().decode()[:1500])
        while True:
            history = json.load(get(f"/history/{job}"))
            if job in history:
                break
            time.sleep(1)
        result = history[job]
        images = [i for o in result["outputs"].values() for i in o.get("images", [])]
        if result["status"]["status_str"] != "success" or not images:
            sys.exit("Drawing failed: " + json.dumps(result["status"])[:1500])
        target.write_bytes(get("/view?" + urllib.parse.urlencode(images[0])).read())
        target.with_suffix(".json").write_text(json.dumps(graph, indent=2, ensure_ascii=False))
        print(f"{target}  {time.time() - started:.0f} s", flush=True)


main()
