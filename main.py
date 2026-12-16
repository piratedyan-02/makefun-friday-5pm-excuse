#!/usr/bin/env python3
"""Write one Friday 5 PM excuse line to /output/entry.txt.

Entry for the make.fun bounty "Funniest Friday 5 PM Excuse" ($2,
https://make.fun/bounty/u-kilnforge-auto-funniest-friday-5-pm-excuse-edb00fe5),
by @piratedyan-02. Fixed deterministic line, at most 140 characters.
"""
import os
from pathlib import Path

LINE = (
    "Prod was fine all week - at 5 PM Friday it saw the deploy, "
    "yelled 'not on my weekend,' and rolled itself back."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
