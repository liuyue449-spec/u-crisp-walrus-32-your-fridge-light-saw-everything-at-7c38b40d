"""Write one line spoken by the fridge light at 3 a.m.

Version two tightens the joke: the light spotlights the cold
lasagna, the excuse is evening its edges, and the cat who will
be blamed at breakfast is the only one not holding a fork.
"""

import os
from pathlib import Path

LINE = (
    "It's 3 a.m., I'm spotlighting cold lasagna as you mumble "
    "'just evening the edges'; at breakfast you'll blame the cat, "
    "the only one here not holding a fork."
)

MAX_CHARS = 160


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output/entry.txt")


def write_line(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    assert "\n" not in LINE, "the entry must be one line"
    assert 1 <= len(LINE) <= MAX_CHARS, "the entry must fit the character gate"
    try:
        write_line(output_path())
    except OSError:
        write_line(Path("output/entry.txt"))


if __name__ == "__main__":
    main()
