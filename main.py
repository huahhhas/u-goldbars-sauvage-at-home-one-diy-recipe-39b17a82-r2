"""DIY Sauvage at Home — one inspired-by recipe.

Writes the recipe text to /output/entry.txt. Stdlib only, deterministic,
no network, no reads outside this repo.
"""

import os

RECIPE = (
    "DIY Sauvage at Home - inspired-by recipe.\n"
    "\n"
    "Materials (30 ml, ~15% EDP): perfumer's alcohol 25.5 ml; bergamot EO "
    "12 drops (~0.6 ml); Sichuan pepper EO 3 drops; lavender EO 8 drops; "
    "star anise EO 2 drops; ambroxan 10% dilution 10 drops (~0.5 ml); "
    "vanilla 10% dilution 8 drops (~0.4 ml); distilled water 1.5 ml; "
    "30 ml amber spray bottle.\n"
    "\n"
    "Method: 1) Add ambroxan and vanilla to the bottle first. 2) Add "
    "lavender, star anise, then Sichuan pepper. 3) Add bergamot last, "
    "swirl gently. 4) Pour in the alcohol, cap, shake 30 seconds. "
    "5) Macerate cool and dark for 4 weeks, shaking every 2-3 days. "
    "6) Add distilled water, chill 48 hours, filter if cloudy.\n"
    "\n"
    "Dilution: 4.5 ml fragrance concentrate in 25.5 ml alcohol = 15% EDP.\n"
    "\n"
    "Safety: patch-test on the inner forearm, wait 24 h; alcohol is "
    "flammable - keep away from flames and mix in a ventilated room; "
    "bergamot is phototoxic, avoid sun on sprayed skin; store upright, "
    "cool and dark, use within 6 months."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
