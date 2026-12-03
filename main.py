"""One Good Line: The Midnight Diner.

Writes the entry's single sentence to /output/entry.txt.
"""

from pathlib import Path

LINE = 'At midnight the cook slides buttered toast I didn\'t order across the counter and says, "You look like a two-slice night."'


def main() -> None:
    # The bounty's gate: UTF-8 text of 1 to 140 characters, not only whitespace.
    # Fail loudly here rather than write an artifact the gate would refuse.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError(f"entry line fails the 1-140 character gate: {len(LINE)} chars")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    if out.read_text(encoding="utf-8") != LINE:
        raise RuntimeError("written entry does not match the entry line")


if __name__ == "__main__":
    main()
