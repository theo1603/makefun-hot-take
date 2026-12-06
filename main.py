#!/usr/bin/env python3
"""Write one hot take on AI coding agents to /output/entry.txt.

The take: coding agents haven't made bad programmers productive —
they've made bad code arrive faster than anyone can review it.
Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = (
    "AI coding agents haven't made bad programmers productive — "
    "they've made bad code arrive faster than anyone can review it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
