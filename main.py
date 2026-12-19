"""The Pillow's Alibi: One Funny Line — make.fun bounty entry.

Writes one funny line in English, up to 160 characters, spoken by a
pillow defending itself for making its owner late.

Stdlib only. Fully deterministic: the same line is written on every run.
"""

import os

# Courtroom alibi (the title's frame), distinct pillow voice (the cool
# side is a pillow's one seductive feature), and the twist at the end:
# the pillow flips from accused to hostage. One crisp line, no padding.
LINE = (
    "Your Honor, I didn't trap him in bed: he flipped me to the cool "
    "side, whispered 'five more minutes,' and just like that, I was the hostage."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
