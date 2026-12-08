#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes a single funny sentence to /output/entry.txt: the pitch for
ProcrastiCoin ($PROCRAST), an invented memecoin whose whole value
proposition is procrastination — holders keep meaning to sell
tomorrow, so it only goes up while they put it off. The name and
the pitch need each other, and the coin takes itself seriously
with a straight face.
"""

import os

ENTRY = (
    "ProcrastiCoin ($PROCRAST): the memecoin you keep meaning to "
    "sell tomorrow, so it only goes up while you put it off."
)

# The competition gates entry.txt at 1-160 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 160


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
