# After-dinner kitchen candle, weighed in grams for a first-timer.
# Blend maths: 7 + 5 + 2.5 + 1.5 = 16 g fragrance into 180 g wax.
# Temperatures are Celsius; cure time is counted in full days.
import os

ENTRY = """Mahogany Teakwood, After Dinner - an original inspired-by kitchen candle

Yield: one 220 ml amber jar to freshen the room after cooking. On a kitchen scale weigh 180 g soy wax flakes and 16 g fragrance blend (8.9% load); use a 3 g cotton wick rated for a 70 mm jar. My blend, from the public notes alone: 7 g rich mahogany, 5 g black teakwood, 2.5 g dark oak, 1.5 g frosted lavender - polished dark woods, cooled by lavender. It is not the proprietary formula.

Method: centre the wick and peg it upright. Melt the wax in a jug set in simmering water until it reaches 75C, never over direct heat. Off the heat, cool to 62C, stir in the blend for 2 minutes, then pour slowly at 55C to 10 mm below the rim. Tap out bubbles, leave undisturbed 24 hours, trim the wick to 5 mm, and cure a full 10 days so the woods meld before the first burn.

Safety: place on a heatproof tray away from curtains, drafts, children, and pets; never burn unattended, and extinguish for good at 10 mm of remaining wax."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
