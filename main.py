"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single pitch line (1-199 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt and verifies it by reading it back.
Standard library only.
"""

import os
import sys

ENTRY = (
    "This cube comes with a tiny umbrella and a certificate proving it was "
    "once a glacier. Your neighbours will think you hired staff."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8") as f:
        written = f.read()

    if written != ENTRY:
        print("error: entry.txt content does not match ENTRY", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 199:
        print(
            "error: entry length %d is outside 1-199 characters"
            % len(written),
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if written.endswith("\n"):
        print("error: entry ends with a newline", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(written)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
