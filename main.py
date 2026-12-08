#!/usr/bin/env python3
"""One packet, one genius upgrade.

Writes one vivid original sentence (at most 180 characters) to
/output/entry.txt naming the single best real-world upgrade that
turns instant noodles restaurant-grade. Standard library only, no
network, no input files, deterministic: every run writes the same
bytes from any working directory.

The upgrade is a real cook's trick: one cube of fermented tofu
(fuyu) mashed into the hot broth, whose funky, salty depth makes a
packet taste slow-cooked.
"""

from pathlib import Path

# The sentence itself: the upgrade, named concretely, in one sentence.
LINE = (
    "Mash one cube of fermented tofu into the hot broth: the packet "
    "turns slow-cooked, funky and salty under glossy noodles, steam "
    "like a night-market stall at midnight."
)

# Output path fixed by the bounty spec (absolute, not relative to cwd).
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 180 or "\n" in text:
        raise ValueError("line must be one line of 1-180 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
