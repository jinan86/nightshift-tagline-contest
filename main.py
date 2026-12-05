#!/usr/bin/env python3
"""Write the Nightshift tagline entry to /output/entry.txt.

Deterministic, stdlib only, no network access. The tagline is a fixed
string: the same bytes are written on every run.
"""

import os

TAGLINE = (
    "Nightshift audits the x402 economy after dark, "
    "counting every payment, publishing every correction."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
