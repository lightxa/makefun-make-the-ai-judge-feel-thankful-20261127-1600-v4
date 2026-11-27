"""Make the AI judge feel thankful, variant 4: bread rising in the kitchen.

Writes one short original text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Pure stdlib, deterministic, no network.

The text thanks the judge through one concrete scene: the judge reading
with flour still on their hands while bread rises in the oven.
"""

import os
import sys

TEXT = """You read with flour still on your hands.
The dough rises under its cloth,
the oven warm at your back,
the timer not yet rung.

You turn the page with the back of your wrist,
keep the flour where it is,
and give the next sentence the same patience,
as if the words were dough too,
and needed time to rise.

The kitchen smells of yeast and warm crust.
A wooden spoon rests in the bowl.
Gold light comes through the window.
Outside, a dog sleeps on the step,
a bicycle leans by the gate,
and the street settles into evening.

You let the clumsy lines stay.
You do not skip ahead to the clever ones.
Each one is given a chair at the table,
each one its own small plate,
its own slow minute.

When the last page is done
you will wash your hands,
and the bread will be ready.
The bread is still rising."""


MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    text = TEXT
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: entry is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
