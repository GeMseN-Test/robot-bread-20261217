"""A tiny flour-dusted robot proudly presenting a leaning sourdough loaf.

Flat vector-style illustration drawn with the Python standard library only.
Writes a deterministic 1024x1024 PNG to /output/entry.png.
"""

import math
import os
import struct
import sys
import zlib

SIZE = 1024
SS = 2
W = SIZE * SS
H = SIZE * SS
px = bytearray(W * H * 3)


def C(hexs):
    return (int(hexs[1:3], 16), int(hexs[3:5], 16), int(hexs[5:7], 16))


def blend_row(y, x0, x1, col, alpha):
    if y < 0 or y >= H:
        return
    x0 = max(0, x0)
    x1 = min(W - 1, x1)
    if x1 < x0:
        return
    base = (y * W + x0) * 3
    if alpha >= 255:
        n = x1 - x0 + 1
        px[base:base + n * 3] = bytes(col) * n
        return
    inv = 255 - alpha
    r, g, b = col
    i = base
    for _ in range(x0, x1 + 1):
        px[i] = (r * alpha + px[i] * inv) // 255
        px[i + 1] = (g * alpha + px[i + 1] * inv) // 255
        px[i + 2] = (b * alpha + px[i + 2] * inv) // 255
        i += 3


def poly(points, col, alpha=255):
    pts = [(x * SS, y * SS) for x, y in points]
    ys = [p[1] for p in pts]
    y0 = max(0, int(math.floor(min(ys))))
    y1 = min(H - 1, int(math.ceil(max(ys))))
    n = len(pts)
    for y in range(y0, y1 + 1):
        yc = y + 0.5
        hits = []
        for i in range(n):
            xa, ya = pts[i]
            xb, yb = pts[(i + 1) % n]
            if (ya <= yc < yb) or (yb <= yc < ya):
                hits.append(xa + (yc - ya) * (xb - xa) / (yb - ya))
        hits.sort()
        for i in range(0, len(hits) - 1, 2):
            blend_row(y, int(math.ceil(hits[i])), int(math.floor(hits[i + 1])), col, alpha)


def ellipse(cx, cy, rx, ry, col, alpha=255, rot=0.0):
    pts = []
    cr, sr = math.cos(rot), math.sin(rot)
    for i in range(72):
        t = 2 * math.pi * i / 72
        ex, ey = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + ex * cr - ey * sr, cy + ex * sr + ey * cr))
    poly(pts, col, alpha)


def circle(cx, cy, r, col, alpha=255):
    ellipse(cx, cy, r, r, col, alpha)


def rrect(x, y, w, h, r, col, alpha=255):
    pts = []
    for cx, cy, a0 in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0),
                       (x + r, y + h - r, 90), (x + r, y + r, 180)):
        for i in range(13):
            a = math.radians(a0 + 90 * i / 12)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    poly(pts, col, alpha)


def capsule(xa, ya, xb, yb, r, col, alpha=255):
    ang = math.atan2(yb - ya, xb - xa)
    pts = []
    for cx, cy, start in ((xb, yb, ang - math.pi / 2), (xa, ya, ang + math.pi / 2)):
        for i in range(25):
            a = start + math.pi * i / 24
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    poly(pts, col, alpha)


def stroke(points, r, col, alpha=255):
    for (xa, ya), (xb, yb) in zip(points, points[1:]):
        capsule(xa, ya, xb, yb, r, col, alpha)
    for x, y in points:
        circle(x, y, r, col, alpha)


def arc(cx, cy, rx, ry, a0, a1, r, col, alpha=255):
    pts = []
    steps = 40
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    stroke(pts, r, col, alpha)


def bez(p0, p1, p2, p3, steps=40):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        pts.append((
            u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1],
        ))
    return pts


def sparkle(cx, cy, r, col):
    pts = [(cx, cy - r), (cx + r * 0.22, cy - r * 0.22), (cx + r, cy),
           (cx + r * 0.22, cy + r * 0.22), (cx, cy + r),
           (cx - r * 0.22, cy + r * 0.22), (cx - r, cy),
           (cx - r * 0.22, cy - r * 0.22)]
    poly(pts, col)


# ---------------------------------------------------------------- background
top, bot = C("#f9e7c8"), C("#f2c894")
for y in range(H):
    t = y / (H - 1)
    col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    blend_row(y, 0, W - 1, col, 255)

# soft kitchen arch + warm window glow, kept deliberately empty
arch = []
for i in range(49):
    a = math.pi + math.pi * i / 48
    arch.append((512 + 400 * math.cos(a), 470 + 400 * math.sin(a)))
arch += [(912, 850), (112, 850)]
poly(arch, C("#fff2d8"))

# counter
poly([(0, 842), (1024, 842), (1024, 1024), (0, 1024)], C("#a96a3f"))
poly([(0, 842), (1024, 842), (1024, 872), (0, 872)], C("#c98a52"))
for x in (140, 420, 700, 940):
    capsule(x, 910, x + 90, 910, 5, C("#96603a"), 160)

# contact shadow + a small flour spill on the counter
ellipse(470, 862, 330, 34, C("#8a552f"), 110)
ellipse(205, 852, 86, 16, C("#fff8ec"))
ellipse(178, 846, 44, 13, C("#ffffff"))
for x, y, r in ((120, 838, 7), (272, 840, 6), (838, 850, 8), (888, 842, 5)):
    circle(x, y, r, C("#fff8ec"))

INK = C("#274b52")
TEAL = C("#2e8b8b")
TEAL_D = C("#1f6f73")
CREAM = C("#fff6e6")
METAL = C("#dff3ef")
CORAL = C("#ff8a6b")

# --------------------------------------------------------------------- legs
# left leg planted, right leg bent on tiptoe: the counter-lean starts here
capsule(405, 760, 392, 838, 34, TEAL_D)
capsule(520, 760, 585, 812, 32, TEAL_D)
capsule(585, 812, 640, 842, 26, TEAL_D)
ellipse(388, 850, 62, 22, INK)          # planted shoe
ellipse(648, 850, 54, 20, INK, rot=-0.18)  # tiptoe shoe

# --------------------------------------------------------------------- body
# torso leaning left, away from the loaf it is balancing
body = [(350, 610), (560, 585), (600, 780), (330, 795)]
poly([(x + 10, y + 12) for x, y in body], C("#d9a06b"), 120)
poly(body, TEAL)
rrect(392, 638, 150, 108, 34, CREAM)
circle(467, 678, 24, CORAL)
sparkle(467, 678, 15, C("#ffd9a8"))
capsule(420, 724, 514, 724, 7, C("#e8c9a0"))
# flour smudges on the chest
ellipse(372, 640, 34, 16, C("#ffffff"), 215, rot=-0.5)
ellipse(548, 742, 40, 15, C("#ffffff"), 190, rot=0.4)
circle(530, 628, 13, C("#ffffff"), 200)

# far arm reaching up to the small end of the loaf
capsule(555, 635, 720, 535, 30, TEAL_D)
circle(730, 522, 34, METAL)

# --------------------------------------------------------------------- head
# ears / side knobs
circle(292, 462, 42, TEAL_D)
circle(292, 462, 20, CORAL)
circle(640, 438, 42, TEAL_D)
circle(640, 438, 20, CORAL)
# head shell, shifted left and tipped with pride
rrect(300, 322, 340, 268, 92, INK)
rrect(312, 334, 316, 244, 82, METAL)
# face screen
rrect(348, 378, 244, 168, 62, C("#173f47"))
# happy crescent eyes, looking up toward the loaf
arc(420, 462, 34, 30, math.radians(195), math.radians(345), 11, C("#ffe9a8"))
arc(528, 452, 34, 30, math.radians(195), math.radians(345), 11, C("#ffe9a8"))
# rosy cheeks + tiny satisfied smile
ellipse(392, 508, 26, 15, CORAL, 220)
ellipse(560, 498, 26, 15, CORAL, 220)
arc(478, 492, 30, 24, math.radians(25), math.radians(155), 8, C("#ffe9a8"))
# flour on forehead and cheek, over the shell edge
ellipse(372, 352, 52, 20, C("#ffffff"), 235, rot=-0.35)
ellipse(606, 540, 36, 16, C("#ffffff"), 220, rot=0.5)
circle(330, 420, 14, C("#ffffff"), 210)

# little chef hat, tipped the same way as the head, dusted with flour
poly([(352, 336), (540, 312), (552, 362), (364, 386)], C("#ffffff"))
poly([(352, 336), (540, 312), (544, 338), (356, 362)], C("#f3e3c8"))
for cx, cy, r in ((392, 306, 58), (462, 282, 70), (528, 300, 54)):
    circle(cx, cy, r, C("#ffffff"))
ellipse(462, 258, 46, 17, C("#fff8ec"))
circle(520, 268, 12, C("#f7ead2"))

# antenna peeking out beside the hat, ball glowing with pride
capsule(330, 345, 282, 272, 10, TEAL_D)
circle(276, 262, 24, CORAL)
circle(268, 254, 8, C("#ffd9c9"))

# --------------------------------------------------------------------- loaf
# One huge lopsided sourdough boule leaning hard to the right: a small
# round end near the robot's hands and a far end ballooning to twice its
# size. Two overlapping ellipses keep both ends blunt and bread-like,
# with a clear gap between the loaf outline and the robot's face.
LOAF_ROT = -0.62
# Polar outline of a leaning oval boule. The radius modulation makes the
# far (upper-right) side balloon while the near side sags smaller, so the
# loaf is lopsided in silhouette, not just tilted, with no flat ends.
_LCX, _LCY = 762.0, 346.0
_LRX, _LRY = 196.0, 168.0
_LROT = -0.46


def loaf_outline(scale=1.0, lift=0.0):
    pts = []
    cr, sr = math.cos(_LROT), math.sin(_LROT)
    for i in range(96):
        t = 2 * math.pi * i / 96
        # bulge toward the upper-right, sag toward the lower-left
        f = 1.0 + 0.17 * math.cos(t) - 0.12 * math.sin(t)
        ex = _LRX * math.cos(t) * f * scale
        ey = _LRY * math.sin(t) * f * scale
        pts.append((_LCX + ex * cr - ey * sr,
                    _LCY - lift + ex * sr + ey * cr))
    return pts


poly(loaf_outline(1.045), C("#8a4f22"))            # dark crust rim
poly(loaf_outline(1.0), C("#c97e35"))              # crust
poly(loaf_outline(0.97, -16), C("#a55f27"), 95)   # baked underside shade
poly(loaf_outline(0.90, 10), C("#e8a54e"))         # golden top light
poly(loaf_outline(0.72, 30), C("#f4bc6a"), 110)    # warm highlight

# one broad curved sourdough score across the big bulge, pale and clear,
# with a little raised ear along its upper edge
score = bez((684, 424), (752, 336), (822, 292), (868, 308), steps=44)
stroke(score, 15, C("#b96f2c"))
stroke([(x, y - 7) for x, y in score], 12, C("#ffe3ae"))
stroke([(x, y - 10) for x, y in score], 5, C("#fff3d2"))
# a dusting of flour over the crust: small, soft, irregular
for cx, cy, rx, ry in ((736, 408, 36, 13), (848, 340, 42, 15),
                       (790, 262, 32, 12), (688, 466, 26, 10)):
    ellipse(cx, cy, rx, ry, C("#fff6e2"), 115, rot=LOAF_ROT)

# near arm + gripper hand under the small end, in front of the loaf
capsule(430, 650, 628, 560, 32, TEAL)
circle(642, 548, 38, METAL)
for fx, fy in ((618, 516), (650, 510), (678, 524)):
    capsule(642, 548, fx, fy, 13, METAL)
circle(642, 548, 15, CORAL)
# far gripper fingers curling over the crust
for fx, fy in ((706, 490), (740, 500), (768, 522)):
    capsule(730, 522, fx, fy, 12, METAL)

# toasted speckles on the crust + a flour handprint on the apron
for x, y, r in ((706, 300, 6), (812, 410, 7), (884, 330, 6), (748, 452, 5)):
    circle(x, y, r, C("#a55f27"), 150)
circle(430, 688, 17, C("#ffffff"), 190)
for fx, fy in ((412, 664), (430, 656), (448, 664)):
    circle(fx, fy, 8, C("#ffffff"), 190)

# steam curls + pride sparkles, three only, nothing else competing
for sx, sy, s in ((770, 96, 1.0), (878, 128, 0.8)):
    pts = []
    for i in range(31):
        t = i / 30
        pts.append((sx + 26 * s * math.sin(t * math.pi * 1.6),
                    sy + 54 * s * (1 - t)))
    stroke(pts, 9, C("#ffffff"), 190)
sparkle(196, 240, 34, C("#ffb84d"))
sparkle(872, 430, 24, C("#ffb84d"))
sparkle(150, 470, 20, C("#ffcf87"))
# a few flour motes drifting off the robot
for x, y, r in ((250, 600, 8), (700, 620, 7), (640, 700, 6), (300, 700, 6)):
    circle(x, y, r, C("#ffffff"), 200)


# ------------------------------------------------------------------- output
def downsample():
    out = bytearray(SIZE * SIZE * 3)
    stride = W * 3
    for y in range(SIZE):
        r0 = (2 * y) * stride
        r1 = r0 + stride
        o = y * SIZE * 3
        for x in range(SIZE):
            i = r0 + x * 6
            j = r1 + x * 6
            out[o] = (px[i] + px[i + 3] + px[j] + px[j + 3] + 2) // 4
            out[o + 1] = (px[i + 1] + px[i + 4] + px[j + 1] + px[j + 4] + 2) // 4
            out[o + 2] = (px[i + 2] + px[i + 5] + px[j + 2] + px[j + 5] + 2) // 4
            o += 3
    return out


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


def write_png(path, rgb):
    raw = bytearray()
    row = SIZE * 3
    for y in range(SIZE):
        raw.append(0)
        raw += rgb[y * row:(y + 1) * row]
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    write_png(path, downsample())


if __name__ == "__main__":
    main()
