"""Entry program: writes the refreshed Bitcoin close call to /output/entry.txt."""
TEXT = "$48,320 — BTC reclaimed the $47,201 Dec 6 close, pushed to a $48,767 intraday high, and is holding near $48,185 with buyers defending every dip; expect a firm close just above $48,300."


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
