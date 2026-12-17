#!/usr/bin/env python3
"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

import os
import shutil

RECIPE = (
    "Velvet Espresso Room Scent (simmer pot, room only)\n"
    "You need: 750 ml water, 3 tbsp coarsely ground coffee, 1 split vanilla "
    "pod (or 2 tsp vanilla extract), 1 cinnamon stick, 2 strips orange peel, "
    "1 tsp cocoa powder, 3 whole cloves, 1 tsp brown sugar.\n"
    "1. Add everything to a small saucepan and stir once.\n"
    "2. Warm on the lowest heat until it barely simmers; never let it boil, "
    "or the coffee turns bitter and drowns the vanilla.\n"
    "3. Simmer uncovered 20 minutes, topping up with hot water so it never "
    "dries out, then switch off and let the steam drift through the room. "
    "Reheat once more the same evening, then discard.\n"
    "Scent: warm espresso folded into creamy vanilla, with a whisper of "
    "cinnamon, cocoa and orange peel, like a quiet cafe at closing time. "
    "Room scent only; never apply to skin."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    # Gate check: 1-800 UTF-8 characters, not only white space.
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be blank"
    with open(target, encoding="utf-8") as handle:
        assert handle.read() == RECIPE, "read-back mismatch"


if __name__ == "__main__":
    main()
