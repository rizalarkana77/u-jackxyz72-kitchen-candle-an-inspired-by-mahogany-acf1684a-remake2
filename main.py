import os

ENTRY = """After-Dinner Mahogany Teakwood Candle (my original inspired-by recipe)

Makes one 220 ml amber jar for clearing cooking smells with a cozy wood scent. Weigh 180 g soy wax flakes, 16 g fragrance blend (8.9% of the wax), and a 3 g cotton wick sized for a 70 mm jar. From the public notes only, blend 7 g rich mahogany, 5 g black teakwood, 2.5 g dark oak, and 1.5 g frosted lavender: warm polished woods with a cool lavender lift. Not the proprietary formula.

1. Stick the wick in the jar centre and hold it straight with a peg.
2. Melt the wax in a jug over simmering water to 75C, stirring; never over direct heat.
3. Cool to 62C, add the 16 g blend, and stir gently for 2 minutes.
4. Pour slowly at 55C, leaving 10 mm headspace; tap the jar to release bubbles.
5. Set undisturbed 24 hours, trim the wick to 5 mm, then cure 10 days before lighting.

Safety: burn on a heatproof surface away from drafts, curtains, children, and pets; never leave it unattended, and stop at the last 10 mm of wax."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
