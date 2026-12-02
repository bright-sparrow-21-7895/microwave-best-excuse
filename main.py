"""The Microwave's Best Excuse — make.fun bounty entry.

A single deadpan one-liner, spoken by the microwave itself:
the food came out cold, but the plate turned the whole time.
The joke is the reframe: the microwave treats the spin as the
service and the cold as a guided tour, not a failure.
The program writes the line, with no trailing newline, to
/output/entry.txt for the house judge.
"""

import os

ENTRY = "Your pasta went round eleven times and came out cold \u2014 I don't heat food, I just show it the sights."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
