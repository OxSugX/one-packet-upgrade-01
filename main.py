#!/usr/bin/env python3
"""one-packet-upgrade-01: write the one entry line to entry.txt.

Deterministic, stdlib-only, no network, no input read. Gate:
entry.txt UTF-8, 1 to 180 characters, one line.
"""

import os

ENTRY = 'Whisk the seasoning into hot sesame oil with garlic, toss in the noodles, then crown with a jammy egg, chili crisp and scallions: glossy, fiery, restaurant-rich in 4 minutes.'
LIMIT = 180


def main() -> None:
    assert ENTRY.strip() and ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars over {LIMIT}"
    assert ENTRY.isascii()
    assert "http" not in ENTRY and "#" not in ENTRY  # plain text only
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").rstrip("/") or "/"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        if out_dir != "/output":
            os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(ENTRY)} characters, one line")


if __name__ == "__main__":
    main()
