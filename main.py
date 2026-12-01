#!/usr/bin/env python3
"""The Useless Invention Pitch Tank -- entry program.

Writes a one-line pitch for a completely useless everyday invention
to /output/entry.txt. Pure standard library, no network.
"""

import os

PITCH = (
    "Investors, meet the ToastWatcher: it watches your toast so you don't "
    "have to, then screams when it burns \u2014 which is always, because it "
    "never turns the toaster off."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
