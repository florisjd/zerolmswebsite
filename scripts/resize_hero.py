"""Resize a Gemini image into the sizes the ZeroLMS site uses.

Hero:  python scripts/resize_hero.py home.png home
Card:  python scripts/resize_hero.py contact.png contact --card
Needs Pillow:  pip install pillow
"""
import os, sys
from PIL import Image

def cover(im, w, h):
    """Scale to fill w x h, then crop the centre."""
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, name = sys.argv[1], sys.argv[2]
    out = os.path.join(os.path.dirname(__file__), '..', 'assets', 'hero')
    os.makedirs(out, exist_ok=True)
    im = Image.open(src).convert('RGB')
    if '--card' in sys.argv:
        for w in (480, 760):
            cover(im, w, round(w * 696 / 760)).save(os.path.join(out, f'{name}-{w}.webp'), quality=82)
    big = cover(im, 1920, 907)
    for w in (960, 1440, 1920):
        r = big if w == 1920 else big.resize((w, round(907 * w / 1920)), Image.LANCZOS)
        r.save(os.path.join(out, f'{name}-{w}.jpg'), quality=82, optimize=True, progressive=True)
        r.save(os.path.join(out, f'{name}-{w}.webp'), quality=80)
    print('Saved', name, 'to', os.path.abspath(out))

if __name__ == '__main__':
    main()
