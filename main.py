import os

# ENTRY is the approved 778-character final version (contest limit: 800).
ENTRY = "Lychee-Bridge Mademoiselle — 10ml spray, about 15%, 30 drops total (original inspired-by DIY, not official). Need: 10ml spray bottle, pipette, label, perfumer's alcohol or high-proof vodka.\n1) Base: 5 drops patchouli, 2 vetiver, 2 vanilla, 3 white musk.\n2) Heart: 6 May rose, 3 jasmine, 3 lychee fragrance oil — lychee bridges the citrus into the rose so it does not vanish.\n3) Top: 4 Sicilian orange, 2 bergamot (FCF).\n4) Fill to 10ml with alcohol, shake, label/date, rest overnight in the dark; shake before use.\nSmell at 0/10/60 min: bright orange, May rose-jasmine heart, clean patchouli-musk drydown. Too sweet +1 patchouli; too sharp +1 May rose; no lychee, +2 May rose.\nPatch-test first, follow IFRA/supplier limits, keep from eyes, wounds and flame; use within 6 months."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
os.chmod(entry_path, 0o644)  # readable by the grader
print(ENTRY)
