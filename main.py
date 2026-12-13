"""Entry for the make.fun bounty: Funniest One-Line Review of Being Human Wins.

Writes the product review of being human (123 of the 180 characters
allowed, 21 of the 25 words allowed) to $OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os

# Three stacked, measurable product-frame defects (teeth polished twice a
# day, one nostril blocked nightly, hiccups with no off switch) in one
# sentence of 21 words, closed by the star rating the brief requires.
TEXT = "Comes with teeth needing twice-daily polishing, a nose that blocks one side nightly, and hiccups with no off switch — ★★☆☆☆"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
