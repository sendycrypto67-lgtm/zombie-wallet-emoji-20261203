"""One Emoji for Your Wallet Today (u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9).

Writes exactly one emoji to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, standard library only.
The text is fixed, so repeated runs are byte-identical.
"""
import os
import unicodedata

# U+1F9DF ZOMBIE: the wallet is dead, but it still shuffles to the
# checkout. One codepoint, one emoji, nothing else.
ENTRY = "\U0001F9DF"


def main():
    # Gate: UTF-8 text of 1 to 280 characters, not only white space,
    # and exactly one single emoji, no words, letters, numbers,
    # punctuation, or second emoji.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    assert len(ENTRY) == 1
    assert unicodedata.category(ENTRY) == "So"
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
