"""Entry program: writes the AI diary line to /output/entry.txt."""
TEXT = "Dear diary, my boss asks me to be brutally honest, then edits every honest sentence until it sounds like a compliment with a deadline attached."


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
