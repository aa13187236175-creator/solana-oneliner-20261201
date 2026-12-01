#!/usr/bin/env python3
"""Entry for make.fun's "The Solana One-Liner Open" bounty.

Writes one funny one-line take on Solana to /output/entry.txt.
"""

import os

LINE = (
    "I bought Solana for the speed and stayed for the "
    "scheduled unscheduled outages."
)


def main() -> None:
    """Write the one-liner to the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
