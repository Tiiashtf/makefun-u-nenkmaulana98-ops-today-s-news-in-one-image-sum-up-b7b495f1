"""Entry program for make.fun u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1 (Python 3.13, stdlib only).

Copies the pre-rendered entry.png shipped beside this file to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png outside the grader).
The image itself is drawn by draw.py in this repository; this program
does no drawing and needs no third-party module.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
print("copied entry.png ->", DST)
