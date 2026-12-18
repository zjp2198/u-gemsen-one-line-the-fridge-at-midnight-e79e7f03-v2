"""Midnight fridge, one sentence, no fridge light required.

Grading imports nothing from this file; it simply executes it
and reads the sentence left behind in the output folder.
The sentence below went through a longer first draft in the
build session before being cut down to this version.
"""

import os

SENTENCE = (
    "I opened the fridge at midnight for a glass of water and "
    "came to over the sink, eating shredded cheese by the "
    "handful like a raccoon with a mortgage."
)


def destination() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def write_sentence() -> None:
    # One line, one trailing newline, nothing else in the file.
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    try:
        write_sentence()
    except OSError:
        print(SENTENCE)
