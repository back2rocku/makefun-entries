"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = "Sorry I'm late — a six-year-old locked his bike to my gate and only accepted payment in stickers, and I had to go back inside twice to negotiate."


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
