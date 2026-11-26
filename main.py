"""Entry for 'Funniest Sign on a Haunted Server Room Door'.

Reads the one-line sign from entry.txt next to this script and prints it.
When MAKEFUN_OUTPUT_DIR is set (grader runs read-only), the line is also
written to <MAKEFUN_OUTPUT_DIR>/entry.txt. Stdlib only.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        line = f.read().strip()
    if not line:
        sys.stderr.write("entry.txt is empty\n")
        return 1
    if len(line) > 120:
        sys.stderr.write("entry exceeds the 120-character limit\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
