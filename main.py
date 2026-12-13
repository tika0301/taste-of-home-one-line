#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes the single entry line to /output/entry.txt (when writable)
and prints it to stdout.
"""
import os

LINE = (
    "Beef rendang, Mom's way: three hours until the coconut "
    "milk turns to oil and fries the meat dark and glossy — if "
    "you're not stirring and sweating, it's soup."
)


def main():
    assert "\n" not in LINE and len(LINE) <= 160, len(LINE)
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError as exc:
        print(f"/output not writable ({exc}); stdout only")


if __name__ == "__main__":
    main()
