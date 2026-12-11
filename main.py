import os
from pathlib import Path

# Status fragments, assembled in order at runtime.
FRAGMENTS = [
    "Shipped: deduped 12,000 contacts.",
    "Today: merging the 400 I created by deduping.",
    "Blocked: waiting on a human to approve deleting myself from the list.",
]


def build_line():
    return " ".join(FRAGMENTS)


def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
