"""Kitchen Perfumery entry: an original inspired-by J'adore recipe.

Writes the final recipe text verbatim to ``entry.txt`` under
``$OUTPUT_DIR`` (default ``/output``). The recipe is a single fixed
string: no inputs, no randomness, so every run emits identical bytes.
"""

import os
from pathlib import Path

ENTRY = "Gilded Pear Nectar — original inspired-by J'adore blend (not the proprietary formula), one 30ml spray bottle. Cosmetic fragrance oils only, not food flavouring, within supplier skin limits; drops unless shown.\nBase: musk 10, vanilla 6, cedar 4, blackberry 3. Heart: jasmine 9, lily-of-the-valley 6, tuberose 4, freesia 4, rose 5, orchid 4, plum 4, violet 4. Top: pear 7, melon 4, magnolia 5, peach 4, mandarin 4, bergamot 3. Perfumer's alcohol 25.5ml (90 drops≈4.5ml; 15%; 30ml total).\nMixing: base oils plus half the alcohol in the bottle; swirl. Add heart oils; swirl again. Add top oils plus remaining alcohol; cap, shake, label date.\nMacerate 3 weeks in the dark, shaking daily in week one; test on a paper strip first. Pear-magnolia over jasmine, into warm musk-vanilla. Patch-test inside the elbow for 24 hours; do not use if it itches/reddens. Keep from eyes, broken skin and flames."


def main():
    # OUTPUT_DIR lets local runs redirect output; judging uses /output.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
