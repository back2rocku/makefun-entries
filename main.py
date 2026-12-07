"""Entry program: writes the rendang recipe text to /output/entry.txt."""
TEXT = """Rendang Daging Sapi ala Padang

Rendang is Indonesia's slow masterpiece: beef braised in coconut milk and a
deep spice paste until the liquid disappears and the meat fries gently in its
own rendered oil, turning mahogany-dark and intensely savoury. This is the dry
Padang style, the one that keeps for days and tastes better tomorrow.

Serves 6. Allow about 3 hours, most of it unattended simmering.

What you need
- 1 kg beef chuck or shin, cut into 4 cm cubes, some fat left on
- 1.5 litres coconut milk (about 1 litre thick, 500 ml thin), from 3 mature coconuts
- 100 g kerisik: grated coconut toasted until deep golden, pounded until oily
- 3 tablespoons coconut oil

Spice paste, blended smooth with a splash of the thin coconut milk
- 150 g shallots
- 6 cloves of garlic
- 100 g red chillies (curly chillies for body, a few bird's eye for heat)
- 30 g fresh ginger
- 30 g galangal
- 20 g fresh turmeric
- 5 candlenuts
- 1 teaspoon coriander seed, toasted
- 1 teaspoon fine salt, plus more at the end

Aromatics
- 3 lemongrass stalks, bruised
- 1 thumb of galangal, bruised
- 6 kaffir lime leaves, torn
- 2 bay leaves
- 2 turmeric leaves if you can find them, otherwise extra lime leaves
- 1 tablespoon tamarind water
- 1 teaspoon palm sugar, optional (Padang rendang is savoury, not sweet)

Method
1. Fry the spice paste in the coconut oil over medium heat for 8 to 10 minutes,
   stirring often, until it darkens a little, smells sweet and cooked, and the
   oil begins to split from the paste.
2. Add the aromatics and the beef. Stir for about 5 minutes until every cube is
   coated and the surface of the meat turns opaque.
3. Pour in all the coconut milk and bring it to the gentlest possible simmer.
   It should barely tremble, never boil hard.
4. Simmer uncovered for 2.5 to 3 hours. Stir every 10 to 15 minutes at first,
   then more and more often as it thickens, almost constantly in the last
   45 minutes. Watch the sauce change: soupy, then creamy, then oily, then dry
   and dark brown. Scrape the bottom well in the final stage so nothing scorches.
5. Stir in the kerisik for the last 45 minutes. Season with salt and the
   tamarind water. Keep cooking until the rendang is nearly dry, the oil
   glistens on the surface, and the beef is tender but still holds its shape.
6. Rest off the heat for 20 minutes. Serve with plain steamed rice and something
   fresh and sharp alongside, such as cucumber or a quick pickled shallot salad.

Notes from the cook
- A wide, heavy pot makes the reduction even and the final stirring easier.
- The wet, saucy stage is called kalio. Keep going past it: rendang is done when
  the sauce has vanished into the meat and the colour is deep mahogany, almost
  black at the edges.
- It keeps for a week in the fridge and genuinely improves overnight, as the
  spices settle into the beef."""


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
