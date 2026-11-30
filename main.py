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
        MIN_BYTES = 1
        MAX_BYTES = 80
        assert MIN_BYTES <= len(LINE.encode("utf-8")) <= MAX_BYTES, "entry must be 1-80 bytes"
        f.write(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "rb") as verify:
        on_disk = verify.read()
    assert on_disk == LINE.encode("utf-8"), "entry.txt on disk differs from the intended line"


if __name__ == "__main__":
    main()
