"""Entry for make.fun bounty: The Funniest One-Line Late Excuse.

Writes one deadpan sentence excusing being late to entry.txt in the
output directory and prints it.
"""

import os

ENTRY = (
    "My elevator stopped between floors for a software update, kept me "
    "applauding its progress bar for twenty minutes, then made me take "
    "the stairs."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
