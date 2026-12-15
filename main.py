import os
from pathlib import Path

ENTRY = (
    # The dream rings.
    "Good morning: I rang 12 times inside your last dream, "
    # The pillow rent.
    "charged your pillow rent for the extra hour, "
    # The demand.
    "and now I want the real you up."
)


def main():
    assert 1 <= len(ENTRY) <= 140
    assert len(ENTRY.splitlines()) == 1
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.endswith(".")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
