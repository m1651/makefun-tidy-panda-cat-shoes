"""Write a one-line excuse for being late because a cat sat on the shoes.

The entry is a single UTF-8 line written to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my cat claimed both shoes like a tiny bouncer, stared down "
    "three tuna bribes as I stood in socks, and the meeting started without my feet."
)


def main() -> None:
    """Create the output directory and write the excuse as one line."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
