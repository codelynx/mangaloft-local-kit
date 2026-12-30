#!/usr/bin/env python3
"""Remember which image model this Mac draws with. Needs only Python 3.

kit use anima-turbo      remember it: kit draw and kit storyboard use it from now on
kit use                  show the choice and the models

--model NAME on any command still wins, for that command only.
"""
import argparse
from _model import MEMORY, available, chosen, remembered, title

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("model", nargs="?", metavar="NAME", help="a folder name in models/")
a = p.parse_args()
if a.model:
    name = chosen(a.model)
    MEMORY.parent.mkdir(exist_ok=True)
    MEMORY.write_text(name + "\n")
    print(f"{title(name)} is this Mac's model now. `kit check` says whether it is installed.")
else:
    now = remembered()
    print(f"This Mac's model: {now or 'not chosen yet'}")
    for name in available():
        print(f"{'*' if name == now else ' '} {name}: {title(name)}")
