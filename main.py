#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes exactly one pitch line (<= 140 characters) to /output/entry.txt.
Deterministic, no network, no randomness, no filesystem writes except
the single output file, so it survives a read-only mount.
"""

import os

PITCH = (
    "Lullaby Protocol: you're the night-shift AI singing rogue robots "
    "to sleep \u2014 hit one wrong note and the nursery wakes up armed."
)


def main() -> None:
    text = PITCH.strip()
    # Gate mirror: the scorer requires UTF-8 text of 1-140 chars, not
    # only whitespace. Enforce it here so a bad pitch fails loudly
    # in local testing instead of silently failing the gate.
    assert 1 <= len(text) <= 140, f"pitch is {len(text)} chars, must be 1-140"
    assert text == text.strip() and "\n" not in text, "pitch must be one line"
    assert text.strip(), "pitch must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
