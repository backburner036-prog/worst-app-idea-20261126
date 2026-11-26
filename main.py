#!/usr/bin/env python3
"""BlinkRate — entry for "The Worst App Idea Ever Pitched" (make.fun).

Writes one sentence pitching the worst, most useless app imaginable
to /output/entry.txt. Deterministic: no randomness, no network, no input.
The gate requires 1-240 characters, a single sentence; this text is 160.
"""

import os

ENTRY = (
    "BlinkRate is a subscription app that tracks how often your houseplants blink, "
    "then sells you premium blinking analytics for plants that have never once blinked."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8, 1-240 chars, one sentence.
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.strip() and ENTRY.count(".") == 1, "entry must be one sentence"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
