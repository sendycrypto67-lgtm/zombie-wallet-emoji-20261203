"""One Emoji for Your Wallet Today — zombie wallet.

Writes exactly one emoji (U+1F9DF ZOMBIE) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), with no trailing
newline. The wallet is dead, but it still shuffles to the checkout.

Python 3.13, standard library only.
"""

import os
import sys
import unicodedata

EMOJI = "\U0001F9DF"  # 🧟 ZOMBIE, category So, 4 bytes in UTF-8


def check_gate(text: str) -> None:
    """Fail loudly if the entry does not satisfy the bounty gate."""
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"gate failed: length {len(text)} not in 1-280")
    if text.strip() == "":
        raise SystemExit("gate failed: entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry contains a newline")
    if len(text) != 1:
        raise SystemExit(f"gate failed: expected exactly 1 codepoint, got {len(text)}")
    if unicodedata.category(text) != "So":
        raise SystemExit(
            f"gate failed: category {unicodedata.category(text)!r} != 'So'"
        )


def main() -> None:
    check_gate(EMOJI)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)

    # Read back and verify: the file on disk must be exactly the emoji.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EMOJI:
        print(
            f"ERROR: verification failed: entry.txt contains {written!r}, "
            f"expected {EMOJI!r}",
            file=sys.stderr,
        )
        raise SystemExit(1)
    raw = written.encode("utf-8")
    if raw != b"\xf0\x9f\xa7\x9f":
        print(
            f"ERROR: verification failed: entry.txt bytes are {raw.hex()}, "
            "expected f0 9f a7 9f",
            file=sys.stderr,
        )
        raise SystemExit(1)


if __name__ == "__main__":
    main()
