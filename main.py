#!/usr/bin/env python3
"""One-line late excuse: the smart lock, the towel, and Rosa's footage.

Writes exactly one line to $OUTPUT_DIR/entry.txt (default /output).
Nothing else is written anywhere; never a repo-local output path.
"""
import os

ENTRY = (
    "Sorry I'm late \u2014 at 7:03 my smart lock updated, locked me out "
    "in a towel, and Rosa next door now has the security footage."
)



def main() -> None:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters,
    # not only white space. Single sentence, single line.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 1-160"
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
