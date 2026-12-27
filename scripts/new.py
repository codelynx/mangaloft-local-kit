#!/usr/bin/env python3
"""Set up a folder for a new manga: blank story, character and storyboard files, and a note that points to this kit.

mkdir my-story && cd my-story
/path/to/kit new              set up the folder you are in; it must be empty
/path/to/kit new my-story     make the folder too
"""
import pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) > 2 or sys.argv[1:] and sys.argv[1].startswith("-"):
    sys.exit(__doc__)
target = pathlib.Path(sys.argv[1] if sys.argv[1:] else ".").expanduser().resolve()
if target.is_relative_to(ROOT):
    sys.exit("This is the kit's own folder. Make a new folder somewhere else and start there.")
if target.exists() and (not target.is_dir() or any(not f.name.startswith(".") for f in target.iterdir())):
    sys.exit(f"{target} isn't empty. Start in a new folder.")
shutil.copytree(ROOT / "templates/project", target, dirs_exist_ok=True)
for name in ("1-storyboard", "2-characters", "3-panels", "4-final", "5-page", "scripts"):
    (target / name).mkdir()
# "~" instead of the full path, so the person's user name isn't in the project.
where = f"~/{ROOT.relative_to(pathlib.Path.home())}" if ROOT.is_relative_to(pathlib.Path.home()) else str(ROOT)
note = target / "AGENTS.md"
note.write_text(note.read_text().replace("{{kit}}", where))
print(target)
