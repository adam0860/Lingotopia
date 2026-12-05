import sys
from PIL import Image
from pix import Img


def sheet(imgs, cols=10, scale=4, pad=4, bg=(60, 60, 70, 255)):
    names = list(imgs)
    cw = max(i.w for i in imgs.values())
    ch = max(i.h for i in imgs.values())
    rows = (len(names) + cols - 1) // cols
    W, H = cols * (cw + pad) + pad, rows * (ch + pad) + pad
    out = Image.new("RGBA", (W * scale, H * scale), bg)
    for n, name in enumerate(names):
        x = pad + (n % cols) * (cw + pad)
        y = pad + (n // cols) * (ch + pad)
        im = imgs[name].to_pil(scale)
        out.alpha_composite(im, (x * scale, y * scale))
    return out
