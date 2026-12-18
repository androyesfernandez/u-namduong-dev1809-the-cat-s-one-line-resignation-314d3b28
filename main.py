"""Pspsps Is Not, Legally, My Name.

Writes the cat's one-line resignation letter to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "I hereby resign; seven years of being summoned by 'pspsps' "
    "have clarified that it is not, legally, my name."
)


def main():
    words = LINE.split()
    if not 15 <= len(words) <= 25:
        raise ValueError(f"letter must be 15-25 words, got {len(words)}")
    if "\n" in LINE:
        raise ValueError("letter must stay on one line")
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
