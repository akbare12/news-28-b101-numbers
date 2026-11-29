#!/usr/bin/env python3
"""news-28 b101 entry runner (standard library only).

Copies the pre-rendered entry.png into MAKEFUN_OUTPUT_DIR.
No third-party imports: the grader runs with the standard library only.
"""
import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
