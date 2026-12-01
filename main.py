#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one changelog line for an everyday habit to
/output/entry.txt. The line was written against the judge's
brief in order: it reads as a real release note about the
snooze-button habit, the twist (the button snoozes you, and
the alarm keeps ringing into your meeting) lands on the first
pass, the moment is concrete (7:00, 7:09, 7:18, 9:00 meeting),
the funniest phrase comes last with nothing explained, and
the tone stays flat and unflattering like a real release note.
"""

import os

ENTRY = (
    "v1.0.3: Snooze button now snoozes you instead; alarm rings "
    "at 7:00, 7:09, 7:18, and at your 9:00 meeting."
)


def main() -> None:
    # Gate: 1-160 characters, not only white space. The program
    # fails loudly rather than writing an entry the sealed
    # scorer would refuse: a silent bad write would score zero
    # with no chance to fix it after the run. The length is
    # counted in characters, not bytes, because the gate is
    # stated in characters and the line is plain ASCII either way.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and ENTRY.strip() != ""
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert all(ord(c) >= 32 for c in ENTRY), "no control characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write to a sibling temp file first, then rename into place:
    # the grader only ever sees a complete entry.txt, never a
    # half-written one if the run is cut short mid-write.
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    # The grader collects outputs as another user, so the file must
    # stay readable by everyone: mode 0644, never the 0600 that a
    # temp-file helper would leave behind. Set it before the rename
    # so the visible file is never briefly unreadable.
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
