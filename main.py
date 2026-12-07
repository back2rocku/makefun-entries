"""Entry program: writes the one-line joke to /output/entry.txt."""
TEXT = 'My AI assistant has read every book ever written and still opens with "Great question!" like it just woke up from a nap in the library.'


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
