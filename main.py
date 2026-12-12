"""One-line entry: a 3-ingredient home recipe that tastes expensive.

Three ingredients -- skin-on chicken thighs, lemon, garlic -- and one
trick: start the thighs skin-down in a cold pan over medium heat and
leave them untouched while the fat renders, so the skin turns
shattering-crisp before a short flip in lemon juice and sliced garlic
makes a glossy pan sauce.
"""

import os

LINE = (
    "Salt 4 skin-on chicken thighs; cold pan, skin-down, medium, "
    "untouched 12 min; flip 3 min in lemon juice + sliced garlic — "
    "shattering skin, glossy bistro sauce."
)

assert 1 <= len(LINE) <= 160, len(LINE)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
