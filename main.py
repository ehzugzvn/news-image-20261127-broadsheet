#!/usr/bin/env python3
"""Broadsheet front page for Friday 27 November 2026 (news-image-20261127).

Standard library only: copies the pre-rendered entry.png beside this file
to MAKEFUN_OUTPUT_DIR/entry.png.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"), os.path.join(OUT, "entry.png"))
