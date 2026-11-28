#!/usr/bin/env python3
"""news-27-b209-numbers: copy the pre-rendered entry.png into the grader output dir.

Stdlib only (os, shutil). The grader runs with the standard library only, so this
file must not import PIL, numpy or anything else. The image is rendered at build
time by gen.py and committed to the repo as entry.png; this script only copies it.

Rules learned from earlier rejections:
- copy directly with shutil.copyfile (mode 0644, readable by every user);
  never tempfile.mkstemp + os.replace (0600 breaks the scorer).
- chmod ONLY the destination file (0644); never chmod the output folder
  (the grader runs as user 'nobody' -> PermissionError).
- destination MUST be os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'),
  'entry.png'); never write next to main.py (the repo is read-only there).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py; run gen.py first")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
