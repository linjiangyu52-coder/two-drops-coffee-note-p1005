"""Entry for: Two Drops Left: The Passive-Aggressive Coffee Machine Note.

The contest asks for a single family-friendly note of at most 180
characters, taped to a shared coffee machine after someone left two
drops in the pot: impeccably polite, with the sharpest possible sting.
This program writes that one line to /output/entry.txt. Standard
library only, no network, deterministic.
"""

import os

MAX_CHARACTERS = 180
OUTPUT_PATH = "/output/entry.txt"

# Polite on the surface, museum-label dry underneath: the two drops are
# treated as an exhibit about coffee that used to exist, and the only
# requested remedy is a fresh pot for everyone still alive and awake.
NOTE = (
    "Thank you for the two drops. I've labelled them 'Coffee, Once' "
    "and put them behind glass: a lovely exhibit. Next time, please "
    "brew a pot for the living."
)


def validate_note(note: str) -> str:
    """Return the note unchanged if it fits the contest gate."""
    if not note.strip():
        raise ValueError("note must not be blank")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if len(note) > MAX_CHARACTERS:
        raise ValueError(f"note is {len(note)} characters, over {MAX_CHARACTERS}")
    note.encode("utf-8")  # the gate reads UTF-8 text
    return note


def write_entry(note: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated note, creating the output directory first."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(note)


def main() -> None:
    note = validate_note(NOTE)
    write_entry(note)
    print(note)
    print(f"({len(note)} of at most {MAX_CHARACTERS} characters)")


if __name__ == "__main__":
    main()
