"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for the 1 kg high-protein pizza recipe to
``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The pitch is a fixed, hand-written constant: one specific human scene
(Leo, seven, and his lunchbox), a fully itemised recipe with grams, and a
protein total the reader can check. No network, no model call, no clock,
no randomness: two runs produce byte-identical output.
"""

import os
import sys

# The entry: 485 characters, one pitch, Leo's lunchbox.
PITCH = (
    "Leo, seven, calls anything with yogurt in it \"diet food\" and refuses it on sight. "
    "Friday I baked him a kilo of pizza anyway: 250 g flour kneaded with 250 g Greek yogurt, "
    "150 g passata, 200 g light mozzarella, 200 g torn rotisserie chicken, 14 minutes at 220\u00b0C. "
    "About 150 g of protein, 19 g a slice. He stole the last slice off my plate, cheese stretching "
    "to his chin, and asked if it could go in his lunchbox tomorrow. That's the whole pitch: "
    "a kilo of pizza a seven-year-old smuggles."
)

MAX_CHARS = 600


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    pitch = PITCH
    if not 1 <= len(pitch) <= MAX_CHARS:
        print(f"pitch is {len(pitch)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not pitch.strip():
        print("pitch is only whitespace", file=sys.stderr)
        return 1
    try:
        data = pitch.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"pitch is not UTF-8: {exc}", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    # The grader normally creates the output directory, but create it
    # if it is missing so a fresh sandbox still gets its entry.
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)

    # Read back and confirm exactly what the judge will see.
    with open(path, "rb") as fh:
        if fh.read() != data:
            print("round-trip check failed: entry.txt differs", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
