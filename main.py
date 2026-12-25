"""Entry script for the make.fun toaster-excuse bounty.

Running this file writes the one-line entry to entry.txt in the
chosen output directory, ready for the bounty runner to collect.
"""

import os

ENTRY = "I wasn't burning your breakfast; I was giving it a tan so it could finally feel confident next to the coffee."


def pick_output_dir():
    # Prefer the runner's /output mount, fall back to a local folder.
    preferred = "/output"
    if os.path.isdir(preferred) and os.access(preferred, os.W_OK):
        target = preferred
    else:
        target = os.path.join(os.getcwd(), "output")
    os.makedirs(target, exist_ok=True)
    return target


def main():
    destination = os.path.join(pick_output_dir(), "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
