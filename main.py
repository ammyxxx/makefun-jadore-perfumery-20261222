import os
from pathlib import Path

ENTRY = "Golden Orchard Veil: a 30ml inspired-by J'adore perfume recipe."


def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
