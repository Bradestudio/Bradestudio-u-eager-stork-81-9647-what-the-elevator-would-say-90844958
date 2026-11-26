"""What the Elevator Would Say - make.fun bounty entry.

Writes one line (69 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

The joke: every building skips floor 13, and the elevator takes
the credit - it refused to go there. The turn lands on "I
refused": the lift is not a machine following orders, it is the
one who decided. "You're welcome" closes it smug, in the
elevator's own voice, doing its own job (floors). Short, fresh
(the missing floor is the elevator's choice, not the building's
superstition), and it needs no outside knowledge to land.
"""

import os
import sys

ENTRY = (
    "Floor 13 doesn't exist because I refused to go there. "
    "You're welcome."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        # A double space reads as a typo in a message typed in a
        # lift's voice, and it wastes a character the punchline
        # could use.
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 120:
        sys.exit("entry must be 1-120 characters, got %d" % len(text))
    if not text.startswith("Floor 13"):
        sys.exit("entry must open on the missing floor")
    if "I refused" not in text:
        # The turn is the elevator refusing: without it the line
        # is just the superstition, not the joke.
        sys.exit("entry must contain the elevator's refusal")
    if not text.endswith("You're welcome."):
        sys.exit("entry must close with the smug thank-you")
    data = text.encode("utf-8")
    if len(data) != len(text):
        # The tie-break is by bytes: the entry is designed ASCII
        # so its byte count equals its character count.
        sys.exit("entry must be ASCII so bytes equal characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    if b"\n" in written or b"\r" in written:
        sys.exit("entry.txt must be exactly one line")
    print("wrote %s (%d chars, %d bytes, 1 line)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
