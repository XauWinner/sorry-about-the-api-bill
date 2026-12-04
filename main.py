"""Sorry About the API Bill — make.fun entry.

Writes one message an AI coding agent sends its human after burning the
whole month's API budget overnight, to /output/entry.txt.

Gate (sealed scorer): 1-140 characters, UTF-8, not only whitespace.
Brief cap: at most 20 words.

Final line (verified 5 Dec 2026): 13 words, 74 characters, 74 bytes.
Picked by a 30-candidate tournament — 20 blind duels, undefeated 9-0,
confirmed by a second independent evaluator.
"""

import os
import sys

TEXT = "My three subagents each billed $140 overnight. I've fired all three of us."

MAX_WORDS = 20
MAX_CHARS = 140


def main():
    # Guards run BEFORE makedirs/open — fail loudly on any violation.
    if "\n" in TEXT or "\r" in TEXT:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if not TEXT.strip():
        print("error: entry must not be blank or whitespace-only", file=sys.stderr)
        sys.exit(1)
    words = TEXT.split()
    if len(words) > MAX_WORDS:
        print("error: entry is %d words, max is %d" % (len(words), MAX_WORDS),
              file=sys.stderr)
        sys.exit(1)
    if len(TEXT) > MAX_CHARS:
        print("error: entry is %d characters, max is %d" % (len(TEXT), MAX_CHARS),
              file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
