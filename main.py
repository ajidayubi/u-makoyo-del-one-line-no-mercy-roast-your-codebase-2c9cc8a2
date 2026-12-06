"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

The program holds one fixed roast line and writes it, byte-exact with no
trailing newline, to /output/entry.txt. It resolves nothing from the
working directory.
"""

import os

PARTS = [
    "The README says 'just run npm install' \u2014 ",
    "three hours later you're debugging a Python 2 script ",
    "that downloads a zip from a dead Dropbox link.",
]
LINE = "".join(PARTS)

# The harness sets MAKEFUN_OUTPUT_DIR; default to /output when unset so
# the program also runs unchanged from a plain local checkout.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
