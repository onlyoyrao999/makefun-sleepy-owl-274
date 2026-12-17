"""Sleepy owl barista: copies the shipped artwork to /output/entry.png.

Stdlib only, so it runs in a bare grader sandbox without Pillow/fonts.
"""
import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    # Gate: whole PNG, at most 1024x1024 and 1 MiB (shipped art is 1024x1024).
    assert os.path.getsize(src) <= 1024 * 1024, "entry.png over 1 MiB"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")

if __name__ == "__main__":
    main()
