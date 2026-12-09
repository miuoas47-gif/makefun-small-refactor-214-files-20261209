#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes exactly one funny one-liner about a tiny refactor that touched
214 files to $OUTPUT_DIR/entry.txt, then exits 0. Deterministic: the
same bytes on every run. Standard library only, no network, no reads
outside the repository.
"""

import os
import sys

LINE = (
    "I renamed one variable and 214 files fell in line like ducklings; "
    "the PR description was just 'trust me' and somehow it merged."
)


def main() -> int:
    # Guard the contract: one line, plain text, 100-180 characters.
    assert "\n" not in LINE and 100 <= len(LINE) <= 180, "line out of spec"
    output_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
