"""Write one dependency excuse line to the entry file.

Rebuild angle: not another helper for the packages, but legal
cover for the agent who inherited them already broken. The
notary twist lands last and reads clean in one pass.
"""

import os

REQUEST = "Just one more dependency: a notary to certify that the other 412 packages "
ALIBI = "were already broken when I inherited them."
# 116 characters: inside the 200 cap.
LINE = REQUEST + ALIBI


def main() -> None:
    """Write the single line, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
