"""Kitchen Perfumery v2: inspired-by J'adore recipe in grams.

Writes the entry text to /output/entry.txt (gate: 1-900 UTF-8
chars). Original home blend from the public notes only; not the
proprietary formula. v2 adds a scent journey, intentional
hierarchy in the amounts, and a rest/roll/paper-test twist.
"""

import os

ENTRY = """J'adore-Inspired Kitchen Perfume (30g)
Original blend, not the proprietary formula: juicy pear-peach, jasmine-led white flowers, clean musk trail, a warm-skin glow.
Top sparkle (1.2g): pear 0.3g, peach 0.3g, melon 0.2g, mandarin 0.2g, magnolia 0.1g, bergamot 0.1g
Heart creamy (2.2g): jasmine 0.6g, lily-of-the-valley 0.3g, tuberose 0.3g, rose 0.3g, freesia 0.2g, orchid 0.2g, violet 0.2g, plum 0.1g
Base trail (1.1g): musk 0.5g, vanilla 0.3g, cedar 0.2g, blackberry 0.1g
Skin-safe oils 4.5g + perfumer's alcohol 25.5g = 30g (15%); 0.1g scale, dark bottle.
Tare bottle; add base, heart, top, taring after each; rest 10 min. Add alcohol slowly, cap, roll gently, don't shake.
Label/date; macerate 21 days cool/dark, roll every few days; paper-test first: sparkle softens, jasmine blooms.
Patch test inner forearm, wait 24h; skip if red/itchy/burning; keep from eyes, broken skin, flames.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
