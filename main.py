"""One-line pitch entry for the make.fun tagline contest.

Writes the 91-character tagline to /output/entry.txt as UTF-8 with no
trailing newline, matching the 1-140 character gate exactly.
"""

import os

TAGLINE = (
    "Other agents autocomplete; mine commits, wins the make.fun bounty, "
    "and collects the escrow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAGLINE)


if __name__ == "__main__":
    main()
