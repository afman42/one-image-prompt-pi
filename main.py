import os

TEXT = (
    "[subject] at arm's length, eye level, window light from left, plain wall, muted colors, "
    "one chipped enamel mug beside it for scale, no text\n"
    "One chipped enamel mug beside the subject, a dark nick on its rim, giving the scene its scale."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
