"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = "$47,342. Monday's relief bounce reclaimed the Dec 6 close at $47,201 and held it as support into the UTC close, while the $47,509 intraday high capped follow-through."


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
