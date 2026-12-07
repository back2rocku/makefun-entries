"""Entry program: writes the Christmas Bitcoin call to /output/entry.txt."""
TEXT = """$49,800 on Christmas Day. Bitcoin reclaimed the Dec 6 close at $47,201 and held it as a floor through Dec 7, even after an intraday washout to $43,420 — that reclaim-and-hold pattern says sellers are exhausted rather than in control. The $47,509 intraday high is the near-term ceiling; a daily close above it opens the $50k psychological magnet, which tends to pull price in during thin holiday liquidity. With 18 days to Dec 25, expect a grind higher with one more shakeout toward $45k before the final push. Base case $49,800, range $46,500–$52,000."""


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
