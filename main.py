"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home. The trick is the kerisik
step of rendang -- toasting grated coconut until it smells like popcorn
before the long, low simmer that beads oil on top.
"""

import os

LINE = (
    "Grandma's beef rendang: toast grated coconut till it smells like "
    "popcorn and turns the colour of weak tea, then simmer low till "
    "oil beads on top — neighbours invent errands past our door."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local runs without a writable /output fall back beside the script.
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        with open(os.path.join(local, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
