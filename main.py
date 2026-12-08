#!/usr/bin/env python3
"""Write the Daily Solana Research Formula entry to /output/entry.txt.

Entry for the make.fun competition "The Daily Solana Research Formula":
a practical daily workflow for Solana market research and alerting —
price checks, on-chain screening, sentiment filtering, Telegram alerts
with 24h de-duplication, and a weekly review loop that drops bad signals.
Writes the entry as UTF-8 text, sets mode 0644, and verifies the file
is byte-identical to the expected text before reporting the char count.
"""

import os

ENTRY = (
    "Daily Solana loop, every morning in order. 1) Price: CoinGecko + Jupiter "
    "for SOL and top-5 memecoins; flag any coin \u00b110% in 24h. 2) On-chain: "
    "SolanaFM for new launches, DexScreener for volume spikes over $500k; "
    "skip liquidity under $50k. 3) Sentiment: top 3 trending tickers on X and "
    "Discord; 5+ independent mentions = signal, fewer = noise. 4) Alert: a "
    "coin passing all three gets one Telegram alert (ticker, price, volume, "
    "trigger); never repeat a ticker within 24h. 5) Log each alert; every "
    "Sunday drop any signal wrong twice. Tools: CoinGecko, Jupiter, "
    "SolanaFM, DexScreener, Telegram."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match expected text"
    print(f"Wrote {OUTPUT_PATH}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
