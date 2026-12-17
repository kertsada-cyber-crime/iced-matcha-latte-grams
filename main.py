#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, in grams, to /output/entry.txt.

Stdlib only. The recipe is a single fixed text: 3 g ceremonial matcha,
60 g water at 80 C, 180 g cold milk and 10 g honey, with whisking and
layering steps and one temperature tip. Deterministic: same bytes every run.
"""

import os

RECIPE = (
    "Iced Matcha Latte \u2014 1 glass\n"
    "3 g ceremonial matcha, sifted \u00b7 60 g water at 80\u00b0C \u00b7 "
    "180 g cold milk \u00b7 10 g honey\n"
    "1. Sift the matcha into a bowl. Add the 60 g water and whisk fast in a "
    "W motion for 20 seconds until smooth and frothy.\n"
    "2. Fill a glass with ice, pour in the milk and honey, and stir.\n"
    "3. Pour the matcha slowly over the back of a spoon so it floats as a "
    "green layer. Stir before drinking.\n"
    "Tip: keep the water at 80\u00b0C \u2014 boiling water scorches matcha "
    "and turns it bitter.\n"
)


def main() -> None:
    # Gate: the entry must be 1-500 characters of non-whitespace text.
    if not 1 <= len(RECIPE) <= 500 or not RECIPE.strip():
        raise ValueError("recipe fails the 1-500 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
