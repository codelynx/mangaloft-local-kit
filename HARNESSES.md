# Harnesses

The kit doesn't depend on one agent. A harness needs to:

1. read files and run commands on the computer where ComfyUI and MangaLoft run (required);
2. see pictures (strongly recommended; without it, the person picks every picture);
3. connect to MangaLoft's MCP address (optional; `scripts/mangaloft.py` does the same from the command line).

| Harness | State |
|---|---|
| Claude Code | The first page was made with it, using the command-line scripts |
| Codex | 2026-12-26, with Animagine XL 4.0: finished a five-panel page, from three story ideas to MangaLoft, in under two hours, with the person only choosing and commenting. It worked out the light redraw by itself; that is now in the kit |
| Qwen and other local agents | Not tried |

`AGENTS.md` holds all the instructions. `CLAUDE.md` only points to it. If your harness looks for another file name,
add a file that points to `AGENTS.md`; don't copy it.

Tried another one? Add a line: harness, model, date, what worked, what didn't.
