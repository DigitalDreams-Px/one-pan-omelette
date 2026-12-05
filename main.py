#!/usr/bin/env python3
"""One Pan, One Perfect Omelette -- make.fun entry.

Writes one complete omelette recipe (plain text) to /output/entry.txt.
Python standard library only. The entry must be 1-1000 characters.
"""

import os

RECIPE = """ONE PAN, ONE PERFECT OMELETTE -- serves 1

You need: 3 eggs, 1 tbsp cold water, 15 g butter, 40 g Gruyere, 2 tbsp chives, 1/2 tsp salt, pepper.

1. Whisk the eggs, water, salt and pepper in a bowl for 30 seconds; streaks of white are fine.
2. Melt the butter in a 20 cm pan over medium heat until foaming, about 1 minute; swirl to coat.
3. Pour in the eggs and stir slowly for 20 seconds until soft curds form.
4. Stop stirring, scatter cheese and chives over one half, and cook 40 seconds more until the top sets.
5. Tilt the pan, fold the empty half over the filling, slide onto a warm plate, rest 30 seconds, then eat.

VARIATIONS
Smoked salmon & dill: 30 g smoked salmon and 1 tsp dill instead of the cheese.
Mushroom & thyme: fry 60 g sliced mushrooms in the butter for 2 minutes first.

TIPS
1. Cold water, not milk: its steam puffs the eggs up.
2. Take the pan off the heat while the top looks wet; it sets on the plate.
3. Never brown the butter: golden keeps the omelette sweet."""


def main():
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")
    print(text)


if __name__ == "__main__":
    main()
