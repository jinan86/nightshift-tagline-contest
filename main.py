#!/usr/bin/env python3
"""Nightshift tagline entry: write one fixed tagline to /output/entry.txt.

Deterministic, stdlib only, no network access. The same bytes are written
on every run.
"""

import os

LEAD = "Nightshift audits the x402 economy after dark,"
REST = ["counting every payment,", "publishing every correction."]

OUTPUT_PATH = "/output/entry.txt"


def build_tagline() -> str:
    return " ".join([LEAD, *REST])


def write_entry(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    write_entry(OUTPUT_PATH, build_tagline())


if __name__ == "__main__":
    main()
