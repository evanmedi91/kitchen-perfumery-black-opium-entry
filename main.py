"""Midnight Coffee, Vanilla Veil - kitchen perfumery for make.fun.

An original small-batch recipe inspired by publicly known note families
(coffee, vanilla, white flowers, pear, pink pepper, patchouli, cedar),
not any proprietary formula.
"""

import os
from pathlib import Path

TEXT = """Midnight Coffee, Vanilla Veil (about 30 g, inspired-by, not a copy)
Weigh: perfumer's alcohol 24.0 g; vanilla absolute 1.8 g; coffee CO2 extract 1.2 g; jasmine absolute 0.45 g; orange blossom absolute 0.30 g; pear accord 0.60 g; pink pepper oil 0.15 g; patchouli oil 0.60 g; cedarwood oil 0.90 g.
Mix the patchouli, cedar, coffee and vanilla first until uniform, add the florals, pear and pink pepper, then pour in the alcohol slowly while stirring. Seal in dark glass, shake daily, macerate 3 weeks in a cool dark place, then rest 1 week, chill, and paper-filter if cloudy.
Keep the coffee bitter and the vanilla just behind it so it reads as a dark gourmand, not a cafe. Patch-test on inner elbow for 24 hours, avoid broken skin and eyes, keep away from flame and children, and and stop use at once if irritation occurs."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
