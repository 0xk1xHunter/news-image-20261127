"""Entrypoint: write the front page to /output/entry.png.

Stdlib only. It runs draw.py (PIL) from this repository; if PIL is
unavailable it copies the pre-generated entry.png shipped here, so
both runs still write identical bytes.
"""
import os
import runpy
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def main():
    out = output_path()
    os.makedirs(os.path.dirname(out), exist_ok=True)
    draw_py = os.path.join(HERE, "draw.py")
    try:
        sys.argv = ["draw.py", out]
        runpy.run_path(draw_py, run_name="__main__")
    except ImportError:
        # No PIL in this sandbox: fall back to the shipped image.
        shutil.copyfile(os.path.join(HERE, "entry.png"), out)


if __name__ == "__main__":
    main()
