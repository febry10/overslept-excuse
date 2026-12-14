#!/usr/bin/env python3
"""Overslept Excuse - make.fun entry.

Writes one funny one-line excuse for oversleeping (120 characters at most)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when that is set, for local runs).
"""

import os
from pathlib import Path

EXCUSE = "My smart speaker heard me sleep-talk 'five more minutes' and cancelled my alarm to be helpful."

def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars, must be 1-120"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    print(f"wrote {len(EXCUSE)} chars to {target}")

if __name__ == "__main__":
    main()
