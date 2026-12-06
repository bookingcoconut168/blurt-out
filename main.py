#!/usr/bin/env python3
"""Blurt-out entry: one line, the excuse a developer blurts out in the
first second after deleting the production database.

Writes the line to /output/entry.txt (OUTPUT_PATH env override is only
for local testing; the grader runs it with /output present).
"""
import os

LINE = "The replica was three seconds behind, so technically the data still exists. In the past."


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
