"""Entry point: write the one-line call to the output file.

The line declares a winner for the next 12 months and gives the reason.
It is fixed text, so every run produces identical bytes and needs no
network access.
"""

import os
from pathlib import Path

LINE = (
    "Bitcoin wins in 12 months: AI stocks must justify perfection "
    "through a capex-depreciation hangover, while 450 BTC a day meet "
    "ETF, treasury and sovereign bids for 21 million, ever."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Guard the format contract before writing: one line, within the
    # 180-character limit, no embedded newline.
    assert "\n" not in LINE
    assert len(LINE) <= 180, len(LINE)

    # The grader collects outputs as another user, so leave the file
    # readable by everyone regardless of the inherited umask.
    os.umask(0o022)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
