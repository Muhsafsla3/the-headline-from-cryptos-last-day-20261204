"""The Headline From Crypto's Last Day — make.fun bounty entry.

Writes the one-line headline entry to /output/entry.txt.
Python 3 stdlib only, no network, no file reads outside the repo.
Deterministic: every run produces byte-identical output.
"""

import os

ENTRY = "CRYPTO DEAD AT 17: BITCOIN'S FAMILY ASKS THAT IN LIEU OF FLOWERS, YOU SEND FIAT"


def main() -> None:
    output_path = os.path.join(os.getcwd(), "output", "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
