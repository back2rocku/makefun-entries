"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = 'The world ends on 29 February 2028, because even the calendar only pretends that day exists once every four years, and reality will finally take the hint.'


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
