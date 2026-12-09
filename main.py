#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one lazy one-liner (173 characters, single line) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only; fully deterministic.
"""

import os

JOKE = (
    "I spent six hours automating a five-minute chore so I'd never have to "
    "do it again, and now I spend the five minutes it saves me every day "
    "just sitting here watching it work."
)


def main() -> None:
    # Gate self-check: 1-200 characters, single line, non-blank.
    assert 1 <= len(JOKE) <= 200, f"joke is {len(JOKE)} chars"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
