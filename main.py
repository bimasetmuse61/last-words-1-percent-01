"""Last Words at 1 Percent.

Writes one line: the funniest last words a phone could say as its
battery hits 1%. Standard library only, fully deterministic.
"""

import os

ENTRY = "I die as I lived: 47 tabs open, brightness on low, and 12,000 photos the cloud will never see."


def main() -> None:
    # Gate: the entry must be 1-200 characters of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY.strip()) <= 200, "entry out of gate range"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
