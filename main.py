"""Telur balado, counted twice — once by Mum in the pan, once by Dad at the table."""

from pathlib import Path

# The trick lives in the blister: a boiled egg fried until its skin
# crackles holds the glossy chilli paste instead of shedding it.
_ENTRY = (
    "Mum's telur balado: fry boiled eggs till their skins blister "
    "and crackle, then roll them in glossy red chilli paste — Dad "
    "counts all eight before dinner, so none can vanish quietly."
)

_PREFERRED = Path("/output") / "entry.txt"


def _serve(destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(_ENTRY, encoding="utf-8")


def main():
    try:
        _serve(_PREFERRED)
    except OSError:
        # No writable /output here (local run): leave the entry beside us.
        _serve(Path.cwd() / "entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
