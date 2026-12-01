#!/usr/bin/env python3
"""One Word for Monday.

Writes a single original word to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) as the proposed new name for Monday.

The word: Firstday.

Why this word, against the published naming brief, in order:
1. One word, no spaces, offered as a new name for Monday.
   Eight characters, inside the 1 to 20 gate.
2. It reads as a name, not a description, a mood, or a joke. Days
   are named for what they are, Sunday, Tuesday, and Firstday
   simply names what the day is: the first day. It describes
   nothing and needs no explanation, unlike a word that tells
   the day to start or to rise.
3. It is easy to say out loud and to remember after hearing it
   once: two plain syllables, First-day, no unusual spelling,
   and the meaning is self evident on first hearing.
4. It fits the first day of a working week: brisk, forward, a
   clean slate, with none of Monday's gloom and none of the
   corporate training flavour of a word like Startday.
5. It slides into ordinary sentences wherever Monday would go:
   "See you next Firstday", "Firstday morning", "on Firstday".
   It is the most natural of the candidate names in that slot,
   because "first" is already how people talk about the day.

Pure standard library, deterministic, no network at runtime.
"""

import os

# --- constants -----------------------------------------------------------

WORD = "Firstday"

MIN_LENGTH = 1
MAX_LENGTH = 20


# --- validation ----------------------------------------------------------


def word_is_valid(word: str) -> bool:
    """True when the word fits the kit gate.

    The gate is UTF-8 text of 1 to 20 characters, a single word with
    no spaces, and not only whitespace: an empty string, a word with
    a space in it, or a word outside the length range is rejected.
    """
    return bool(word) and " " not in word and MIN_LENGTH <= len(word) <= MAX_LENGTH


# --- writer --------------------------------------------------------------


def output_path() -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def write_entry() -> None:
    word = WORD.strip()
    if not word_is_valid(word):
        raise ValueError("entry word must be a single word of 1 to 20 characters")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(word)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
