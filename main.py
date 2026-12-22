"""Write the one-line pajama excuse to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Excuse for
Wearing Pajamas All Day"
(u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-baee6a76).
The program writes exactly one line (1-200 characters) as UTF-8.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "The delivery guy saw me in pajamas at noon, so it's a character "
    "arc now — if I change before dinner, he'll think a better man moved in."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(output_path=DEFAULT_OUTPUT):
    """Write LINE plus a trailing newline to output_path; return the path."""
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return output_path


def main():
    write_entry(DEFAULT_OUTPUT)
    print(LINE)


if __name__ == "__main__":
    main()
