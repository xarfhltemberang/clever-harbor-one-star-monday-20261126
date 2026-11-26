#!/usr/bin/env python3
"""One Star for Monday — make.fun text bounty entry.

Writes a single-line, one-star restaurant review of Monday to
/output/entry.txt, with no trailing newline.

The line: a diner who waited all weekend for a table gets seated at
Monday instead — cold coffee, a missing server, and a bill that
arrives before they even sat down. The joke is Monday-specific
(the weekend is the table you wanted; Monday is what shows up),
it reads like a real diner's complaint, and it is short enough to
retype into a group chat without trimming a word. One line, no
hashtags, no stage directions, no explanation attached.
"""

import os

ENTRY = (
    "Waited all weekend for a table, got Monday instead. "
    "Coffee cold, server missing, and the bill arrived before I sat down. "
    "One star."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
