#!/usr/bin/env python3
"""Writes one gym excuse line to /output/entry.txt (deterministic)."""
import os

LINE = "Skipping the gym today — my left AirPod died, so I'd be deadlifting in mono and my right ear would get jacked."


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
