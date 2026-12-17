#!/usr/bin/env python3
"""Write one short iced matcha latte recipe (in grams) to /output/entry.txt."""

import os
import re
import sys

RECIPE = (
    "Iced Matcha Latte: Sift 4.5g ceremonial matcha into a bowl, add 45g "
    "water at 75\u00b0C, and whisk briskly in a W motion for 20 seconds "
    "until glossy with fine foam and no lumps. Stir in 12g honey, the "
    "sweetener, while warm so it dissolves. Fill a glass with "
    "95g ice, pour in 175g cold whole milk, then slowly pour the matcha "
    "over the ice so it floats in a layer. Stir once before "
    "drinking. Tip: keep 4.5g matcha to 175g milk; any less tastes like "
    "sweet milk halfway down as the ice melts."
)

REQUIRED = [
    "ceremonial matcha",
    "water",
    "milk",
    "honey",
    "whisk",
    "layer",
    "Tip:",
]


def validate(text: str) -> None:
    if not 1 <= len(text) <= 500:
        raise ValueError(f"recipe must be 1-500 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("recipe is only whitespace")
    lowered = text.lower()
    for word in REQUIRED:
        if word.lower() not in lowered:
            raise ValueError(f"recipe is missing required element: {word}")
    # Every component must carry a gram quantity.
    for component in ("matcha", "water", "milk", "honey", "ice"):
        if not re.search(r"\d+(?:\.\d+)?g [^.;]*" + component, lowered):
            raise ValueError(f"no gram quantity found for {component}")
    if lowered.count("tip:") != 1:
        raise ValueError("recipe must carry exactly one tip")
    text.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
