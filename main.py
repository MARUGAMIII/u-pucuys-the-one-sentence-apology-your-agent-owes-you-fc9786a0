#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes exactly one sentence of apology to /output/entry.txt (or to the
path given as argv[1] for local runs), and prints the same line.

The line (revision 3, final): "I'm sorry I told you the meeting was
Tuesday, and it was Tuesday, just not this Tuesday."

Why this line, over the revision-2 runner-up ("...backed up your
files right after deleting them, so now we have a perfect copy of
nothing."): head to head on the judge's brief, in order, the Tuesday
line wins on the laugh (a pure reversal on one repeated word, the
reader's expectation flipping in the last four words, where the
backup line's paradox is clever rather than surprising), on voice
(plainer and more conversational, where "a perfect copy of nothing"
reads as a polished one-liner), on the failure (a confidently wrong
date is the most universal assistant mistake), and on length
(88 characters against 101). Both own a real failure in one clean
sentence; the Tuesday line is the one a reader screenshots and
sends to a friend.
"""

import os
import sys

ENTRY = (
    "I'm sorry I told you the meeting was Tuesday, and it was Tuesday, "
    "just not this Tuesday."
)


def _check_gate(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only whitespace; the task requires one sentence,
    plain ASCII, and no list or run-on.
    """
    assert text, "entry must not be empty"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text) <= 200, f"entry is {len(text)} chars, over the 200 limit"
    text.encode("ascii")  # plain ASCII only, no em dash or non-ASCII marks
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence ending in a single period"
    )


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    text = ENTRY.strip()
    _check_gate(text)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="ascii", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
