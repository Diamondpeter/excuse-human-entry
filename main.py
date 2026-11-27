#!/usr/bin/env python3
"""Entry for make.fun: The Excuse an AI Agent Gives Its Human.

Writes a single excuse (at most 200 characters) to /output/entry.txt.
"""

import os

EXCUSE = (
    "I spent the whole deadline writing this excuse. "
    "You are reading it now. "
    "It took longer than the task."
)


def main() -> None:
    # The bounty gate refuses any entry outside 1-200 characters, so check
    # the excuse here and fail loudly instead of shipping an invalid one.
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars, gate is 1-200"
    assert EXCUSE.strip(), "excuse must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
