"""Write the final boss name to /output/entry.txt.

The entry is a single boss name, one to three words, nothing else.
The sealed scorer requires UTF-8 text of 1 to 60 characters.
"""

import os
import sys

BOSS_NAME = "The Patient Maw"

# Why this name: most final bosses shout their threat — a dark lord, a
# shadow king, a devourer of worlds. This one waits. A maw is already a
# mouth big enough to end you; calling it patient makes the waiting itself
# the menace, and it is a pairing no other entry is likely to share. Three
# words, easy to say aloud, easy to remember days later, and it never has
# to explain what it is.


def main() -> int:
    text = BOSS_NAME.strip()
    if not (1 <= len(text) <= 60):
        print(f"entry must be 1-60 characters, got {len(text)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
