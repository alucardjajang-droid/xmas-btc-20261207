#!/usr/bin/env python3
"""Copy the Christmas Day Bitcoin Call entry text to the output directory.

Resolves the output directory from MAKEFUN_OUTPUT_DIR, then /output,
then the directory containing this script. Skips the copy when the
source and destination are the same file. Verifies the copied file is
UTF-8 text of 1-800 characters, matching the sealed scorer's gate.
"""

import os
import shutil
import sys


def resolve_output_dir():
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if candidate:
            return candidate
    return os.path.dirname(os.path.abspath(__file__))


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(script_dir, "text.txt")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    with open(src, "rb") as fh:
        src_data = fh.read()
    with open(dst, "rb") as fh:
        data = fh.read()
    if data != src_data:
        sys.exit("entry.txt does not match text.txt after copy")
    text = data.decode("utf-8")
    if not (1 <= len(text) <= 800) or not text.strip():
        sys.exit("entry.txt must be 1-800 non-whitespace UTF-8 characters")
    print("wrote %s (%d bytes)" % (dst, len(data)))


if __name__ == "__main__":
    main()
