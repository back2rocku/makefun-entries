"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = "Payments still route through a 'temporary' fix from 2019, auth has three competing systems, and utils/ contains its own utils/."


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
