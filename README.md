# Western riding saddle

A complete, well-used western saddle for Blender, with silver conchos, tassels, stirrups and a rolled oilskin coat.

![The saddle, as it sits on a horse](images/on-a-horse.jpg)

- **38 separate pieces:** move, hide or replace any of them
- **Real straps:** they go round the bars, through the buckles and onto the tongues
- **Really sewn and carved:** every stitch is modelled
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

The materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/western-riding-saddle
python3 asset-format/asset_tool.py fetch western-riding-saddle
```

Then link or append the collection **Western riding saddle, on a horse** from `Western riding saddle, on a horse.blend`.

The file has no scripts inside. Move or turn the saddle with its empty. Made and tested in Blender 5.3. Older versions haven't been tested.

## On a horse

There's no horse here, so the girth hangs round an imaginary one. The horse's head is towards +X, and its spine is 12.5 cm above the empty. The back is an average shape. For your own horse, you may have to move the straps or adjust its shape.

**For the blanket underneath,** append **Striped saddle blanket** from [Wool blanket](https://github.com/StoryUniverseStudio/wool-blanket), version 1.2.0 or later, and put its empty in the same place. It isn't needed, and isn't included.

![The saddle on top of a striped blanket](images/with-blanket.jpg)

![The front, with the coat strapped on](images/front.jpg)

## Changing it

Open `Western riding saddle, on a horse.blend`. Every piece keeps its modifiers.

- **Leave things off** by deleting them: the coat and its straps, the tassels, or the conchos.
- **Age it** with **Edge wear**, **Dirt**, **Creases** and **Seed** on each piece.
- **Reshape a strap** by editing its curve.
- **The straps round the coat refit themselves** if the coat changes shape, except where their ends overlap. They use [Lay on surface](https://github.com/StoryUniverseStudio/lay-on-surface). To delete the coat, delete its straps and their loops too.
- **Everything else stays where it is.** If you resize the saddle, move the rest yourself.

![Close-up of the carving, conchos and tassels](images/close-up.jpg)

![The embroidered suede seat](images/seat.jpg)

![A stirrup and the girth buckle](images/stirrup.jpg)

## Where the design comes from

It's modelled on a well-used western saddle from the 1990s. It isn't a copy of any maker's design, and the sizes are estimates.

## What it's made from

| Part | Repository |
|---|---|
| Seat, thigh rolls, trim, horn, flaps, skirts, fenders and fleece | [Western saddle](https://github.com/StoryUniverseStudio/western-saddle), [Tooled leather](https://github.com/StoryUniverseStudio/leather-tooled), [Suede](https://github.com/StoryUniverseStudio/suede) and [Wool](https://github.com/StoryUniverseStudio/wool) |
| Stirrups | [Western stirrup](https://github.com/StoryUniverseStudio/western-stirrup) |
| Discs | [Concho](https://github.com/StoryUniverseStudio/concho) |
| Tassels and ties | [Leather tassel](https://github.com/StoryUniverseStudio/leather-tassel) |
| Coat | [Oilskin roll](https://github.com/StoryUniverseStudio/oilskin-roll) |
| Straps and girth | [Leather strap](https://github.com/StoryUniverseStudio/leather-strap) and [Lay on surface](https://github.com/StoryUniverseStudio/lay-on-surface) |
| Girth buckles | [Metal buckle](https://github.com/StoryUniverseStudio/metal-buckle) |

## Rebuilding it

You only need this if you change the design. The saddle is described in `Western riding saddle, on a horse.json`, which lists the parts, their settings and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch western-riding-saddle --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "western-riding-saddle/Western riding saddle, on a horse.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Western riding saddle, on a horse:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 2,323,474 |
| Standard | Normal shots | 159,194 |
| Background | Filling a scene | 8,342 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.6.2/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and exact versions of what this needs are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials come from other repositories. [Tooled leather](https://github.com/StoryUniverseStudio/leather-tooled) is made from the leather texture below with its colour changed, and its carving is original. The suede, silver and oilskin use no images.

The leather texture is from [Poly Haven](https://polyhaven.com/), made by Rob Tuytel and released under CC0. So is the wool, which was photographed by colormass and processed by Rico Cilliers. No credit is required, but they deserve it.

| Used for | Texture | Original | Downloads used |
|---|---|---|---|
| Leather | Brown Leather | [Poly Haven](https://polyhaven.com/a/brown_leather) | 8K JPG: [colour](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/8k/brown_leather/brown_leather_albedo_8k.jpg), [normal](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/8k/brown_leather/brown_leather_nor_gl_8k.jpg), [roughness](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/8k/brown_leather/brown_leather_rough_8k.jpg) |
| Wool | Caban | [Poly Haven](https://polyhaven.com/a/caban) | 8K JPG: [colour](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/8k/caban/caban_diff_8k.jpg), [normal](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/8k/caban/caban_nor_gl_8k.jpg), [roughness](https://dl.polyhaven.org/file/ph-assets/Textures/jpg/8k/caban/caban_rough_8k.jpg) |

See [Poly Haven's licence page](https://polyhaven.com/license) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, and the scripts behind the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the leather and wool textures, which are from Poly Haven, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.0.2:** rebuilt with the newest version of every part. Fixes the straps, whose saved settings were mixed up by Leather strap 1.4.0: some lost their holes or had the wrong ends, and all opened at Hero detail. They look as they did before that update
- **2.0.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.0.0:** now built from a recipe instead of its own scripts. The adjustable file is now called `Western riding saddle, on a horse.blend`, like its collection. The straps round the coat now follow it. Everything else looks the same. Ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.0.0
- **1.0.0:** first version
