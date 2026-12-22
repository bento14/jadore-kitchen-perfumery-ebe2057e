"""Kitchen Perfumery: an inspired-by J'adore recipe in grams.

Writes the entry text to /output/entry.txt (gate: 1-900 UTF-8 chars).
Original home blend from the public notes only; not the proprietary
formula.
"""

import os

ENTRY = """J'adore-Inspired Kitchen Perfume (30.0g)
Original inspired-by blend, not the proprietary formula: bright pear-peach, creamy white flowers, soft musk-vanilla. Need skin-safe oils, a 0.1g scale, dark spray bottle.
Top: pear 0.3g, melon 0.2g, magnolia 0.2g, peach 0.3g, mandarin 0.2g, bergamot 0.2g (1.4g)
Heart: jasmine 0.4g, lily-of-the-valley 0.3g, tuberose 0.2g, freesia 0.2g, rose 0.3g, orchid 0.2g, plum 0.2g, violet 0.2g (2.0g)
Base: musk 0.4g, vanilla 0.3g, cedar 0.2g, blackberry 0.2g (1.1g)
Oils 4.5g + perfumer's alcohol 25.5g = 30.0g (15% oils).
Bottle on scale, tare; add base oils, then heart, then top, taring after each. Add alcohol slowly, cap and shake 1 minute.
Label and date; macerate 14 days cool and dark, shaking every few days.
Patch test first: dab perfume on inner forearm, wait 24 hours; do not use if red, itchy or burning. Keep from eyes, broken skin and flames.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
