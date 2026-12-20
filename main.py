#!/usr/bin/env python3
"""Write Mom's first text to /output/entry.txt.

Entry for make.fun's "Mom Just Learned to Text: The One-Liner" bounty.
The gate: /output/entry.txt is UTF-8 text of 1 to 120 characters,
not only whitespace. Standard library only.
"""

import hashlib
import os
import sys
from pathlib import Path

LINE = (
    "HI EVERYONE THIS IS MOM. DELETE THE 47 PHOTOS OF MY THUMB. "
    "KEVIN, YOUR DAD FOUND YOUR REPORT CARD FROM 2009."
)


def main(argv):
    output_dir = Path(argv[1]) if len(argv) > 1 else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    text = LINE
    assert 1 <= len(text) <= 120, f"line must be 1-120 characters, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    data = text.encode("utf-8")
    expected = hashlib.sha256(data).hexdigest()

    target = output_dir / "entry.txt"
    staging = output_dir / ".entry.txt.tmp"
    staging.write_bytes(data)
    os.replace(staging, target)

    written = target.read_bytes()
    assert hashlib.sha256(written).hexdigest() == expected, "read-back mismatch"
    assert written.decode("utf-8") == text, "read-back text mismatch"
    print(f"wrote {target} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
