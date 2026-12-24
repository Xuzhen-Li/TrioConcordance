#!/usr/bin/env python3
"""Small Pillow drawing helpers for the teaching schematics (schematic only, no data)."""
import os
from PIL import Image, ImageDraw, ImageFont

REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

INK = "#1F2933"
MUTED = "#52606D"
LINE = "#7B8794"
PAL = {
    "blue":   ("#E3F0FB", "#2B6CB0"),
    "teal":   ("#DDF3EF", "#1F7A6B"),
    "orange": ("#FDEBD9", "#C05621"),
    "purple": ("#ECE6F8", "#6B46C1"),
    "green":  ("#E2F3E4", "#2F855A"),
    "red":    ("#FBE3E3", "#C53030"),
    "yellow": ("#FFF6D6", "#B7791F"),
    "gray":   ("#EEF1F4", "#52606D"),
    "white":  ("#FFFFFF", "#7B8794"),
}

_fonts = {}


def font(size, bold=False, mono=False):
    key = (size, bold, mono)
    if key not in _fonts:
        if mono:
            _fonts[key] = ImageFont.truetype(MONO_B if bold else MONO, size)
        else:
            _fonts[key] = ImageFont.truetype(BOLD if bold else REG, size, index=2)  # SC face
    return _fonts[key]


class Canvas:
    def __init__(self, w, h, title, subtitle=None, footer=None):
        self.w, self.h = w, h
        self.img = Image.new("RGB", (w, h), "#FFFFFF")
        self.d = ImageDraw.Draw(self.img)
        self.d.text((60, 40), title, font=font(46, True), fill=INK)
        y = 104
        if subtitle:
            self.d.text((60, y), subtitle, font=font(27), fill=MUTED)
        if footer:
            f = font(22)
            tw = self.d.textlength(footer, font=f)
            self.d.text((w - 60 - tw, h - 46), footer, font=f, fill=MUTED)
        self.d.line((60, h - 60, w - 60, h - 60), fill="#D9E2EC", width=2)

    # ---- text ----
    def wrap(self, text, f, maxw):
        out = []
        for para in text.split("\n"):
            words = para.split(" ")
            line = ""
            for wd in words:
                trial = wd if not line else line + " " + wd
                if self.d.textlength(trial, font=f) <= maxw:
                    line = trial
                else:
                    if line:
                        out.append(line)
                    line = wd
            out.append(line)
        return out

    def text(self, x, y, s, size=26, bold=False, fill=INK, mono=False, anchor="la"):
        self.d.text((x, y), s, font=font(size, bold, mono), fill=fill, anchor=anchor)

    def block(self, x, y, s, maxw, size=26, bold=False, fill=INK, align="left", lh=1.32, mono=False):
        f = font(size, bold, mono)
        lines = self.wrap(s, f, maxw)
        step = int(size * lh)
        for i, ln in enumerate(lines):
            if align == "center":
                self.d.text((x + maxw / 2, y + i * step), ln, font=f, fill=fill, anchor="ma")
            else:
                self.d.text((x, y + i * step), ln, font=f, fill=fill)
        return y + len(lines) * step

    # ---- shapes ----
    def box(self, x, y, w, h, color="blue", radius=18, width=3, fill=None, outline=None):
        f, o = PAL[color]
        self.d.rounded_rectangle((x, y, x + w, y + h), radius=radius, fill=fill or f,
                                 outline=outline or o, width=width)

    def card(self, x, y, w, h, title, body=None, color="blue", tsize=30, bsize=25,
             align="center", pad=22, title_fill=None):
        self.box(x, y, w, h, color)
        _, o = PAL[color]
        if align == "center":
            self.text(x + w / 2, y + pad, title, tsize, True, title_fill or o, anchor="ma")
            ty = y + pad + int(tsize * 1.45)
        else:
            self.text(x + pad, y + pad, title, tsize, True, title_fill or o)
            ty = y + pad + int(tsize * 1.45)
        if body:
            self.block(x + pad, ty, body, w - 2 * pad, bsize, False, INK, align)

    def lines_card(self, x, y, w, h, title, lines, color="blue", tsize=30, bsize=24, mono=False):
        """Card with a title and explicit lines (list of strings)."""
        self.box(x, y, w, h, color)
        _, o = PAL[color]
        self.text(x + 22, y + 18, title, tsize, True, o)
        yy = y + 18 + int(tsize * 1.5)
        for ln in lines:
            self.text(x + 22, yy, ln, bsize, False, INK, mono=mono)
            yy += int(bsize * 1.42)

    def arrow(self, p1, p2, color=LINE, width=4, head=16, dashed=False):
        import math
        x1, y1 = p1
        x2, y2 = p2
        if dashed:
            n = 18
            for i in range(n):
                if i % 2 == 0:
                    a = (x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n)
                    b = (x1 + (x2 - x1) * (i + 1) / n, y1 + (y2 - y1) * (i + 1) / n)
                    self.d.line((a, b), fill=color, width=width)
        else:
            self.d.line((x1, y1, x2, y2), fill=color, width=width)
        ang = math.atan2(y2 - y1, x2 - x1)
        a1 = ang + math.radians(150)
        a2 = ang - math.radians(150)
        self.d.polygon([(x2, y2), (x2 + head * math.cos(a1), y2 + head * math.sin(a1)),
                        (x2 + head * math.cos(a2), y2 + head * math.sin(a2))], fill=color)

    def elbow(self, pts, color=LINE, width=4, head=16):
        for a, b in zip(pts[:-2], pts[1:-1]):
            self.d.line((a, b), fill=color, width=width)
        self.arrow(pts[-2], pts[-1], color, width, head)

    def diamond(self, cx, cy, w, h, text, color="yellow", size=25):
        f, o = PAL[color]
        self.d.polygon([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)],
                       fill=f, outline=o)
        self.d.line([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy), (cx, cy - h / 2)], fill=o, width=3)
        lines = self.wrap(text, font(size, True), w * 0.62)
        step = int(size * 1.3)
        y0 = cy - len(lines) * step / 2
        for i, ln in enumerate(lines):
            self.d.text((cx, y0 + i * step), ln, font=font(size, True), fill=o, anchor="ma")

    def pill(self, x, y, text, color="gray", size=22, padx=14, pady=7):
        f = font(size, True)
        tw = self.d.textlength(text, font=f)
        h = size + 2 * pady
        w = tw + 2 * padx
        fill, o = PAL[color]
        self.d.rounded_rectangle((x, y, x + w, y + h), radius=h / 2, fill=fill, outline=o, width=2)
        self.d.text((x + padx, y + pady - 2), text, font=f, fill=o)
        return w, h

    def save(self, path):
        if os.path.exists(path):
            raise SystemExit("refusing to overwrite existing file: " + os.path.basename(path))
        self.img.save(path, "PNG", dpi=(300, 300))
        print("wrote", os.path.basename(path), self.img.size)
