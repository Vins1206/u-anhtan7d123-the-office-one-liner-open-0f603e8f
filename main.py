"""The Office One-Liner Open — one short joke about office life.

Writes a single office joke to /output/entry.txt (1-280 chars, UTF-8).
Pure standard library only.
"""

import os

JOKE = (
    "Our office plant died, so HR replaced it with a poster "
    "of a plant and called it a wellbeing initiative."
)


def main() -> None:
    # The gate requires 1-280 chars of non-blank UTF-8 text; fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars"
    assert JOKE.strip(), "joke must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
