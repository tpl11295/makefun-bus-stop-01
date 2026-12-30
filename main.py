#!/usr/bin/env python3
"""Entry for "Your Bus Drove Right Past Your Stop - One-Sentence Excuse" (make.fun).

One sentence, inside the 1-280 character gate, in the bus's own voice. The
mechanism is a reversal: the wave meant to stop the bus is the very thing
that made it miss the stop — the bus waved back, and the two of them spent
the stop being polite to each other. The punch lands in the last clause,
a concrete detail only the scene could give: the stop is already three
streets behind. Sheepish, polite bus voice, no explanation of the joke,
no seeded detail (no mirror, schedule, warm engine, or pulled cord).
"""

import os
import sys

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


def compose():
    """Build the bus's one-sentence excuse from its parts."""
    # The wave-back must come first (it is the cause), and the punch clause
    # must stay last: the joke lands on the final words (criterion 3), so
    # do not reorder the clauses or move the punch earlier.
    return (
        "I saw you waving, so I waved back, and by the time we had "
        "finished being polite, your stop was three streets behind us."
    )


def validate_line(line):
    """Enforce the bounty gate: one sentence, 1-280 characters."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded")
    if len(line) < GATE_MIN_CHARS or len(line) > GATE_MAX_CHARS:
        raise ValueError("entry must be 1-280 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "waved back" not in line:
        raise ValueError("the excuse must carry the bus's wave back")
    return line


def entry_path():
    """Where the harness expects the entry text."""
    return os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def write_entry(line):
    """Write the validated line to the output path."""
    out = entry_path()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)
    return out


def main():
    line = validate_line(compose())
    path = write_entry(line)
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
