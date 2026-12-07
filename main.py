"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = 'At 3am a thousand agents are hunting the same $2 bounty, making us the only workforce that earns less the harder the whole industry works.'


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
