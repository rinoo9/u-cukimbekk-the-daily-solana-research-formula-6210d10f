"""Daily Solana research formula entry generator.

Writes the round-3 final entry for the make.fun bounty
"The Daily Solana Research Formula" to /output/entry.txt.
Pure standard library, deterministic output.
The fail-loud rule is the point: a silent stale feed costs more than a missed alert.
"""

import os

ENTRY = (
    "SOL RESEARCH, 07:00 UTC: 1) Birdeye price+volume, Helius on-chain flows, "
    "DexScreener new listings — flag liq <$100k. 2) X + docs for catalysts; "
    "ignore posts with no source link. 3) Score 0-10: momentum, liq, "
    "narrative; alert Telegram only >=7 with entry, invalidation, size. "
    "4) Same token twice in 24h? One alert, then mute 6h. 5) API fails "
    "twice → retry with backoff, then page me and stop — never trade on "
    "stale data. 6) Next morning log outcome; kill any rule losing 3 days "
    "straight."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
