#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short, funny Yelp review in a dog's voice to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os

ENTRY = (
    "★★★★★ The vet called me a good boy, then betrayed me "
    "with a thermometer. Still five stars — he paid me in treats."
)


def main() -> None:
    text = ENTRY

    # Validate the gate before writing.
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"gate failed: {len(text)} chars, must be 1-200")
    if not text.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    text.encode("utf-8")  # raises if not valid UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline

    # Re-read and verify byte-for-byte.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise SystemExit("verification failed: file differs from entry text")

    print(f"entry.txt written: {len(text)} characters")
    print(text)


if __name__ == "__main__":
    main()
