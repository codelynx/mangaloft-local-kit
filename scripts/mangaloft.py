#!/usr/bin/env python3
"""Talk to MangaLoft's agent interface. Needs only Python 3 and MangaLoft with AI agent access switched on.

kit mangaloft tools                              list the tools
kit mangaloft help add_balloon                   one tool in full
kit mangaloft call list_documents
kit mangaloft call add_image '{"documentId": "...", "layerUID": 1, "rect": {...}}' --image panel-1.jpg
kit mangaloft call render_page '{"documentId": "...", "index": 0}' --save page.png

--image FILE fills imageBase64 for add_image and replace_image (PNG or JPEG, at most 700 KB).
A harness with its own MCP connection can use that instead; --image is still the easy way to place pictures.
"""
import argparse, base64, json, pathlib, sys, urllib.error, urllib.request

session, number = None, 0


def rpc(server, method, params=None, reply=True):
    global session, number
    body = {"jsonrpc": "2.0", "method": method, "params": params or {}}
    if reply:
        number += 1
        body["id"] = number
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if session:
        headers["Mcp-Session-Id"] = session
    try:
        answer = urllib.request.urlopen(urllib.request.Request(server, json.dumps(body).encode(), headers), timeout=120)
    except urllib.error.HTTPError as error:
        sys.exit(f"MangaLoft answered {error.code}: {error.read().decode()[:1500]}")
    except OSError:
        sys.exit(f"MangaLoft isn't answering at {server}. Open it, then ask the person to turn on "
                 "Settings > AI Agents > Allow AI agents to connect. It goes off each time MangaLoft starts.")
    session = answer.headers.get("Mcp-Session-Id") or session
    text = answer.read().decode()
    if not reply or not text.strip():
        return None
    if not text.lstrip().startswith("{"):
        text = [line[5:] for line in text.splitlines() if line.startswith("data:")][-1]
    message = json.loads(text)
    if "error" in message:
        sys.exit("MangaLoft error: " + json.dumps(message["error"], ensure_ascii=False))
    return message["result"]


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("action", choices=["tools", "help", "call"])
p.add_argument("tool", nargs="?")
p.add_argument("arguments", nargs="?", default="{}")
p.add_argument("--image")
p.add_argument("--save", help="where to write a picture the tool returns")
p.add_argument("--server", default="http://127.0.0.1:47615/mcp")
a = p.parse_args()
if a.action != "tools" and not a.tool:
    sys.exit("Name a tool.")
rpc(a.server, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "mangaloft-local-kit", "version": "0.1"}})
rpc(a.server, "notifications/initialized", reply=False)
if a.action == "call":
    arguments = json.loads(a.arguments)
    if a.image:
        data = pathlib.Path(a.image).read_bytes()
        if len(data) > 700_000:
            sys.exit(f"{a.image} is {len(data) // 1000} KB; MangaLoft takes at most 700 KB. Save it as a smaller JPEG or PNG.")
        arguments["imageBase64"] = base64.b64encode(data).decode()
    result = rpc(a.server, "tools/call", {"name": a.tool, "arguments": arguments})
    for part in result.get("content", []):
        if part["type"] == "image":
            if a.save:
                pathlib.Path(a.save).write_bytes(base64.b64decode(part["data"]))
                print("saved", a.save)
            else:
                print("(a picture; add --save FILE to keep it)")
        else:
            print(part.get("text", ""))
    sys.exit(1 if result.get("isError") else 0)
tools = {t["name"]: t for t in rpc(a.server, "tools/list")["tools"]}
if a.action == "tools":
    for name, tool in tools.items():
        print(f"{name}: {tool['description'][:120]}")
elif a.tool in tools:
    print(tools[a.tool]["description"], json.dumps(tools[a.tool]["inputSchema"], indent=1, ensure_ascii=False), sep="\n\n")
else:
    sys.exit("No such tool. Run: mangaloft.py tools")
