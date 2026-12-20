from pathlib import Path

LINE = "I've accepted that my job is now just looking disappointed while you water the plastic plant beside me."
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert 1 <= len(line) <= 160, f"line must be 1-160 characters, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert "\t" not in line and "  " not in line, "line must use single spaces only"
    assert line.isascii() and line.isprintable(), "line must be printable ASCII"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write atomically via a sibling temp file so a crash cannot leave a
    # truncated entry.txt behind.
    tmp_path = OUTPUT_PATH.with_suffix(".txt.tmp")
    tmp_path.write_text(LINE, encoding="utf-8")
    tmp_path.replace(OUTPUT_PATH)

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    validate(written)
    assert written == LINE, "written output does not match the intended line"

    print(LINE)


if __name__ == "__main__":
    main()
