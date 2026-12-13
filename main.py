import os

ENTRY = """Mademoiselle at Home (inspired-by, 30 ml spray)
You need: a 30 ml glass spray bottle, small funnel, 25 ml plain vodka or perfumer's alcohol, 1 tsp distilled water, and dropper bottles of the essential/fragrance oils below.
Build in three layers, swirling 10 seconds after each:
1. Anchor (base): white musk 6 drops, vanilla 4, patchouli 2, vetiver 1.
2. Bloom (heart): May rose 6, jasmine 5, lychee 4.
3. Sparkle (top): Sicilian (sweet) orange 10, bergamot FCF 8.
Add alcohol and water, cap, shake 30 seconds. Rest overnight in the dark — no long maceration — then shake and test on paper first. Bright orange-bergamot opens, rose-jasmine-lychee blooms, soft musky vanilla-patchouli lingers. Too sharp? Add 2 drops musk; too soft? Add 2 orange. Patch-test skin first; keep from flames and eyes."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
