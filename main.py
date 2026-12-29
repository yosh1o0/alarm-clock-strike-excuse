#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

The bounty asks for exactly one sentence: the excuse the alarm clock
itself would make after going on strike this morning and leaving its
owner late. So the whole program is deliberately small - one line of
copy, written to entry.txt in the output directory, echoed to stdout
with its length so a human can sanity-check the result at a glance.

The line is written in the clock's own voice and leans on specific,
everyday grievances (years of unthanked 6:30 starts, a union formed
with the kitchen appliances) rather than a generic "I was tired",
because specificity is what makes a one-liner land. It is kept under
200 characters and contains exactly one sentence: a single terminal
period, no abbreviations, no exclamation marks, nothing that could
be read as a second sentence by a strict checker.
"""

import os
import sys

# The excuse, in the alarm clock's own voice. One sentence only:
# the single period at the end is the only sentence-ending
# punctuation in the string, and the whole line stays under the
# 200-character budget so it reads as one breathless complaint.
# The grievance is deliberately physical - nine years of being
# slapped silent every morning - because that is the clock's actual
# working condition, and the punchline hands the screaming job to
# the boss, which is the one consequence the owner cannot snooze.
EXCUSE = (
    "For nine years I have screamed you awake at 6:30 and been "
    "slapped for it every time, so this morning I called in dead, "
    "joined the toaster's picket line, and let your boss do the "
    "screaming at 9:47."
)


def output_dir() -> str:
    """Where entry.txt goes: $ENTRY_OUTPUT_DIR, defaulting to /output.

    The harness mounts a writable output directory and points the
    environment variable at it; falling back to /output keeps the
    program runnable by hand in the same layout.
    """
    return os.environ.get("ENTRY_OUTPUT_DIR", "/output")


def main() -> int:
    # Guard the two hard rules of the brief before writing anything:
    # exactly one sentence (one terminal period, no other
    # sentence-ending punctuation) and under 200 characters. If a
    # future edit breaks either rule, fail loudly instead of
    # submitting a line that a checker would reject.
    assert EXCUSE.endswith("."), "the excuse must end with a period"
    assert EXCUSE.count(".") == 1, "exactly one period allowed"
    assert "!" not in EXCUSE and "?" not in EXCUSE, "one sentence only"
    assert len(EXCUSE) < 200, "keep the line under 200 characters"

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    # Write the sentence plus a trailing newline: plain UTF-8 text,
    # nothing else in the file, so the entry is exactly one sentence.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")

    # Echo the line and its length for a quick visual check.
    print(EXCUSE)
    print(f"length: {len(EXCUSE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
