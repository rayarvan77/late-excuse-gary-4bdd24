"""One late-to-work excuse, delivered as a single sayable line."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my bus driver took a detour to show us where he grew up, "
    "and now I know too much about Gary to ever be on time again."
)


def destination() -> Path:
    """Pick the judged file in the sandbox, or a local stand-in for testing."""
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    nearby = Path(__file__).resolve().parent / "output"
    nearby.mkdir(exist_ok=True)
    return nearby / "entry.txt"


def main() -> None:
    assert len(EXCUSE) + 1 <= 140 and "\n" not in EXCUSE
    destination().write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
