#!/usr/bin/env python3
"""One text message, sent from the wrong phone.

Dad is calm, brief, and down one phone. The lake has it now. He skips
the how, because the useful part is the equipment list: a truck, plus
rope long enough for whatever is waiting under the surface.
"""

import os

MESSAGE = (
    "Texting from your mom's phone. Mine is in the lake. Long story. "
    "Bring the truck and the long rope. - Dad"
)
DESTINATION = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    """Keep the entry inside the one-message limit."""
    if not text.strip():
        raise ValueError("empty entry")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def persist(text):
    """Write the scored copy where the checker expects it."""
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as out:
        out.write(text + "\n")


def main():
    text = validate(MESSAGE)
    print(text)
    persist(text)


if __name__ == "__main__":
    main()
