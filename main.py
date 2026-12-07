"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = "2027: rice hits Rp25,000 a kilo and warung owners start pricing lunch like crypto — 'today's nasi campur is up 4%.'"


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
