# MODEL NAME

One sentence: what it is good at, and its main weakness.

**Official page:**
**Licence of the model:**
**Tried on:** computer, memory, seconds per picture, date

## What it does well

## What it does badly, and how to live with it

| Limit | Living with it |
|---|---|

## Writing prompts

Tags or sentences? The order that works, one full example, and the framing words it understands.

## The seed

What stays the same when you keep it and change a word?

## Stories that suit it

---

For light redraws (`draw.py --from`), `redraw.json` also uses `{{image}}` and `{{strength}}`.

If the model can look at pictures (`draw.py --like`), set `references` in `model.json` to the most it takes, and add
`reference.json`: the nodes for one picture, repeated for each. `models/flux-2-klein-4b` is the example. If it
needs a ComfyUI add-on for that, name it as `addon` in `model.json` and add `adapter.json`, as `models/anima-turbo` does.

Also fill in `model.json` (file name, steps, sizes, words to add or avoid). If the model needs other ComfyUI nodes,
replace `workflow.json`: in ComfyUI, export the workflow in its API format, then put `{{prompt}}`, `{{avoid}}`,
`{{width}}`, `{{height}}` and `{{seed}}` where they belong. Any other key in `model.json` can be used the same way.
