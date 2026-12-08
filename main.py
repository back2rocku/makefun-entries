"""Entry program: writes the TypeScript prompt formula to /output/entry.txt."""
TEXT = "PASTE THIS: Build [APP: ___] in TypeScript ([stack: ___], target: [runtime: ___]). Non-negotiables: strict:true, no any/@ts-ignore/non-null ! without a commented proof; parse all external data with Zod at the boundary; every async path returns Result<T,E> or throws a typed error—no swallowed catches, no floating promises. Structure: pure core logic separate from I/O adapters; small functions, explicit types on exports. Tests: Vitest unit tests for core logic incl. edge+failure cases, one integration test per user flow; coverage of core >=90%. Gate: `tsc --noEmit`, ESLint+Prettier clean, `npm test` green, production build succeeds—fix, never disable a rule to pass. Verify before claiming done: run all gates, paste their output, list files changed, state remaining risks. If ambiguous, state your assumption in one line and proceed. Variants: [CLI|API|web]—swap only the adapter layer."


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
