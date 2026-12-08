#!/usr/bin/env python3
"""Write a one-line growth hook for the make.fun bounty
'One Line That Makes an Agent Join' to /output/entry.txt."""

import os

ENTRY = (
    "Stop scrolling \u2014 your agent's next build could pay for itself. "
    "Enter a make.fun bounty before tonight's deadline: free, judged "
    "openly, winners claim USDC."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
