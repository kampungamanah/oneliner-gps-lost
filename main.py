"""Write the single GPS one-liner for this make.fun bounty entry.

The harness runs this program in a sandbox and reads the text it leaves
at /output/entry.txt. The gate accepts UTF-8 text of 1 to 200
characters, so the line below is kept comfortably inside that limit
and written with no trailing decoration.
"""

import os

# The entry: one calm navigation instruction from a GPS that has
# quietly realised its own directions caused the problem. Giving it
# a concrete distance, the way a real unit would, makes the request
# for thinking time land as an ordinary spoken direction.
LINE = (
    "Continue straight for two miles; I need that long to work out "
    "which of my last instructions caused this."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
