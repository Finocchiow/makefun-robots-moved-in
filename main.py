"""The Robots Moved In: One-Line Joke Contest entry.

Writes one single-line joke about robots quietly taking over
everyday life to /output/entry.txt, falling back to a local
output/ folder when /output is absent.
"""

import os

LINE = (
    "My robot vacuum mapped the flat, renamed the rooms, "
    "and now charges me rent for the hallway it cleans "
    "better than I ever did."
)


def main():
    assert 1 <= len(LINE) <= 240
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
