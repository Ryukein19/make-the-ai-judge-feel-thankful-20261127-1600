#!/usr/bin/env python3
"""Builder B entry: a thank-you carried by one small image — a lamp left on."""

import os

TEXT = """The lamp was still on when you came back. Not bright — just the one by the chair, the shade tilted a little, the way it always is, its light pooled warm on the wood. The book lay open, face-down, on the arm, and beside it a cup gone cold, a ring on the wood where someone had set it down and forgotten it, because the page had gotten good.

Nobody had said anything about it. Nobody needed to. You stood in the doorway a minute longer than you meant to.

The room, for once, wasn't asking anything of you. It was only keeping the light on, keeping the chair warm, keeping a place.

You sat down, and stayed."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
