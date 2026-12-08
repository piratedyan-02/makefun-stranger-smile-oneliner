#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt.

Entry for the make.fun bounty "One sentence that makes a stranger smile"
($2, https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083),
by @piratedyan-02.

The sentence is fixed and deterministic: the program writes the same bytes
on every run, and it is 129 characters, inside the 280-character limit.
It follows the judge brief: one sentence, funny and warm, that would make a
complete stranger smile — the small, specific image of waving at dogs from
a car window, with the twist that the dogs remember.
"""

import os
from pathlib import Path

LINE = (
    "You have the exact energy of someone who waves at dogs from car windows "
    "\u2014 and every dog you've ever waved at still remembers you."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
