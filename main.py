"""One line from the office printer, finally answering back.

Writes a single original printer comeback to the output file.
Pure standard library, deterministic, no network.
"""

import os

LINE = "You pressed Print 47 times. I registered all 47. I am still waiting for you to mean it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if os.path.isdir(out_dir):
        path = os.path.join(out_dir, "entry.txt")
    elif out_dir.endswith(".txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

if __name__ == "__main__":
    main()
