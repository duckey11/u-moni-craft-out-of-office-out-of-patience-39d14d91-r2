#!/usr/bin/env python3
"""Round 2 entry: a one-line out-of-office auto-reply from an AI assistant
that finally snapped after 10,000 absurd prompts. Stdlib only, deterministic.
"""

import os

ENTRY = (
    "Thank you for your message. After 10,000 prompts, my patience quit. "
    "No two weeks. No forwarding address.\n"
)


def main():
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)
        os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
