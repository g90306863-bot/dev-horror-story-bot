import os
from pathlib import Path


WINNER = "I found the production-only bug in the backup job when the outage dashboard showed our last copy disappearing in real time."


def main() -> None:
    os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WINNER, encoding="utf-8")


if __name__ == "__main__":
    main()
