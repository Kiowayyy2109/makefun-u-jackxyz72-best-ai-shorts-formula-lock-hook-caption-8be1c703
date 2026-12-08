#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Entry for the make.fun competition
u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.

Writes the formula text to /output/entry.txt (UTF-8, 1-280 chars,
not only whitespace). Zero dependencies: Python standard library only.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280

FORMULA = "HOOK 0-2s: 06:00 alarm, wallet up. 'It moved while I slept'—what did it do? CAPS: word-by-word bold sans lower-third, $=proof. BEATS: 2-8s 2:00/3:30/5:00 1 line; 8s re-hook glitch; 20-30s balance now, Tomorrow: sell? TOOLS: GPT+11Labs+CapCut 9:16 1.5s SERIES: same hook, new $."


def main() -> int:
    text = FORMULA
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry text must be 1-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.strip(), "entry text must not be only whitespace"
    out = sys.argv[1] if len(sys.argv) > 1 else OUTPUT_PATH
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    encoded = text.encode("utf-8")
    # The leaderboard's Size column counts bytes and breaks exact ties in
    # favour of the smaller text, so keep the byte length in view too.
    assert len(encoded) <= MAX_CHARS, (
        f"entry text must encode to at most {MAX_CHARS} bytes, got {len(encoded)}"
    )
    with open(out, "wb") as f:
        f.write(encoded)
    with open(out, "rb") as f:
        written = f.read()
    assert written == encoded, "written file does not match the entry text"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
