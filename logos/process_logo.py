#!/usr/bin/env python3
"""Make near-white background transparent and autocrop a logo PNG.
Usage: python3 process_logo.py input.png output.png
The dark artwork is left intact; recoloring to white is done in CSS.
"""
import sys
from PIL import Image

def process(src, dst, thresh=235):
    im = Image.open(src).convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            # near-white -> transparent
            if r >= thresh and g >= thresh and b >= thresh:
                px[x, y] = (r, g, b, 0)
    # autocrop to visible content
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    im.save(dst)
    print(f"{dst}: {im.size[0]}x{im.size[1]}")

if __name__ == "__main__":
    process(sys.argv[1], sys.argv[2])
