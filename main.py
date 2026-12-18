"""One-line status update from an agent stuck on day three.

This line won a 24-candidate pairwise tournament (see dev/candidates.md):
it turns the five-minute task into a business with a loyalty program, gives
a specific number (nine visits), implicates the user, and lands the joke on
the final two words -- the reward for waiting is a free delay.
"""

import os

ENTRY = "Day 3 update: your five-minute task started a loyalty program, and after nine visits you've earned a free delay."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
