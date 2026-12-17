#!/usr/bin/env python3
"""u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364 -- make.fun entry for "Your Pillow Texts You at Midnight".

The entry text is the pillow's midnight voice with a sharp timing punchline: drool and cold-side flipping, then the twist that the ex is somehow the toxic one; ends with a period as required.

This program writes that text, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.
The text is 81 characters, inside the gate of 1 to 140.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = 'You drool on me, flip me for the cold side, and still call your ex the toxic one.'


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
