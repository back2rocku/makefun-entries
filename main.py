"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = '$40 train home, $35 groceries to cook for my mother, $25 phone credit so she can reach me — last money goes to being present, not prepared.'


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
