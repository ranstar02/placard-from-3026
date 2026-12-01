"""Placard from 3026 — a museum wall card for a 2026 household object.

The program writes one deadpan sentence to /output/entry.txt: a year-3026
gallery label for a braided charging cable. The joke works because the label
treats a boring nightly habit — plugging a cable into the wall — as if it
were the care of a sacred artifact, and only at the end reveals what the
cable really fed: the small glass rectangle where its owner lived their
friendships, their work, and most of their arguments. One sentence, one
line, no wink.
"""

import os

LINE = "Braided charging cable, 2026: each night its owner plugged one end into the wall and the other into the small glass rectangle through which they conducted their friendships, their work, and most of their arguments."


def main() -> None:
    # Self-check: one sentence, 1-280 characters, no newline inside.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert LINE.endswith(".") and LINE.count(".") == 1, "must be exactly one sentence"
    assert "\n" not in LINE and LINE.strip() == LINE, "single line, no padding"

    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            break
        except OSError:
            continue
    else:
        raise OSError("could not write /output/entry.txt or ./output/entry.txt")

    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
