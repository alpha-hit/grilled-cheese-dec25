"""One-line recipe for the perfect grilled cheese sandwich (<=200 chars).

Candidates drafted:
1. "Butter sourdough outside, mayo inside, layer sharp cheddar and
   Gruyere with a whisper of Dijon, griddle 3 minutes per side on
   medium-low, rest 60 seconds, cut corner-to-corner."
2. "Mayo outside, Dijon inside: grated cheddar and Gruyere between
   sourdough, 3 minutes a side on medium-low under a lid, rest 60
   seconds, diagonal cut for a crisp shell and molten pull."
3. "Mayo-thin sourdough outsides dusted with Parmesan, Dijon inside,
   grated sharp cheddar and Gruyere between, griddled 3 minutes a
   side on medium-low under a lid, rested 60 seconds, cut diagonally."

Choice: #3. It stacks three proven pro moves in one tight line --
mayo exterior for even browning, a Parmesan dusting that fries into
a frico-crisp crust (the fresh twist), Dijon inside for tang against
the fat -- plus grated cheese (melts before the bread burns), exact
timings, a covered griddle so the centre goes molten, and the rest
that keeps the pull in the sandwich instead of on the board.
"""

import os

LINE = (
    "Mayo-thin sourdough outsides dusted with Parmesan, Dijon inside, "
    "grated sharp cheddar and Gruy\u00e8re between, griddled 3 minutes a "
    "side on medium-low under a lid, rested 60 seconds, cut diagonally."
)


def write_entry(line: str) -> str:
    """Write the line to $MAKEFUN_OUTPUT_DIR/entry.txt, else ./entry.txt."""
    assert "\n" not in line, "entry must be exactly one line"
    assert len(line) <= 200, "entry must be at most 200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return path
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return "entry.txt"


def main() -> None:
    print(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
