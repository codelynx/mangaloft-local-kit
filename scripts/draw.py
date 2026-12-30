#!/usr/bin/env python3
"""Draw pictures with a local model through ComfyUI. Needs only Python 3.

kit draw --out panels --name p1 --size strip --prompt "1girl, solo, ..." --seeds 202 505

Lightly redraw a picture, for example to blend a pasted cat into the scene:

kit draw --from collage.png --strength 0.3 --out final --name p1 --prompt "..." --seeds 202

Draw a person from their picture, with a model that can look at pictures (klein, or Anima with its add-on; see their GUIDE.md):

kit draw --model flux-2-klein-4b --like nao.png toma.png --out panels --name p6 --size wide --prompt "The woman from image 1 and ..."

Never overwrites: a picture that exists is skipped. A .json with the exact recipe is saved beside every picture.
"""
import argparse, json, pathlib, sys, time, urllib.error, urllib.parse, urllib.request, uuid
from _model import addon_ready, chosen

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


def upload(server, path):
    """Give ComfyUI a copy of the picture; returns the name it was stored under."""
    edge, name = uuid.uuid4().hex, f"mangaloft-kit-{uuid.uuid4().hex[:8]}{path.suffix.lower()}"
    head = f'--{edge}\r\nContent-Disposition: form-data; name="image"; filename="{name}"\r\nContent-Type: application/octet-stream\r\n\r\n'
    body = head.encode() + path.read_bytes() + f"\r\n--{edge}--\r\n".encode()
    request = urllib.request.Request(server + "/api/upload/image", body, {"Content-Type": f"multipart/form-data; boundary={edge}"})
    return json.load(urllib.request.urlopen(request, timeout=60))["name"]


def add_references(graph, folder, names):
    """Repeat the model's reference.json once for each picture, one after the other. Returns where the words end up."""
    ends = {"positive": ["4", 0], "negative": ["5", 0]}
    for number, name in enumerate(names, 1):
        part = json.loads((folder / "reference.json").read_text())
        rename = {key: f"like{number}-{key}" for key in part}
        for key, node in fill(part, {**ends, "image": name}).items():
            node["inputs"] = {k: [rename.get(v[0], v[0]), v[1]] if isinstance(v, list) else v for k, v in node["inputs"].items()}
            graph[rename[key]] = node
        ends = {side: [rename[side], 0] for side in ends}
    return ends


def add_adapter(graph, folder, names):
    """For a model with adapter.json: put the pictures side by side and let the add-on read them. Goes in after the workflow."""
    for number, name in enumerate(names, 1):
        graph[f"like{number}"] = {"class_type": "LoadImage", "inputs": {"image": name}}
    pictures = ["like1", 0]
    for number in range(2, len(names) + 1):
        graph[f"beside{number}"] = {"class_type": "ImageStitch", "inputs": {"image1": pictures, "image2": [f"like{number}", 0],
            "direction": "right", "match_image_size": True, "spacing_width": 0, "spacing_color": "white"}}
        pictures = [f"beside{number}", 0]
    for node in graph.values():
        if node["class_type"] == "KSampler":
            node["inputs"]["model"] = ["adapter", 0]
    graph |= fill(json.loads((folder / "adapter.json").read_text()), {"pictures": pictures})


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", help="a folder name in models/; without it, the one chosen with `kit use`")
    p.add_argument("--out", required=True, help="folder for the pictures")
    p.add_argument("--name", required=True)
    p.add_argument("--prompt", required=True)
    p.add_argument("--avoid", default="", help="more words to avoid, for this picture only")
    p.add_argument("--size", default="panel", help="a size name from model.json")
    p.add_argument("--from", dest="source", help="redraw this picture instead of starting from nothing; it keeps its size")
    p.add_argument("--like", nargs="+", default=[], metavar="PICTURE", help="pictures to look at; the prompt calls them image 1, image 2 ...")
    p.add_argument("--strength", type=float, default=0.3, help="with --from: 0.2 changes little, 0.5 changes a lot")
    p.add_argument("--seeds", type=int, nargs="+", default=[202, 505])
    p.add_argument("--steps", type=int, help="fewer is faster and rougher; the default is in model.json")
    p.add_argument("--server", default="http://127.0.0.1:8188", help="ComfyUI's address")
    a = p.parse_args()
    a.model = chosen(a.model)
    folder = ROOT / "models" / a.model
    model = json.loads((folder / "model.json").read_text())
    model["steps"] = a.steps or model["steps"]
    workflow = json.loads((folder / ("redraw.json" if a.source else "workflow.json")).read_text())
    if a.source and not pathlib.Path(a.source).is_file():
        sys.exit(f"No picture at {a.source}")
    if a.like and not model.get("references"):
        sys.exit(f"{model['name']} can't look at pictures; it only reads words. Leave out --like, or choose another --model.")
    if len(a.like) > model.get("references", 0):
        sys.exit(f"{model['name']} takes at most {model['references']} pictures.")
    if missing := [x for x in a.like if not pathlib.Path(x).is_file()]:
        sys.exit(f"No picture at {missing[0]}")
    if a.avoid and "{{avoid}}" not in json.dumps(workflow):
        sys.exit(f"{model['name']} has no --avoid. Say what you want in the prompt instead.")
    if a.size not in model["sizes"]:
        sys.exit(f"Unknown size '{a.size}'. This model has: {', '.join(model['sizes'])}")
    width, height = model["sizes"][a.size]
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    def get(path):
        return urllib.request.urlopen(a.server + "/api" + path, timeout=30)

    try:
        get("/system_stats")
    except OSError:
        sys.exit(f"ComfyUI isn't answering at {a.server}. Start it, then run this again.")
    addon = model.get("addon") if a.like else None
    if addon and not addon_ready(a.server, addon):
        sys.exit(f"{model['name']} needs an add-on to look at pictures: {addon['name']}. It isn't installed. See INSTALL.md, step 3, or leave out --like.")
    image, likes = None, None
    for seed in a.seeds:
        target = out / f"{a.name}-{seed}.png"
        if target.exists():
            print("exists, skipped:", target)
            continue
        avoid = ", ".join(x for x in (model.get("avoid", ""), a.avoid) if x)
        if a.source and not image:
            image = upload(a.server, pathlib.Path(a.source))
        if likes is None:
            likes = [upload(a.server, pathlib.Path(x)) for x in a.like]
        graph = {}
        ends = {} if addon else add_references(graph, folder, likes)
        graph |= fill(workflow, {**model, **ends, "prompt": a.prompt + model["add"], "avoid": avoid, "width": width, "height": height, "seed": seed, "image": image, "strength": a.strength})
        if addon:
            add_adapter(graph, folder, likes)
        started = time.time()
        request = urllib.request.Request(a.server + "/api/prompt", json.dumps({"prompt": graph}).encode(), {"Content-Type": "application/json"})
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
