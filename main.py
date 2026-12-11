#!/usr/bin/env python3
"""Write the one-line excuse for make.fun."""

import os
import sys
from pathlib import Path

TEXT = (
    "I blamed the cache, then the timezone, then the env var, "
    "then the Wi-Fi in the meeting room. Then the CTO clicked twice. "
    "Fine, the mouse was right."
)

assert 1 <= len(TEXT) <= 280


def output_target() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is None:
        configured = os.environ.get("OUTPUT_DIR")
    if configured is None:
        configured = "/output"
    return Path(configured)


def main() -> None:
    target = output_target()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
