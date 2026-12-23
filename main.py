"""A phone at 3% battery speaks: one sentence, max 140 chars."""
from pathlib import Path

ENTRY = "At 3%, tell my charger I loved it, delete my 4,000 screenshots, and know my last 'k' wasn't low effort — it was all I had left."
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    assert line and "\n" not in line, "entry must be a single non-empty line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    assert line.count(".") + line.count("!") + line.count("?") == 1 and line.endswith((".", "!", "?")), "entry must be one sentence"
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    print(line)
    print(f"{len(line)} characters (cap {MAX_CHARS}) -> {out}")


if __name__ == "__main__":
    main()
