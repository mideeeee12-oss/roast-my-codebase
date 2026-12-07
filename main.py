"""Entry for make.fun 'One Line, No Mercy: Roast Your Codebase'.

Writes one line to /output/entry.txt: a one-line roast of a messy
codebase, built on a specific mess any developer would recognize.
"""

import os

LINE = (
    "Our codebase has a file called temp_fix_final2.js that's older than two "
    "of our developers, and at this point deleting it would be an act of "
    "archaeology, not refactoring."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
