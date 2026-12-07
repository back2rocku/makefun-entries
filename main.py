"""Entry program: writes the Christmas Bitcoin call to /output/entry.txt."""
TEXT = """$49,800 on Christmas Day. The Dec 7 bounce reclaimed the Dec 6 close at $47,201 and held it as a floor, which flips the short-term trend from falling to basing. Holiday weeks cut both ways: thin order books exaggerate moves, but year-end window dressing and ETF rebalancing flows lean bid into the final print of the year. The $47,509 intraday high is the first ceiling; a daily close through it opens the $50k magnet, and round numbers attract resting sell orders, so the run likely stalls just under $50,000 rather than breaking it cleanly. Downside needs a close back under $47,201 to revive the December slide; absent that, drift up into Christmas with $49,800 as the resting point."""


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
