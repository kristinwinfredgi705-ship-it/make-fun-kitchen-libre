"""Lavender After Hours: an original DIY perfume recipe inspired by Libre's
public notes, written for the make.fun Kitchen Perfumery bounty.

Running this program writes the recipe to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR (default /output), creating it if needed.
"""

import os

ENTRY = """Lavender After Hours — an original take on Libre's notes, not its formula. One 30g spray bottle, 15% oils.
On a 0.1g scale, tare the empty bottle and weigh in:
Top: lavender oil 0.4g, mandarin oil 0.5g, blackcurrant bud absolute 0.2g, petitgrain oil 0.3g.
Heart: lavender oil 0.6g, orange blossom absolute 0.8g, jasmine absolute 0.3g.
Base: musk oil 0.6g, vanilla absolute 0.4g, cedar oil 0.3g, ambergris accord 0.1g.
Oils = 4.5g; lavender split cool-over-warm is the twist. Add 25.5g perfumer's alcohol (or 190-proof vodka), cap, shake 30s, label the date. Macerate 14 days cool and dark, shaking gently daily in week 1, then leave still; test on paper days 7 and 14.
Patch test: dab inside your elbow, wait 24h; don't wear it if it burns, itches or reddens.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
