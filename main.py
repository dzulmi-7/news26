#!/usr/bin/env python3
"""Runtime: copy the committed entry.png to the output directory."""
import os
import shutil

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"),
                os.path.join(out_dir, "entry.png"))
