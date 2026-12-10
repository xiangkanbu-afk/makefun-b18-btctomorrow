#!/usr/bin/env python3
"""Write a one-line BTC tomorrow close prediction to /output/entry.txt."""

TEXT = "Bitcoin will close tomorrow at $50,850 as renewed spot ETF inflows and a dovish Fed outlook lift BTC through $50,000 resistance."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
