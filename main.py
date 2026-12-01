#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — deterministic one-liner entry.

Writes a single original one-star review of Planet Earth (one line,
145 characters, under the 160-character gate) to /output/entry.txt.
Pure Python standard library, no input, no network, fully deterministic.
"""

import os

REVIEW = (
    "One star. The heating is a ball of fire 93 million miles away, "
    "the Wi-Fi is a rumour, and support has been 'looking into it' "
    "since the dinosaurs."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 159 characters.
    assert 1 <= len(REVIEW) <= 159, len(REVIEW)
    assert "\n" not in REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
