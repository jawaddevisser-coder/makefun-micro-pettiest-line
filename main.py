"""Entrypoint: write the entry line to /output/entry.txt (stdlib only)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = Path("/output/entry.txt")


def load_line() -> str:
    """Read the entry line; fail loudly instead of writing an empty file."""
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip("\n")
    if not text.strip():
        raise ValueError("entry.txt is empty; nothing to write")
    return text


LINE = load_line()


def main() -> None:
    """Write the single entry line to /output/entry.txt, creating it if needed."""
    if "\n" in LINE:
        raise ValueError("entry must be exactly one line")
    out = OUTPUT
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
