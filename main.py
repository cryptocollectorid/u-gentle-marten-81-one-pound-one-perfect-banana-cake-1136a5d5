#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the recipe to /output/entry.txt (the path the make.fun
program/v1 harness grades). The recipe is a complete classic banana
cake built on one pound each of flour, butter, sugar, eggs and very
ripe bananas, with every amount in pounds and grams, mixing and
baking steps with times and temperatures, two variations and three
fail-proof tips -- all inside the 1000-character cap.
"""

import os
import sys

RECIPE = """ONE POUND BANANA CAKE
Golden, buttery, banana in every bite: a tender crumb with caramelised edges.

1 lb (454 g) each: plain flour, butter, caster sugar, eggs (8), very ripe bananas, peeled (3). Plus 1 tsp baking soda, 1/2 tsp salt, 2 tsp vanilla.

Heat oven to 325F (165C). Grease and line a 9x5-in tin. Cream butter and sugar 4 min until pale. Beat in eggs one by one, then vanilla. Mash bananas, leaving lumps; stir in. Sift in flour, soda and salt; fold until just combined.

Bake 60-70 min until deep gold; a skewer comes out clean. Cool 15 min, then turn out.

VARIATIONS
1. Walnut & dark chocolate: fold in toasted walnuts and dark chocolate chunks.
2. Brown-butter streusel: top with brown-butter, flour, sugar and cinnamon crumble.

TIPS
1. Moist crumb: stop once the flour disappears; overmixing toughens it.
2. Even rise: room-temperature butter and eggs; don't open the oven before 45 min.
3. Banana flavour: use black-skinned bananas: the darker, the sweeter and stronger.
"""


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        print(f"error: entry is {len(text)} characters, must be 1-1000", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
