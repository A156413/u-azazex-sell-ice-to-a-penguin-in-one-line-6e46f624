"""Sell Ice to a Penguin in One Line — make.fun entry.

The program writes a one-line pitch selling ice to a penguin to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Deterministic: no network, no randomness, no clock.
"""

import os

# The entry: one line, 188 characters (limit 199), plain text.
ENTRY_TEXT = "You already live on ice, but you've never tasted it like this: hand-chipped, glacier-fresh, zero fish involved. One lick and you'll wonder why you've been eating the floor your whole life."

# Gate from the competition rules: /output/entry.txt must be 1-199 chars.
ENTRY_LIMIT = 199


def write_text_file(path: str, text: str) -> None:
    """Write ``text`` to ``path`` (UTF-8) and make it world-readable."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= ENTRY_LIMIT, "entry fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_text_file(os.path.join(out_dir, "entry.txt"), ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
