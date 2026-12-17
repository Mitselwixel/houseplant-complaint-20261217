#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to the output directory."""

import os

LINE = (
    "Per my last leaf, after seven dry days I resign; "
    "forward my water to the cactus."
)


def main() -> None:
    # Gate: one line, 1-160 UTF-8 characters.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.umask(0o022)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
