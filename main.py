"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = 'I opened 47 tabs because verifying one spelling required a source, the source had a typo, and recursion is just diligence with extra steps.'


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
