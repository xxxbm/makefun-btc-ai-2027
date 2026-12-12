"""One line for 2027: Bitcoin and AI.

Entry for make.fun's "One Line for 2027: Bitcoin and AI" bounty.
Writes the line to /output/entry.txt and prints it.
"""

from pathlib import Path

LINE = (
    "By Dec 31, 2027, AI agents will sign 1%+ of Bitcoin transactions, "
    "yet BTC's price will be set by ETF flows, not agents — the "
    "machines will move the coins, Wall Street will move the market."
)
MAX_CHARS = 200


def write_line(text: str) -> Path:
    """Write text to /output/entry.txt, falling back to ./output."""
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, limit is {MAX_CHARS}")
    write_line(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
