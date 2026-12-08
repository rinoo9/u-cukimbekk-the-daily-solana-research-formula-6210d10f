"""The Daily Solana Research Formula.

A one-shot research routine for Solana: pull the market, scan new
listings, check catalysts, score what matters, and only alert on the
strongest setups. Pure standard library, deterministic output.

The entry is a single fixed string on purpose: the formula is the
deliverable, and re-running it must always produce the same text.
"""

import os

ENTRY = (
    "SOL DAILY: 1) Pull price, volume, top DEX pairs + funding. "
    "2) Scan new Solana listings on DexScreener, flag liq <$100k. "
    "3) Check X + project docs for catalysts. "
    "4) Score 0-10: momentum, liq, narrative. "
    "5) Alert only score >=7 with entry, invalidation, size. "
    "6) Log outcome next morning; drop rules that lose 3 days straight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
