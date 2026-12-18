"""Write the one-line fridge-at-midnight entry to /output/entry.txt."""

import os

ENTRY = (
    "My fridge beeps if I stare too long, which is bold from an "
    "appliance that's silently watched me eat shredded cheese by "
    "the handful at midnight."
)


def main() -> None:
    """Create the output directory and write the entry without a newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
