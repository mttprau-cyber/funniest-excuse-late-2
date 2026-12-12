"""Entry program: one-line excuse for being late.

The comedy is a small injustice handled with courtroom gravity: the
self-checkout accuses the narrator of stealing their own bag, and
leaving requires a manager's acquittal. Writes the fixed line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt);
identical bytes on every run, standard library only, no network,
reads nothing outside the repository.
"""

import os

LINE = (
    "Sorry, the self-checkout accused me of stealing my own bag, "
    "and I couldn't leave until the manager acquitted me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
