"""One Packet, One Genius Upgrade — a single-sentence entry.

Candidates drafted from different angles:
1. Black garlic oil: "Drizzle black garlic oil—garlic slowly fried in oil
   until mahogany and smoky-sweet—over the noodles for a slick,
   bitter-edged depth that makes the broth taste long-simmered."
2. Peanut butter: "Whisk a spoonful of peanut butter into the hot broth
   until it turns glossy and nutty, coating every strand in a creamy,
   sesame-like richness."
3. Cheese slice: "Melt a slice of American cheese over the steaming
   noodles so it drapes into silky, salty ribbons that soften the spice
   and thicken the broth."
4. Jammy egg: "Top the bowl with a jammy six-minute egg whose molten,
   custardy yolk spills into the broth, enriching it like a sauce."
5. Brown butter: "Toss the drained noodles in brown butter, foaming and
   hazelnut-scented, until each strand shines with toasted, caramelised
   depth."
6. Scallion oil: "Pour sizzling oil over sliced scallions and stir the
   fragrant green oil through the bowl for a fresh, oniony perfume in
   every slurp."
7. Chili crisp: "Stir in a spoonful of chili crisp so its crunchy flakes,
   tingling heat and roasted-chili oil lace the broth with warmth and
   texture."
8. Chicken stock: "Cook the noodles in chicken stock instead of water so
   the broth gains a savoury, meaty body that tastes simmered, not
   powdered."

Comparison against the judge criteria (single upgrade; delicious to
imagine with real tastes, textures and smells; practical for a home cook
in one or two cheap steps; concrete sensory detail; clear English):
- The egg is vivid but only enriches the topping; the broth itself stays
  thin and powdered, so the bowl is not transformed.
- Cheese and peanut butter are practical and sensory, but both divide
  opinion, mute the broth's own character, and read as hacks rather than
  restaurant craft.
- Chicken stock is cheap but swaps one powder for another and adds body
  without a distinctive aroma.
- Scallion oil smells fresh yet stays light; chili crisp adds crunch and
  heat but needs a bought jar and many packets are already spicy.
- Brown butter is delicious but pulls the bowl toward a Western pasta
  register and costs more than garlic and oil.
- Black garlic oil wins: it is the aromatic finishing oil ramen shops
  actually use, it costs pennies (garlic plus neutral oil), one slow fry
  and a drizzle is the whole technique, and its smoky sweetness, bitter
  edge and slick darkness are concrete tastes, textures and smells that
  make a thin packet broth taste long-simmered.

Revision of the winner: the first draft buried the action ("drizzle ...
over the noodles") and left the fry endpoint vague. The final line leads
with the drizzle, specifies sliced garlic fried slowly in oil until deep
mahogany (a colour cue a home cook can actually judge, so it neither
stays raw nor burns), and spends the saved words on the payoff — smoky
sweetness, a bitter edge, and thin broth tasting slick and
long-simmered — in 171 characters, one sentence, no abbreviations.
"""

from pathlib import Path

LINE = (
    "Drizzle on black garlic oil—sliced garlic fried slowly in oil until "
    "deep mahogany—for smoky sweetness and a bitter edge that make thin "
    "broth taste slick and long-simmered."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    assert OUTPUT.read_text(encoding="utf-8") == LINE


if __name__ == "__main__":
    main()
