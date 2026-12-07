"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = "Indonesia is 17,000 islands where your morning starts with a volcano sunrise, lunch is rendang in a warung by the rice terraces, and by sunset you're swimming with manta rays — book the flight, the islands handle the rest."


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
