"""Leave one affectionate note on the bathroom mirror."""

from pathlib import Path

NOTE = (
    "Morning, gorgeous. Toothpaste on your chin, "
    "coffee's made, and yes \u2014 you snored."
)
LIMIT = 140


def validate(note):
    """A sticky note is short, single-line, and to the point."""
    if not 1 <= len(note) <= LIMIT:
        raise ValueError("note exceeds the sticky-note budget")
    if note != note.strip() or "\n" in note:
        raise ValueError("note must sit on one line")
    if "coffee" not in note:
        raise ValueError("no note is complete without coffee")
    return note


def main():
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate(NOTE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
