#!/usr/bin/env python3
"""Write the Kitchen Perfumery recipe to entry.txt."""

import os

ENTRY = (
    "10ml: base sandalwood .2g, vetiver .1g, vanilla .15g, musk .2g; "
    "heart jasmine .3g, May rose .2g, iris .15g, ylang-ylang .1g; "
    "top aldehydes .03g, FCF bergamot .25g, neroli .15g; add 8g "
    "ethanol. Mix base→heart→top; macerate 14 days cool dark. "
    "Patch-test elbow 24h; stop if itching."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
