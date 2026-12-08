"""GravyLedger — One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch (1-160 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

LINE = "GravyLedger: Bringing accounting discipline to the deliciously unstable world of extra sauce."


def main() -> int:
    # Gate mirrors the bounty scorer: 1-160 chars, UTF-8 text, not only
    # whitespace. Check the encoded bytes too so a multi-byte line that
    # fits in chars but not in the gate's byte view still fails loudly.
    stripped = LINE.strip()
    if not stripped:
        print("entry is blank", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 160:
        print(f"entry length {len(LINE)} out of range 1-160", file=sys.stderr)
        return 1
    if len(LINE.encode("utf-8")) > 160:
        print("entry exceeds 160 UTF-8 bytes", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
