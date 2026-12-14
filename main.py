"""Write the one-line entry for the phone battery competition.

The entry is a single sentence in the voice of a phone battery
down to its last 3% charge, summing up the choices that led here.
"""

from pathlib import Path

# Entry: 20 words, 114 characters (excluding the trailing newline).
ENTRY = (
    "You had three chargers, nine low-battery warnings, and all day, "
    "yet somehow I'm the one dying for this group chat."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
