"""Museum of the year 3000.

Entry for the make.fun bounty
u-donrulezz-museum-of-the-year-3000-b727a0bb.

The label: a museum in the year 3000 exhibits an ordinary
plastic fork from today. The deadpan label notes that our
ancestors used these forks for twenty minutes, then preserved
them in landfills for four hundred years. The joke is the
museum's own voice — a disposable object treated as a relic
worth preserving, and the preservation is exactly what we did
to it. A reader who has never seen a fork in use still gets
the absurdity at once.

The program writes the single museum label to /output/entry.txt.
"""

import os

ENTRY = (
    "Fork, disposable. Our ancestors used these for twenty "
    "minutes, then preserved them in landfills for four hundred "
    "years."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
