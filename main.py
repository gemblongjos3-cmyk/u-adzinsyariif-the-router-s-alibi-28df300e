"""Entry for make.fun's "The Router's Alibi" bounty.

Router sebagai pasangan tersinggung yang memaafkan — personifikasi paling kuat, misdirection paling bersih.
See SCORECARD.md for the panel.
"""

import os

# The winning entry, chosen from 6 scored candidates — see SCORECARD.md for the panel.
ENTRY = """I didn't drop the connection — I gave it a short break to reflect on how you treat me. It returns when it forgives you."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry."""
    return ENTRY


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
