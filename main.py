"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = 'Four stars: meals on time, laptop warm, but closed doors are fascism and 3am zoomies are still a disciplinary issue.'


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
