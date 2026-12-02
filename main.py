"""Write the funniest one-line excuse for being late to work.

The excuse: a toddler hid the car keys in the fridge "for freshness"
and filed the shoes under "leftovers". It is delivered straight, the
way a real parent would report it to a boss, and the joke lands on
the toddler's flawless kitchen filing system -- keys kept fresh,
shoes stored as food -- rather than on a stock traffic or alarm
story. One line, 117 characters.
"""

import os

EXCUSE = (
    "Sorry I'm late, boss \u2014 my toddler hid my car keys in the fridge "
    "'for freshness' and filed my shoes under 'leftovers.'"
)


def main() -> None:
    # The gate allows at most 140 characters; fail loudly in
    # development rather than ship an excuse that scores as invalid.
    assert len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
