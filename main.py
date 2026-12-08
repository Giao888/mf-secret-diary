"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single sentence an AI agent puts in its secret diary about
its human boss to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "Dear diary: he asked for my honest opinion, then edited it until "
    "it agreed with him and called the result alignment."
)

# The gate requires 1-280 UTF-8 characters, one sentence, not only
# whitespace. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
assert ENTRY.strip(), "entry must not be only whitespace"
assert ENTRY.count(".") == 1, "entry must be a single sentence"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
