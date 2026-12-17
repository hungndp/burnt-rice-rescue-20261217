"""Write the burnt-rice rescue entry (gate: 1-280 characters, 3 steps)."""

import os
from pathlib import Path

ENTRY = """1. Off heat; never stir/scrape. Spoon top layer into clean wide bowl, stopping just above scorched base—no char, best yield.
2. Lay bread on hot rice at once, cover 5 min; steam carries burnt smell into bread.
3. Discard bread, fork-fluff to vent steam, serve fluffy, not mushy."""


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-280")
    text.encode("utf-8")
    lines = text.splitlines()
    if len(lines) != 3 or [line[:2] for line in lines] != ["1.", "2.", "3."]:
        raise ValueError("entry must be exactly three numbered steps")
    if any("一" <= char <= "鿿" for char in text):
        raise ValueError("entry must be in English, not Chinese")


def output_path() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    readback = path.read_text(encoding="utf-8")
    if readback != ENTRY:
        raise RuntimeError("readback does not match entry text")
    validate(readback)
    print(f"wrote {len(readback)} characters to {path}")


if __name__ == "__main__":
    main()
