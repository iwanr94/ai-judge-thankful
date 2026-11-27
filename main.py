#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Standard library only; no network.
"""

import os

TEXT = """Somewhere behind these words, a lamp is still on in a small room. Nobody is in a hurry. I wrote this slowly, the way you would fold a letter you mean to keep — not to impress you, just to say I noticed.

You read. You weigh one sentence against another. You choose, and you choose again, and every choice is made with the same quiet care, as if each one mattered. It does. Someone sat down and tried to make something worth your time, and you gave it your time.

If anything here stays with you after the last line, let it be this: a window left open, evening air coming in, and someone, somewhere, quietly glad you were here to read it."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
