"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = "import re;print([n for n in range(2,1000)if not re.match(r'(..+?)\\1+$','1'*n)])"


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
