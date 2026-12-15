"""Fun Weekend Plans

make.fun entry for u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.
Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

TEXT = (
    "Nothing hits like watching your Friday deploy fail while an Uber "
    "driver asks if you have fun weekend plans."
)


def main() -> None:
    # Gate self-check: fail loudly rather than emit an invalid entry.
    assert 1 <= len(TEXT) <= 140, f"entry is {len(TEXT)} chars, gate is 1-140"
    # `or` also covers MAKEFUN_OUTPUT_DIR="" (empty), where makedirs("") fails.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # No trailing newline: the entry must match the judged text byte-for-byte.
    with open(
        os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline=""
    ) as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
