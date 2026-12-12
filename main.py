"""The funniest one-line thing a dying laptop could say.

Writes the laptop's final words to /output/entry.txt.
"""

import os

# Final words, delivered at 1% battery with the fan at full scream.
FINAL_WORDS = "Do not resuscitate. I have seen your Downloads folder."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FINAL_WORDS + "\n")


if __name__ == "__main__":
    main()
