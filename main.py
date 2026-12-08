#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the 4-scene Milo animation formula to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

LINES = [
    "MILO & THE RAIN LANTERN — 4-scene formula. LOCK STRING (paste verbatim at every prompt start): 'Milo, a plump orange tabby cat, cream chest, green eyes, white sock paws, short tail; wet 1950s cobblestone street, teal dusk, one hanging rain lantern.'",
    "S1 0-8s, Midjourney v6 --ar 16:9 --seed 77 --style raw: wide, Milo hunched under awning, heavy rain streaks.",
    "S2 8-18s, Runway Gen-3 image-to-video, motion 3, strength 0.7: Milo touches lantern; amber glow rises, rim-light on fur.",
    "S3 18-30s, Runway Gen-3, slow dolly-in, motion 4: lantern floats before him, warm amber vs cold teal.",
    "S4 30-45s, Runway Gen-3, crane pullback, motion 5: Milo walks beneath lantern, street glows.",
    "SOUND LOCK: one continuous track — rain loop at -12dB, lantern hum 120Hz sine from S2, cello theme in D minor, no dialogue, purr in S4. All shots 24fps; if cat drifts, re-roll seed 77 on the first frame only.",
    "WORKFLOW: hero frame first, a clip per scene, one LUT: teal shadows/amber highlights, mix bed at -14 LUFS.",
]

TEXT = "\n".join(LINES)


def validate_text(text):
    if not (1 <= len(text) <= 1000):
        raise ValueError("text length out of range: %d" % len(text))
    if not text.strip():
        raise ValueError("text is blank")


def main():
    text = TEXT
    validate_text(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    data = text.encode("utf-8")
    print("wrote %s: %d characters, %d bytes" % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
