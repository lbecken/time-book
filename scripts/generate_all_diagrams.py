#!/usr/bin/env python3
"""Master generator regenerating all 42 borderless vector SVGs across Parts I–VII & Back Matter."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys

SCRIPTS_DIR = Path(__file__).resolve().parent
GENERATORS = [
    "diagrams_part1.py",
    "diagrams_part2.py",
    "generate_ch06_diagrams.py",
    "diagrams_part3.py",
    "diagrams_part4.py",
    "diagrams_part5_6.py",
    "diagrams_part7_back.py",
]


def main() -> int:
    for script in GENERATORS:
        path = SCRIPTS_DIR / script
        print(f"=== Running {script} ===")
        subprocess.check_call([sys.executable, str(path)])
    print("\nAll 42 book diagrams generated cleanly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
