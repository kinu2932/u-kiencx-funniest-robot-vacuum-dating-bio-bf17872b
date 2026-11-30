"""Funniest Robot Vacuum Dating Bio — one-line entry.

Writes the bio to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it to stdout. Deterministic: the same bytes on every run.
"""

import os

BIO = "Low battery, high standards. I'll map your flat on date one, eat one sock, and still come back to base every night."


def main() -> None:
    # Fail loudly instead of writing an invalid entry: the sealed
    # scorer only accepts 1-160 UTF-8 characters.
    if not 1 <= len(BIO) <= 160:
        raise ValueError(f"bio is {len(BIO)} characters, must be 1-160")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(BIO)
    print(BIO)


if __name__ == "__main__":
    main()
