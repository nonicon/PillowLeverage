"""Pillow Leverage: one funny line from a pillow defending itself.

The program writes a single English line (at most 160 characters) to
entry.txt in the output directory, as the competition rules require.
The code relies solely on the Python standard library and always writes the same line.
"""

import os

LINE = (
    "I have your drool, your tears and your 2 a.m. confession. "
    "You call it oversleeping; I call it leverage."
)


def main() -> None:
    """Write the pillow's alibi to entry.txt in the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
