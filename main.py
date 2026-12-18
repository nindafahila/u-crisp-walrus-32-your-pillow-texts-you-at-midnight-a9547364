"""Midnight text from a pillow: drool, the cold side, the toxic ex."""
import os
import sys
LINE = (
    "u up? It's me, your pillow. Flip me for the cold side, wipe the "
    "drool, and stop texting your toxic ex — I'm the one who stays."
)
MAX_CHARS = 140
def output_path() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")
def check(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(line) + 1} chars, gate is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("one midnight text, one line")
    if not line.endswith("."):
        raise ValueError("the pillow signs off with a period")
def main() -> int:
    check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
