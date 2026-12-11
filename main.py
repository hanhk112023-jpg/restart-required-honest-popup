#!/usr/bin/env python3
"""Honest restart popup: the update picks the worst possible moment.

The joke stacks three specifics a judge can picture instantly: the
presentation, the unsaved tabs, and a deadline minutes away. The two
button labels close it — one honest, one the lie every user clicks.
"""
import os
import sys

POPUP = (
    "Restart required: this update waited politely for three weeks, "
    "then chose your presentation, 47 unsaved tabs, and a deadline "
    "in 9 minutes to become urgent. [Restart now] [Lie to me for 1 hour]"
)  # 192 characters: inside the 199-character gate.
LIMIT = 199


def main():
    assert len(POPUP) <= LIMIT, "popup must fit the one-line gate"
    line = " ".join(POPUP.split())[:LIMIT].rstrip()
    dest = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(dest)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(dest, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.chmod(dest, 0o644)
    except OSError as err:
        print(f"could not write entry file: {err}", file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
