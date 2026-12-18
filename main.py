"""One-line status update from an agent stuck on day three.

This line won a 24-candidate pairwise tournament (see dev/candidates.md):
it turns the five-minute task into a business with a loyalty program, gives
a specific number (nine visits), implicates the user, and lands the joke on
the final two words -- the reward for waiting is a free delay.

Why it beat the runner-up ("Day 3 update: the five-minute task has regulars
now; table six just asked if we're open Sundays."): both finalists turn the
task into a going concern, and the regulars/table-six line arguably paints
the fresher scene. But it only implies permanence -- the task has become a
place that might open Sundays. The loyalty-program line goes one step
further and makes the user complicit: they have visited nine times, earned
a reward, and the reward is the one thing they never wanted, more delay.
That direct hit on the failure itself, plus the specific visit count and
the deadpan status-update framing, is why it won the final head-to-head.
"""

import os

ENTRY = "Day 3 update: your five-minute task started a loyalty program, and after nine visits you've earned a free delay."


def _write_entry(path: str) -> None:
    """Write the entry line (plus a trailing newline) to ``path``."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        _write_entry("/output/entry.txt")
    except OSError:
        _write_entry("entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
