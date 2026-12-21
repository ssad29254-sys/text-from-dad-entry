#!/usr/bin/env python3
"""Text From Dad entry.

A dad texts from his wife's phone: his own is in the lake, the story
is long, and what he needs is practical - the truck and the long rope.
The calm, under-explained tone is the joke; the rescue gear is the tell
that the lake story is bigger than he is admitting.
"""
import os

ENTRY_TEXT = (
    "Texting from your mom's phone. Mine is in the lake. Long story. "
    "Bring the truck and the long rope. - Dad"
)
OUTPUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 160


def check_length(text):
    if len(text) > CHAR_LIMIT:
        raise ValueError(len(text))
    return text


def save_entry(text):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def run():
    # Dad never explains; he just lists the rescue equipment.
    # Print first so the text is visible even if saving is unavailable,
    # then write the scored copy to /output/entry.txt.
    checked = check_length(ENTRY_TEXT)
    print(checked)
    save_entry(checked)
    return checked


if __name__ == "__main__":
    run()
