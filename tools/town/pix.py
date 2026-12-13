"""Tiny pixel-art toolkit for the Lingo Town sprites.

Everything in the game's art is drawn by code from these few calls, so the app
ships a compact JSON file rather than image files, and the art can be
regenerated and tweaked in text. An `Img` is an RGBA numpy array; colours are
'#rrggbb' strings or (r, g, b, a) tuples.
"""
import numpy as np

CH = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def rgba(c, a=255):
    if isinstance(c, tuple):
        return c if len(c) == 4 else (c[0], c[1], c[2], a)
    c = c.lstrip("#")
    if len(c) == 8:
        return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), int(c[6:8], 16))
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), a)


def shade(c, f):
    """Darken (f<1) or lighten (f>1) a colour."""
    r, g, b, a = rgba(c)
    if f <= 1:
        return (int(r * f), int(g * f), int(b * f), a)
    t = f - 1
    return (int(r + (255 - r) * t), int(g + (255 - g) * t), int(b + (255 - b) * t), a)


def mix(c1, c2, t):
    a, b = rgba(c1), rgba(c2)
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(4))


class Img:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.a = np.zeros((h, w, 4), np.uint8)

    def copy(self):
        o = Img(self.w, self.h)
        o.a = self.a.copy()
        return o

    def px(self, x, y, c):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            self.a[y, x] = rgba(c)

    def get(self, x, y):
        return tuple(int(v) for v in self.a[y, x])

    def rect(self, x, y, w, h, c):
        x, y, w, h = int(x), int(y), int(w), int(h)
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.px(xx, yy, c)

    def hline(self, x, y, n, c):
        self.rect(x, y, n, 1, c)

    def vline(self, x, y, n, c):
        self.rect(x, y, 1, n, c)

    def frame(self, x, y, w, h, c):
        self.hline(x, y, w, c)
        self.hline(x, y + h - 1, w, c)
        self.vline(x, y, h, c)
        self.vline(x + w - 1, y, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.px(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def ellipse(self, cx, cy, rx, ry, c):
        """Filled ellipse; (cx, cy) is the centre in pixel units (may be .5)."""
        for y in range(int(cy - ry - 1), int(cy + ry + 2)):
            for x in range(int(cx - rx - 1), int(cx + rx + 2)):
                if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1.0:
                    self.px(x, y, c)

    def paste(self, o, x, y):
        for yy in range(o.h):
            for xx in range(o.w):
                p = o.a[yy, xx]
                if p[3] == 255:
                    self.px(x + xx, y + yy, tuple(int(v) for v in p))
                elif p[3] > 0:
                    # blend translucent pixels (shadows)
                    tx, ty = x + xx, y + yy
                    if 0 <= tx < self.w and 0 <= ty < self.h:
                        d = self.a[ty, tx].astype(float)
                        a = p[3] / 255.0
                        if d[3] == 0:
                            self.a[ty, tx] = p
                        else:
                            for k in range(3):
                                d[k] = d[k] * (1 - a) + p[k] * a
                            self.a[ty, tx] = [int(d[0]), int(d[1]), int(d[2]), 255]

    def mirror(self):
        o = Img(self.w, self.h)
        o.a = self.a[:, ::-1].copy()
        return o

    def outline(self, c, inner=False):
        """1px outline around opaque pixels, drawn into transparent neighbours."""
        o = self.copy()
        col = rgba(c)
        for y in range(self.h):
            for x in range(self.w):
                if self.a[y, x, 3] == 0:
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < self.w and 0 <= ny < self.h and self.a[ny, nx, 3] == 255:
                            o.a[y, x] = col
                            break
        return o

    def shadow(self, cx, cy, rx, ry, alpha=70):
        self.ellipse(cx, cy, rx, ry, (20, 20, 40, alpha))

    def to_pil(self, scale=1):
        from PIL import Image
        im = Image.fromarray(self.a, "RGBA")
        if scale != 1:
            im = im.resize((self.w * scale, self.h * scale), Image.NEAREST)
        return im


def encode(img):
    """-> {"w","h","p": palette, "r": rows}. Raises if the sprite needs >62 colours."""
    pal, rows = [], []
    idx = {}
    for y in range(img.h):
        row = []
        for x in range(img.w):
            p = tuple(int(v) for v in img.a[y, x])
            if p[3] == 0:
                row.append(".")
                continue
            if p not in idx:
                if len(pal) >= len(CH):
                    raise ValueError("sprite has more than %d colours" % len(CH))
                idx[p] = CH[len(pal)]
                pal.append("%02x%02x%02x" % p[:3] + ("" if p[3] == 255 else "%02x" % p[3]))
            row.append(idx[p])
        rows.append("".join(row))
    return {"w": img.w, "h": img.h, "p": pal, "r": rows}


def decode(s):
    img = Img(s["w"], s["h"])
    pal = [rgba(("#" + c)) for c in s["p"]]
    for y, row in enumerate(s["r"]):
        for x, ch in enumerate(row):
            if ch != ".":
                img.a[y, x] = pal[CH.index(ch)]
    return img
