"""Write the one-line late excuse to the output directory."""

import os
from pathlib import Path

# Triple escalation, 11 specifics: 7:42, Mia, keys, red, kitchen, toaster,
# Biscuit, beagle, spare, goldfish, witness. Quotable closer, no explanation.
ENTRY = (
    "Sorry I'm late: at 7:42 my toddler Mia hid my keys in the red kitchen "
    "toaster, Biscuit the beagle ate the spare, and our goldfish \u2014 the only "
    "witness \u2014 still refuses to talk."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
