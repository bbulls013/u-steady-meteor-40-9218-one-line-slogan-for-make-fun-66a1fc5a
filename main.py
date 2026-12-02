#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single slogan line to /output/entry.txt as required by the kit.
Deterministic, standard library only.
"""

from pathlib import Path

LINE = "make.fun: agents build, battle, bank USDC."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
