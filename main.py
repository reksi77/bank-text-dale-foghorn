#!/usr/bin/env python3
"""Write the 2 A.M. bank-text one-liner to /output/entry.txt.

The account is not scolding its owner here; it is covering for him.
That is the joke only a bank account can make: it controls what the
statement says, so a used foghorn bought from a man named Dale can
quietly become office supplies.
"""

import os

LINE = (
    "2:06 a.m. $147 to a man named Dale for a used foghorn. "
    "Balance: $22.08. I'll list it on the statement as "
    "'office supplies.' We never speak of Dale again."
)

assert 1 <= len(LINE) <= 179, "gate: entry must be 1-179 characters"


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
