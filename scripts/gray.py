#!/usr/bin/env python3
"""Make a pure black, white and gray copy of each picture. The models leave a little color even when the prompt says "no color".

kit gray 3-panels/p1-202.png 3-panels/p2-202.png     makes p1-202-gray.png and p2-202-gray.png beside them
"""
import pathlib, sys
from PIL import Image

if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
    sys.exit(__doc__)
files = list(map(pathlib.Path, sys.argv[1:]))
for file in files:
    if not file.is_file():
        sys.exit(f"{file} isn't there.")
for file in files:
    target = file.with_name(file.stem + "-gray.png")
    if target.exists():
        print(f"{target} exists, skipped")
        continue
    Image.open(file).convert("RGB").convert("L").convert("RGB").save(target)
    print(target)
