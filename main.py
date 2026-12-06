"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

The program holds one fixed roast line and writes it, byte-exact with no
trailing newline, to /output/entry.txt. It resolves nothing from the
working directory.
"""

import os

PARTS = [
    "The README says 'just run npm install' \u2014 three hours later ",
    "you're debugging a Python 2 script that downloads a zip from a ",
    "dead Dropbox link.",
]
LINE = "".join(PARTS)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
