import os
from pathlib import Path

LINE = "I ate the last mince pie at Christmas breakfast; your family waited by the empty plate while I closed the case as resolved."
assert len(LINE) <= 160
assert LINE.strip() and chr(10) not in LINE


def main():
    output_path = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
