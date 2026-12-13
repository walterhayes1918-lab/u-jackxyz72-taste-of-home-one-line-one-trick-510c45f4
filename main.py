"""Taste of Home: One Line, One Trick entry.

One named dish, one trick, written to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

ENTRY = (
    "Auntie's lentil soup: fry the onions until they're almost too dark, "
    "then bloom the cumin in that sweet, smoky oil."
)


def main():
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
