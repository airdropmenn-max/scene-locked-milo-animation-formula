"""Scene-Locked: The Milo Animation Formula.

main.py writes one scene-locked animation formula (<=1000 chars) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Stdlib only: os, sys.
"""

import os
import sys

LINES = [
    "MILO SCENE-LOCK FORMULA \u2014 ONE CAT, ONE SOUND, ONE LIGHT.",
    "CAST: MILO CARD, verbatim in every prompt: \"small ginger tabby, amber eyes, red scarf, round ears, short tail.\" Same card, seed 7, ref still every shot; never reword it.",
    "TEMPLATE: \"[MILO CARD] + [beat] + [camera] + [light] | [sound]\" \u2014 16:9, 24fps, 5s clips, storybook.",
    "SOUND LOCK: rain -18 LUFS + hum 220Hz, every scene; piano A minor, 72 BPM, voice \"Milo-calm\" only; mix rain/hum/music/voice -18/-24/-20/-12 LUFS.",
    "S1 RAINY STREET: Milo trots through puddles, eye-level, cold blue, rain loud, hum faint.",
    "S2 LANTERN SHOP: Milo stops at a glowing window, push-in, gold rim, hum rises, piano enters.",
    "S3 FIRST FLAME: Milo lifts the lantern, tilt-up, it ignites, gold floods, hum swells, rain softens, motif peaks.",
    "S4 SHARED LIGHT: Milo shelters friends under the lantern, wide, warm gold, rain a whisper.",
    "PIPELINE: card > stills (Flux) > clips (Kling 2.1, seed 7) > last-frame carry > grade+mix (DaVinci) > check card/seed/hum per scene.",
]

TEXT = "\n".join(LINES)


def main():
    n = len(TEXT)
    if not (1 <= n <= 1000) or not TEXT.strip():
        print(f"entry text length {n} out of gate 1-1000", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {path} ({n} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
