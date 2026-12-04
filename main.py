"""The Router's Alibi — a make.fun entry.

The router speaks for itself: it did not fail at the worst moment,
it intervened. Writes that single-line excuse, plus a trailing
newline, to entry.txt in the directory named by MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY_TEXT = "I didn't drop your final boss at 2% health — I saw your search history load 'how to beat him' and staged an intervention."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
