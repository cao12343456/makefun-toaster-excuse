"""Entry writer for the make.fun toaster-excuse bounty.

Writes the one-line entry text to entry.txt in the output directory.
"""

import os

ENTRY = "I wasn't burning your breakfast; I was giving it a tan so it could finally feel confident next to the coffee."


def output_dir():
    # Prefer the mounted /output; fall back to a local output/ folder.
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    return out


def main():
    with open(os.path.join(output_dir(), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
