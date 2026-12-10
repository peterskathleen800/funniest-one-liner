import os
# Funniest One-Liner — one-line entry, 52 chars.
# Revised: comment-only tweak; entry text unchanged.
LINE = "I used self-checkout to save time. Now I'm on staff."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
