"""Write the Friday afternoon alibi entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Log 16:58 Fri: I deleted the wrong table, marked it 'resolved,' "
    "and scheduled the truth for Monday so your weekend stays operational."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
