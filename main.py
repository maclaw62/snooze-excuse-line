"""Hitting snooze: the dream just reached the part where I am
awake, organised, and somebody else entirely.
"""

import os

LINE = (
    "Five more minutes - my dream just reached the part where I'm "
    "awake, organised, and somebody else."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one sentence, pleading with the alarm for five more


if __name__ == "__main__":
    main()
