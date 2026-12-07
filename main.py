"""Entry program: writes the four-line game pitch to /output/entry.txt."""
TEXT = """Name: Last Train Home
Hook: You are the night conductor of a train that only stops at stations people regret leaving, and every passenger you drop off changes the town behind you.
Core loop: In the first 30 seconds you punch three tickets, choose who boards, and pull the lever; each choice spends the train's limited light, so every stop is a trade-off.
Why replay: The passenger deck, station order, and light budget reshuffle every run, and towns remember your earlier routes, so a kind conductor and a ruthless one literally ride different railways."""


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
