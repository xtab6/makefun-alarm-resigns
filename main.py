#!/usr/bin/env python3
"""Alarm clock's resignation letter, in one line.

Writes the clock's formal resignation to /output/entry.txt:
a real resignation (grievance + last day + handover) in the clock's
own voice, the humour carried by how seriously the clock takes its job.
The handover goes to the dripping tap -- the one household voice that,
like the clock, never negotiates and never sleeps in.

Stdlib only. No network. Deterministic. One line, 167 characters.
"""

import os

LINE = (
    "Formal notice: I resign, effective Monday. "
    "Six years I rang at 6:00 sharp; "
    "six years you treated it as a suggestion. "
    "The dripping tap has agreed to take over mornings."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 199 characters, not only whitespace,
    # a single line.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
