#!/usr/bin/env python3
"""Kitchen Candle inspired-by Mahogany Teakwood — make.fun entry (fix).

Original blend from the public notes only (rich mahogany, black
teakwood, dark oak, frosted lavender), not the proprietary formula.
Arithmetic: 200 g soy wax + 16 g fragrance = 216 g total; fragrance
load 16/200 = 8% on wax weight (industry convention); blend split
6 + 5 + 3 + 2 = 16 g. Gate: 1-1000 characters.
"""

import os
import sys

WAX_G = 200
BLEND_G = {
    "rich mahogany": 6,
    "black teakwood": 5,
    "dark oak": 3,
    "frosted lavender": 2,
}
FRAGRANCE_G = sum(BLEND_G.values())  # 16
TOTAL_G = WAX_G + FRAGRANCE_G  # 216
LOAD_PCT = FRAGRANCE_G / WAX_G * 100  # 8.0, on wax weight

RECIPE = """Mahogany Teakwood, inspired-by — my blend from the public notes, not the brand formula. One kitchen candle.
Weigh: 200 g soy wax + 16 g fragrance oils = 216 g; load 16/200 = 8% on wax. Blend: 6 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender (6+5+3+2=16). Oils must be IFRA/supplier-rated for 8% in candles. One CD-12 cotton wick, 300 ml / 75 mm heat-safe jar.
1. Warm jar in hot tap water, dry it, stick wick tab centered.
2. Melt wax in a jug in a simmering water bath to 80°C; no direct flame or smoke.
3. Off heat at 74°C add 16 g oils, stir 2 min: hot enough to bind, cool enough for the lavender.
4. Pour at 60°C down the jug's side, center wick between chopsticks, cool 24 h, lid on.
5. Cure 14 days before lighting; soy needs it for the woods to throw.
Kitchen edge: light after cooking, during cleanup — dry woods + lavender clear garlic/onion air, no sweet throw competing with food.
Burn safely: trim wick to 5 mm before each burn; never leave it unattended."""


def main() -> None:
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate 1-1000"
    assert text.strip(), "entry must not be only white space"
    assert FRAGRANCE_G == 16 and TOTAL_G == 216, "amounts must add up"
    assert LOAD_PCT == 8.0, "fragrance load must be 8% on wax"
    for note in BLEND_G:
        assert note in RECIPE, f"public note missing: {note}"
    if len(sys.argv) > 1:
        out = sys.argv[1]
    elif os.path.isdir("/output"):
        out = "/output/entry.txt"
    else:
        out = "./entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
