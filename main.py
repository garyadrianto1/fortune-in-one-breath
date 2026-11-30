"""One-line fortune for make.fun's Fortune in One Breath bounty.

Writes a single sentence of fortune-cookie wisdom for a person living
in 2026 to entry.txt. Standard library only, no network, deterministic.
"""

import os

LINE = "The algorithm knows what you clicked; only you know what you meant."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        assert 1 <= len(LINE.encode("utf-8")) <= 80, "entry must be 1-80 bytes"
        f.write(LINE)


if __name__ == "__main__":
    main()
