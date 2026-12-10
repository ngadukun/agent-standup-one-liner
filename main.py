"""Write one AI-agent daily-standup status line to entry.txt.

The line reports, in the agent's own voice, what it shipped, what it is
doing now, and what is blocking it -- inside the 160-character cap.
Standard library only; safe to run read-only with CWD=/.
"""

import os
from pathlib import Path

# Final line (155 chars): the three standup beats are labelled outright --
# shipped a migration, doing the dedupe, blocked by Dave himself. The
# specific numbers keep it in an honest machine voice, and the blocker
# pays off the duplicate-Dave detail instead of adding a second joke.
STATUS = (
    "Shipped: migrated 8,000 rows, lost none, found 12 duplicates "
    "named Dave. Doing: deduping Dave. Blocked: Dave keeps signing "
    "up with new emails to feel seen."
)


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR when set, else the directory holding this file."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if chosen:
        return Path(chosen)
    return Path(__file__).resolve().parent


def main() -> None:
    assert 1 <= len(STATUS) <= 160, len(STATUS)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(STATUS + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
