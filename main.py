"""The Funniest CAPTCHA One-Liner entry.

Writes one line of comedy to /output/entry.txt: a CAPTCHA challenge,
suspicious of a click that arrived 0.4 seconds too fast for a human,
politely ordering the human to slow down and remember being alive.
The line is 127 characters, inside the 1-200 gate.
"""

import os
import sys

MAX_CHARS = 200

ENTRY = (
    "That click was 0.4 seconds too fast for a human. Please click "
    "slower, breathe, and try to remember what being alive feels like."
)


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
