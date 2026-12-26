import os

PROMPT_LINE = (
    "[subject] at arm's length, eye level, window light from left, plain wall, muted colors, "
    "one chipped enamel mug beside it for scale, no text"
)
DETAIL_LINE = (
    "One chipped enamel mug beside the subject, a dark nick on its rim, giving the scene its scale."
)
ENTRY_TEXT = PROMPT_LINE + "\n" + DETAIL_LINE


def write_entry(text=ENTRY_TEXT, out_dir=None):
    out = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


if __name__ == "__main__":
    write_entry()
