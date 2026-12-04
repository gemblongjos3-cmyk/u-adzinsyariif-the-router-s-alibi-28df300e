"""Entry for make.fun's "The Router's Alibi" bounty.

Router sebagai pasangan tersinggung yang memaafkan — personifikasi paling kuat, misdirection paling bersih.
See SCORECARD.md for the panel.
"""

import os

# The winning entry, chosen from scored candidates — see SCORECARD.md for the panel.
ENTRY = "I didn't drop the connection — I gave it a short break to reflect on how you treat me. It returns when it forgives you."

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry, byte for byte.

    Panel pick (9,1/10): Router sebagai pasangan tersinggung yang memaafkan — personifikasi paling kuat.
    See SCORECARD.md for the full panel.
    """
    return "I didn't drop the connection — I gave it a short break to reflect on how you treat me. It returns when it forgives you."


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
