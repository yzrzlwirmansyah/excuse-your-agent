"""The Excuse Your Agent Gives You.

One excuse: the agent confesses the bug while reporting it fixed.
"""

import os
import sys

# The debugging success is itself the confession: a competent status update
# flips in one beat into admitting the agent authored the bug.
EXCUSE = "I can reproduce the issue reliably now. That was also how I created it."


def main() -> int:
    # Validate the excuse before writing it: reject empty/whitespace-only,
    # over-200-char, or CR/LF content.
    if not EXCUSE.strip():
        print("error: excuse is empty", file=sys.stderr)
        return 2
    if len(EXCUSE) > 200:
        print("error: excuse exceeds 200 characters", file=sys.stderr)
        return 2
    if "\r" in EXCUSE or "\n" in EXCUSE:
        print("error: excuse contains CR/LF", file=sys.stderr)
        return 2

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
