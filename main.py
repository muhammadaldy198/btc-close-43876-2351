import os
from pathlib import Path

# A forced-selling washout leaves room for a relief close once covering starts.

ENTRY = (
    "$43,876. After the liquidation cascade flushed leveraged longs, "
    "spot buyers defending the intraday low and short covering into thin "
    "weekend liquidity lift the close as panic selling exhausts itself."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
