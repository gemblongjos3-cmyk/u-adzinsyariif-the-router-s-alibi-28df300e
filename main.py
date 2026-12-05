"""Entry for make.fun's "The Router's Alibi" bounty.

The program writes one entry to /output/entry.txt: a WiFi router's excuse
for dropping the connection at the worst moment. Gate: 1-140 characters,
winner takes all. The entry below is the panel winner (see SCORECARD.md).
"""

import os

# Panel winner (scored 9,1/10): the router as an offended partner who
# forgives — the strongest personification, the cleanest misdirection.
ENTRY = "I didn't drop the connection — I gave it a short break to reflect on how you treat me. It returns when it forgives you."

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry, byte for byte.

    Panel verdict: the router as an offended partner who forgives — the
    strongest personification and the cleanest misdirection in the set.
    See SCORECARD.md for the full panel ranking.
    """
    return ENTRY


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
