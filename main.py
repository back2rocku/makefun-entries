"""Entry program: writes the entry text to /output/entry.txt."""
TEXT = """Rendang Sapi Padang — beef cooked dry and dark in spiced coconut milk

Serves 6. About 3.5 hours, mostly gentle simmering. This is the dry Padang style:
the sauce cooks down until it clings to the beef as a dark, oily, intensely savory coating.

Ingredients
- 1 kg beef chuck or shin, cut into 4 cm cubes (keep some fat on)
- 1 litre thick coconut milk plus 500 ml thin coconut milk, from 3 mature coconuts
- 100 g kerisik: grated coconut toasted deep golden, then pounded until oily
- 3 tbsp coconut oil

Spice paste (blend smooth with a little thin coconut milk)
- 150 g shallots
- 6 garlic cloves
- 100 g red chilies (curly chilies for body, bird's eye chilies for heat)
- 30 g ginger
- 30 g galangal
- 20 g fresh turmeric
- 5 candlenuts
- 1 tsp coriander seeds, toasted
- 1 tsp fine salt, plus more to finish

Aromatics
- 3 lemongrass stalks, bruised
- 1 thumb of galangal, bruised
- 6 kaffir lime leaves, torn
- 2 bay leaves
- 2 turmeric leaves if you can find them (or extra lime leaves)
- 1 tbsp tamarind water
- 1 tsp palm sugar (optional; Padang rendang is savory, not sweet)

Steps
1. Fry the spice paste in the coconut oil over medium heat for 8-10 minutes, stirring,
   until it darkens slightly, smells sweet and cooked, and the oil splits from the paste.
2. Add the aromatics and the beef. Stir for 5 minutes until every cube is coated and
   the surface of the meat turns opaque.
3. Pour in all the coconut milk. Bring it to the gentlest simmer, never a rolling boil.
4. Simmer uncovered for 2.5-3 hours. Stir every 10-15 minutes at first, then almost
   constantly in the last 45 minutes as it thickens. The sauce moves through stages:
   soupy, then creamy, then oily, then dry and dark brown. Stir the bottom well in the
   final stage so nothing scorches.
5. Stir in the kerisik for the last 45 minutes. Season with salt and the tamarind water.
   Keep cooking until the rendang is almost dry, the oil glistens on the surface, and the
   beef is tender but still holds its shape.
6. Rest 20 minutes off the heat. Serve with plain steamed rice and something fresh and
   sharp alongside, like sliced cucumber or a quick pickled shallot salad.

Cook's notes
- A wide, heavy pot makes the reduction even and the final stirring easier.
- The wet stage is kalio; keep going past it. Rendang is done when the sauce has
  disappeared into the meat and the color is deep mahogany, almost black at the edges.
- It tastes even better the next day, and keeps for a week in the fridge."""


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
