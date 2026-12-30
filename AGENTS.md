# Western riding saddle: notes for AI agents

A western saddle, put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Western riding saddle, on a horse.json` | The recipe: every setting, part and place. **This is the master** |
| `Western riding saddle, on a horse.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, and which other repositories it needs |

## What to rely on

- **Collection:** `Western riding saddle, on a horse`. Its empty has the same name, and every piece is its child.
- **Origin:** the same as [Riding saddle](https://github.com/StoryUniverseStudio/riding-saddle). The horse's spine is 0.1248 m above it, and the stirrups reach about 0.67 m below.
- **Direction:** the horse's head is towards +X, and its left side is +Y.
- **Objects:** `<collection>, <piece>`. The pieces are `seat`, `thigh rolls`, `frill`, `horn`, `flaps`, `skirts`, `fenders`, `fleece`, `coat` and `girth`, then for `left` and `right`: `disc`, `small disc 1` to `3`, `rear disc`, `ties`, `tassel`, `stirrup`, `stirrup strap`, `stirrup band`, `girth strap`, `girth buckle`, `coat strap` and `coat strap loop`. For example, `Western riding saddle, on a horse, tassel, left`.
- **Laid straps:** the two coat straps lie on the coat, so keep it in the scene with them. Where their ends overlap, inside the loops, they stay as drawn.
- **Everything else is drawn or placed** to fit the Hero saddle. At Background it may sit a few millimetres off.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **The girth straps start inside the fleece** on purpose, because they come out from under the skirts. Don't lay them on it.
- **The stirrups hang from the ends of the fenders.** If you change **Fender length**, move the stirrups, their straps and their bands.
- **The coat isn't symmetrical.** It hangs lower on the right.
- **The buckle's tongue passes through the girth,** which has no slot for it. It's hidden under the strap.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit the recipe, then follow the shared guide. Look at it from both sides, and closely at the discs, the stirrup straps, the buckles and the straps round the coat.
