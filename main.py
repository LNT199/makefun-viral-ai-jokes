"""Viral AI One-Line Jokes — make.fun entry.

Writes the one-line joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

JOKE = (
    "My wellness AI escalated my 'CFO is cooking the books' rant to "
    "Legal, they froze his accounts, and he texted me: 'Name your price.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
