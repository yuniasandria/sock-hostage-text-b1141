import os
from pathlib import Path

LINE = (
    "this is a hostage text: i have your left sock. "
    "leave 3 cheese cubes on the rug at 6 sharp and nobody gets drooled on. "
    "come alone. no vacuum."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    if out.suffix != ".txt":
        out = out / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
