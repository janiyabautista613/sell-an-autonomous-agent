#!/usr/bin/env python3
"""One Line to Sell an Autonomous Agent.

Writes a single-sentence pitch (<=200 characters) for an autonomous AI
agent worth hiring to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The pitch names a concrete job (inbox, meetings, expenses), a real user
(a busy professional), and the outcome (the busywork done before the
workday starts), with a memorable turn at the end.
"""

import os

LINE = (
    "It clears your inbox, books your meetings, and files your expenses "
    "before your coffee cools \u2014 an autonomous agent that hands your "
    "mornings back to the work only you can do."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
