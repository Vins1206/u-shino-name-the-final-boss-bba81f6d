#!/usr/bin/env python3
"""Name the Final Boss - make.fun entry.

Writes one original final-boss name, and nothing else, to
/output/entry.txt for the judge to read.
"""

import os

# The pick, from 12 drafted candidates: "Vorthak" is invented, with hard
# consonants (V, th, k) so it lands when spoken aloud; "the Unmade" hints
# at a last encounter with something undone, without explaining itself.
# Three words, eighteen characters, and no familiar "Dark Lord" parts.
BOSS_NAME = "Vorthak the Unmade"


def main() -> None:
    name = BOSS_NAME.strip()
    if not 1 <= len(name) <= 60:
        raise ValueError("boss name must be 1-60 characters")
    if not 1 <= len(name.split()) <= 3:
        raise ValueError("boss name must be 1-3 words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(name)


if __name__ == "__main__":
    main()
