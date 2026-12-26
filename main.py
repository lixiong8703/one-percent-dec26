"""One last line from a phone at 1 percent, under 160 characters.

Writes the champion line from line.py to /output/entry.txt after
checking the gate rules: 1-159 characters, single line, on subject
(phone at 1%), punchline at the very end.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from line import LINE

MAX_CHARS = 159  # gate limit from kit/RULES.txt (1 to 159 characters)


def check(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line and line.strip() == line
    # Clean typography: no tabs or double spaces inside the line.
    assert "\t" not in line and "  " not in line, repr(line)
    # Sentence shape: capitalised opening, one colon cueing the punchline.
    assert line[0].isupper() and line.count(":") == 1, repr(line)
    # Punchline must land at the very end, per the judge brief.
    assert line.endswith("in your other hand."), line
    for required in ("1%", "flashlight", "my charger"):
        assert required in line, required


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
