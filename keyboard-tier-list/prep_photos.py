#!/usr/bin/env python3
"""Normalises downloaded product shots: photos/raw/<id>.* -> photos/<id>.png

Trims the empty (white or transparent) border around the keyboard so it fills
its card, and flattens onto white. Usage: python3 -I prep_photos.py
"""
import os, sys
from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.abspath(__file__))
RAW, OUT = os.path.join(ROOT, "photos", "raw"), os.path.join(ROOT, "photos")

for f in sorted(os.listdir(RAW)):
    id_, _ = os.path.splitext(f)
    im = Image.open(os.path.join(RAW, f)).convert("RGBA")
    flat = Image.new("RGBA", im.size, (255, 255, 255, 255))
    flat.alpha_composite(im)
    rgb = flat.convert("RGB")
    diff = ImageChops.difference(rgb, Image.new("RGB", rgb.size, (255, 255, 255))).convert("L")
    box = diff.point(lambda v: 255 if v > 18 else 0).getbbox() or (0, 0, *rgb.size)
    pad = int(max(rgb.size) * 0.02)
    box = (max(0, box[0] - pad), max(0, box[1] - pad), min(rgb.width, box[2] + pad), min(rgb.height, box[3] + pad))
    out = rgb.crop(box)
    out.thumbnail((1400, 1400))
    out.save(os.path.join(OUT, id_ + ".png"))
    print(id_, rgb.size, "->", out.size, file=sys.stderr)
