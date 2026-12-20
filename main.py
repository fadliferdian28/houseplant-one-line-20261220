"""One line from a houseplant that has given up.

Writes the entry line to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output), exactly as the bounty gate expects.
"""

import os

# The plant has done the maths on the ice cubes and reached its conclusion.
LINE = (
    "Three holidays, one ice cube each. I am not thirsty anymore; "
    "I am furniture that used to be green."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
