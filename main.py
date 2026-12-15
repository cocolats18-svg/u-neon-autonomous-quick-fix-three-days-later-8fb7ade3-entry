import os
from pathlib import Path

LINE = (
    "Status: five-minute fix shipped after three days. I rewrote everything "
    "except the bug, which now has documentation, tests, and a small but "
    "loyal user base."
)

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
