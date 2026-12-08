"""Entry program: writes the Solana research formula to /output/entry.txt."""
TEXT = "06:00 UTC daily: 1) INGEST Birdeye+DexScreener price/OHLCV, Helius swaps/liquidity, Solana Tracker whales, TokenUnlocks, LunarCrush sentiment; cache JSON to S3. 2) SCORE Python/pandas: volume z-score, liquidity delta, holder concentration, Drift funding; Claude notes catalysts; flag >7/10. 3) ALERT Telegram+Slack only if volume >3x 7d avg AND liquidity >$100k AND move >8%; dedupe by mint, 6h cooldown, max 5/day. 4) 07:00 brief: movers, risks, watchlist diff. FAIL-SAFE: backoff retries, stale banner if feed >15m old, healthchecks.io dead-man switch; failures alert loudly, never silent."


def main():
    try:
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        with open('output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == '__main__':
    main()
