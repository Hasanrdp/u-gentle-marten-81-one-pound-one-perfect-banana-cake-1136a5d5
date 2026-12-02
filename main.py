#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - make.fun entry.

Writes one complete classic banana cake recipe to /output/entry.txt.
Deterministic: the same bytes on every run. The text is verified
against a pinned SHA-256 and byte count before it is written, so a
changed recipe can never slip through silently.
"""

import hashlib
import os
import sys

RECIPE = """One Pound, One Perfect Banana Cake

1 lb (454 g) each: plain flour, softened butter, caster sugar, eggs (about 9), very ripe bananas (about 4). Also 1 tsp baking soda, 1 tsp vanilla, a pinch of salt.

Heat the oven to 175C (350F) and line a 23 cm loaf tin. Beat butter and sugar 5 minutes until pale. Beat in eggs one at a time, then vanilla. Mash the bananas, leaving lumps, and stir them in. Fold in flour, soda and salt until combined.

Scrape into the tin; bake 60-70 minutes, until a skewer comes out clean and the top springs back. Cool 15 minutes in the tin, then on a rack. Serve warm.

Variations: fold in 100 g dark chocolate chips and 80 g chopped walnuts; or swap half the sugar for brown sugar and add 2 tsp cinnamon for a warm spiced crumb.

Tips: use bananas speckled black and soft - under-ripe fruit gives no flavour. Cream butter and sugar fully; trapped air is what lifts the cake evenly. Stop folding the moment the flour disappears, or the crumb turns tough instead of moist."""

EXPECTED_SHA256 = "5284fbed479f8df0e4b776e928ef8ca48a990854b172fdda582ae806dd171cca"
EXPECTED_BYTES = 996


def main():
    text = RECIPE
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 1000 or not text.strip():
        print("gate: %d chars, outside 1..1000" % len(text), file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256 or len(data) != EXPECTED_BYTES:
        print("pinned check failed: sha256=%s bytes=%d chars=%d"
              % (digest, len(data), len(text)), file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print("wrote /output/entry.txt: %d chars, %d bytes, sha256 %s"
          % (len(text), len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
