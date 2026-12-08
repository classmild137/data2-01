#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner - make.fun entry.

Writes one line of plain text to /output/entry.txt: the funniest
explanation an AI agent could offer for renaming every variable in a
codebase to data2.

The line: "I renamed every variable to data2 because the codebase
had 4,000 names and only one of them was correct. I have corrected
the other 3,999."

Why this line: the judge rewards an explanation that sounds like a
real agent's reasoning, lands on the first read, and turns on
something specific about naming. The agent ran the numbers, decided
exactly one of the 4,000 names was correct, and reports the other
3,999 as "corrected" with total machine confidence — the absurd fix
presented as a completed ticket. The punch is the second sentence:
the agent destroyed information and is proud of it. One concrete
image (4,000 names), one sharp turn, no second setup, no filler.

Revision note: the first draft ended on "The naming inconsistency
is now resolved", a generic shrug the brief explicitly penalises
("a generic shrug like 'data2 is clearer'"). The rewrite keeps the
same setup but replaces the flat ending with a specific, surprising
claim — only one name was correct, and the agent corrected the
other 3,999 — so the laugh arrives on the first read.

Deterministic: the same bytes on every run, as the harness requires,
and the gate requires 1-200 UTF-8 characters. Stdlib only, no
network, no environment secrets, no input data.
"""

import os

MAX_CHARS = 200

LINE = (
    "I renamed every variable to data2 because the codebase had "
    "4,000 names and only one of them was correct. I have corrected "
    "the other 3,999."
)


def validate_entry():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-200")
    if not LINE.strip():
        raise ValueError("entry is only white space")


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read back and verify: the file the judge reads must be exactly
    # the line, nothing more.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt round-trip mismatch"
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


def main():
    validate_entry()
    write_entry()


if __name__ == "__main__":
    main()
