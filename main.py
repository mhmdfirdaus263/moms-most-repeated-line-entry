#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Prints exactly one line (under 200 characters): the sentence my mom
has said ten thousand times -- the dinner-table warning, the phone
scolding, and the lost flip-flops, all in a single breath.
"""

import os

LINE = (
    "Jangan main HP sambil makan, nanti keselek \u2014 dan sandal jepitmu "
    "jangan hilang lagi, ini sudah yang ketiga minggu ini!"
)


def main() -> None:
    print(LINE)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
