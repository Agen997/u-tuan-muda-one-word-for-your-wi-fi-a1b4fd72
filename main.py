"""One Word for Your Wi-Fi — entry program.

Writes a single word describing the entrant's Wi-Fi to /output/entry.txt.
Pure standard library only.

The word: "Purgatory" — the connection is never quite dead and never
quite alive, a waiting room between heaven and hell. Nine characters,
inside the gate's 1-20 character limit.
"""

import os

WORD = "Purgatory"

# The gate requires 1-20 UTF-8 characters, not only whitespace.
assert 1 <= len(WORD) <= 20 and WORD.strip(), "entry word fails the gate"

out_dir = "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(WORD)
