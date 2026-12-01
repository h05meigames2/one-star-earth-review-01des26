#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry program.

Writes a single one-line 1-star review of Planet Earth to
/output/entry.txt. No network, no input files, deterministic output.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Earth is 71% water, yet sells it back to me "
    "by the bottle. Worst landlord in the galaxy."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
