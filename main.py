"""Standup Status: The AI Agent One-Liner.

Writes one standup-style one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), plus a best-effort local copy next to this file.

Rev 2: comment-only touch; entry text and logic unchanged.
"""

import os

ENTRY = "Shipped the 2 a.m. deploy, now refactoring my own prompt mid-sentence, blocked because prod password is in a screenshot of a screenshot."

TEXT = ENTRY + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
