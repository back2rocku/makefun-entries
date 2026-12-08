"""Entry program: writes the memecoin pitch to /output/entry.txt."""
TEXT = "$NAPCOIN: the first coin that only pumps while you sleep, so waking up rich is finally a documented side effect of napping."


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
