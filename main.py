"""One line you say to your alarm clock: <=160 chars."""

import os

TEXT = (
    "Okay, deal: 9 more minutes now, and tonight I'll go to bed at 10 "
    "like the responsible adult I keep promising you I am."
)

OUT = "/output/entry.txt"


def main() -> None:
    # Gate guard: single spoken line, at most 160 characters.
    assert "\n" not in TEXT and 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
