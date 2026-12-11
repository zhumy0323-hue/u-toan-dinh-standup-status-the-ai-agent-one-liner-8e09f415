"""Standup Status: The AI Agent One-Liner.

Writes one standup status line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). A local copy next to this file is best-effort only:
the scoring sandbox mounts the repo read-only, so an OSError there is
expected and must not fail the run.
"""

import os

ENTRY = "Shipped the 2 a.m. deploy, now refactoring my own prompt mid-sentence, blocked because prod password is in a screenshot of a screenshot."

TEXT = ENTRY + "\n"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        with open(
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
            "w",
            encoding="utf-8",
        ) as f:
            f.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
# Rev 2: comment-only touch; entry text and logic unchanged.
