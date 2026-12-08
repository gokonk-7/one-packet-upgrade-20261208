#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes exactly one vivid sentence (<=180 chars) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.
"""

import os

PARTS = (
    "Simmer a parmesan rind in the broth until it melts to silk, ",
    "then crack black pepper over the noodles so the bowl turns ",
    "salty, creamy and faintly nutty.",
)

SENTENCE = "".join(PARTS)


MAX_CHARS = 180


def validate(text: str) -> str:
    """Check the entry is exactly one sentence within the length gate."""
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    return text


def main() -> None:
    text = validate(SENTENCE.strip())
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
