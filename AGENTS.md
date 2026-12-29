# Western riding saddle: notes for AI agents

A western saddle, put together from other repositories. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Western riding saddle - *.blend` | Plain meshes, at each detail level. Materials are linked |
| `Western riding saddle.blend` | The same, with every modifier and curve kept |
| `source/western_riding_saddle.py` | Where every disc, strap, tassel and stirrup goes. **This is the master** |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

**`Western riding saddle - Hero.blend` isn't in git.** It's attached to the GitHub release, and `release_files` in `asset.json` has its size and checksum. Run `asset_tool.py fetch` from [Asset format](https://github.com/StoryUniverseStudio/asset-format) to get it. If you rebuild it, update both and attach that exact file, because a rebuilt file never has the same checksum.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Western riding saddle - Standard.blend", link=False) as (src, dst):
    dst.collections = ["Western riding saddle, on a horse"]
bpy.context.scene.collection.children.link(dst.collections[0])
bpy.data.objects["Western riding saddle, on a horse"].location = (0, 0, 1.4)
```

- **Keep the folders** listed under `open` in `asset.json` beside this one, or it has no materials.

## What to rely on

- **Collection:** `Western riding saddle, on a horse`. Its empty has the same name, and every piece is its child.
- **Origin:** the same as [Riding saddle](https://github.com/StoryUniverseStudio/riding-saddle). The horse's spine is 0.1248 m above it, and the stirrups reach about 0.67 m below.
- **Direction:** the horse's head is towards +X, and its left side is +Y.
- **Objects:** `<collection>, <piece>`. The pieces are `seat`, `thigh rolls`, `frill`, `horn`, `flaps`, `skirts`, `fenders`, `fleece`, `coat` and `girth`, then for `left` and `right`: `disc`, `small disc 1` to `3`, `rear disc`, `ties`, `tassel`, `stirrup`, `stirrup strap`, `stirrup band`, `girth strap`, `girth buckle`, `coat strap` and `coat strap loop`. For example, `Western riding saddle, on a horse, tassel, left`.
- **Identical pieces share a mesh** in the ready-made files, such as the left and right discs. Make it single-user before editing one.
- **Nothing is automatic between pieces.** There are no drivers, constraints or physics.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **Everything is fitted to the Hero saddle.** At Background it may sit a few millimetres off.
- **`TIP` in the source** is the end of the fender. If you change **Fender length**, change it too, or the stirrups stay where they were.
- **The coat isn't symmetrical.** It hangs lower on the right.
- **The buckle's tongue passes through the girth,** which has no slot for it. It's hidden under the strap.

## Change it

1. Edit `source/western_riding_saddle.py`. Sizes are at the top.
2. Get every repository it needs with `asset_tool.py fetch western-riding-saddle --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if any surface has gaps.
4. Render it from both sides. Look closely at the discs, the stirrup straps, the buckles and the straps round the coat.
5. Keep collection names, object names and origins the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
