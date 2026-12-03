#!/usr/bin/env python3
"""Copy the pre-rendered poster for Thursday 3 December 2026 to the
output directory. Standard library only: the grader runs python3 -P -s.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"),
                os.path.join(OUT, "entry.png"))
