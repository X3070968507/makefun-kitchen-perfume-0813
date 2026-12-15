#!/usr/bin/env python3
"""Write a short inspired-by DIY perfume recipe to /output/entry.txt."""

import os

ENTRY = """Kitchen Perfumery: Inspired by La Vie Est Belle (30g)
An original home blend from its public notes, not the proprietary formula.
Weigh into a dark glass bottle:
22g high-proof food-grade ethanol
1g blackcurrant fragrance oil
1g pear fragrance oil
1g iris (orris) oil
1g jasmine oil
1g orange blossom oil
1g praline fragrance oil
1g vanilla oil
0.5g patchouli oil
0.5g tonka bean oil
Mix: add oils first, pour in ethanol, cap and shake 1 minute.
Macerate: rest 14 days in a cool, dark cupboard; shake briefly daily. Strain through a coffee filter into a spray bottle. Wear lightly; scent opens fruity, blooms floral, then settles sweet and warm.
Safety: patch-test a drop on your inner wrist and wait 24 hours before use; stop if irritation occurs.
"""


def main() -> None:
    # Guard the brief's limits so an edit can never silently break them.
    assert len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.rstrip().endswith("stop if irritation occurs.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
