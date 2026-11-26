"""Print the one-line entry from ENTRY.md and enforce the 140-character limit."""

from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("ENTRY.md")
MAX_LENGTH = 140


def main() -> None:
    line = ENTRY_FILE.read_text(encoding="utf-8").rstrip("\n")
    print(line)
    if len(line) > MAX_LENGTH:
        raise SystemExit(f"ENTRY.md has {len(line)} characters; maximum is {MAX_LENGTH}.")


if __name__ == "__main__":
    main()
