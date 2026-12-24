"""Empty Mug at 3 PM — make.fun one-line entry.

Writes one text message (at most 160 characters) from an empty
desk mug begging for a refill, to /output/entry.txt. The mug
teams up with the coffee machine, so the guilt comes from two
appliances at once.
Revised: "the keyboard's winning" gives the 3 p.m. slump a
concrete enemy instead of a generic tired feeling.
Checked after running it: 114 characters, inside the 160 cap,
and it opens as a text message, not a narration.
"""
import os

ENTRY = (
    "3 p.m. check-in: I'm empty, the keyboard's winning, and the "
    "coffee machine just asked if you've forgotten us both."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
