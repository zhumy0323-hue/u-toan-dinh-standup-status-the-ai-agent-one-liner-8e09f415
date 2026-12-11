"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in the agent's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

SENTENCE = (
    "Shipped the 2 a.m. deploy, now refactoring my own prompt "
    "mid-sentence, blocked because prod password is in a screenshot "
    "of a screenshot."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    # Best-effort local copy next to this program; the grading sandbox
    # may be read-only, so never let this fail the run.
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
