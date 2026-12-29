import os, struct, zlib, math, random

W = H = 1024
px = bytearray(W * H * 3)

def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    # Row-slice fill: same pixels as per-pixel set_px, far fewer calls, so
    # a slow grader still finishes well inside its time cap.
    x0, x1 = max(0, x0), min(W, x1)
    if x1 <= x0:
        return
    row = bytes(c) * (x1 - x0)
    for y in range(max(0, y0), min(H, y1)):
        i = (y * W + x0) * 3
        px[i:i + len(row)] = row

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        if not 0 <= y < H:
            continue
        half = int(rx * math.sqrt(max(0.0, 1 - ((y - cy) / ry) ** 2)))
        # Widen/narrow to the exact span the per-pixel test would paint.
        while half > 0 and ((half) / rx) ** 2 + ((y - cy) / ry) ** 2 > 1:
            half -= 1
        while ((half + 1) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
            half += 1
        rect(cx - half, y, cx + half + 1, y + 1, c)

def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)

def line(x0, y0, x1, y1, c, w=3):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        x = round(x0 + (x1 - x0) * i / steps)
        y = round(y0 + (y1 - y0) * i / steps)
        for dy in range(-w // 2, w // 2 + 1):
            for dx in range(-w // 2, w // 2 + 1):
                set_px(x + dx, y + dy, c)

def tri(p1, p2, p3, c):
    minx = min(p1[0], p2[0], p3[0]); maxx = max(p1[0], p2[0], p3[0])
    miny = min(p1[1], p2[1], p3[1]); maxy = max(p1[1], p2[1], p3[1])
    def sign(a, b, p):
        return (p[0] - b[0]) * (a[1] - b[1]) - (a[0] - b[0]) * (p[1] - b[1])
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            d1 = sign(p1, p2, (x, y)); d2 = sign(p2, p3, (x, y)); d3 = sign(p3, p1, (x, y))
            if not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0)):
                set_px(x, y, c)

random.seed(7)
# wall and floor
rect(0, 0, W, 720, (238, 226, 205))
rect(0, 720, W, H, (176, 132, 92))
for x in range(0, W, 128):
    line(x, 720, x - 60, H, (150, 108, 72), 3)
rect(0, 712, W, 724, (210, 192, 165))
# picture frame, slightly crooked
rect(120, 90, 330, 260, (120, 84, 55))
rect(140, 110, 310, 240, (196, 220, 228))
circle(255, 155, 30, (250, 205, 90))
tri((140, 240), (215, 160), (290, 240), (110, 160, 120))

# rug under the sofa, for depth (and one more place the fur ended up)
ellipse(430, 872, 360, 62, (150, 84, 74))
ellipse(430, 868, 330, 52, (168, 98, 84))
ellipse(430, 866, 280, 40, (150, 84, 74))

# sofa body
SOFA = (38, 128, 128); DARK = (28, 100, 102); LIGHT = (62, 152, 150)
rect(90, 430, 700, 760, DARK)                 # back
rect(90, 430, 700, 470, LIGHT)
rect(70, 540, 170, 800, SOFA)                 # left arm
rect(620, 540, 720, 800, SOFA)                # right arm
ellipse(120, 545, 52, 26, LIGHT); ellipse(670, 545, 52, 26, LIGHT)
rect(170, 620, 395, 760, LIGHT)               # left seat cushion
rect(400, 620, 620, 760, (52, 140, 138))      # right seat cushion
rect(180, 470, 390, 625, SOFA)                # back cushions
rect(400, 470, 610, 625, (44, 136, 134))
for x in (395,):
    line(x, 470, x, 760, DARK, 5)
line(170, 622, 620, 622, DARK, 5)
rect(110, 800, 150, 850, (90, 60, 40)); rect(640, 800, 680, 850, (90, 60, 40))

# THE EVIDENCE: cat-shaped dent in right cushion
ellipse(505, 690, 105, 48, (30, 104, 104))
ellipse(505, 684, 92, 40, (36, 116, 114))
circle(430, 655, 34, (30, 104, 104))          # head dent
tri((408, 632), (414, 606), (432, 626), (30, 104, 104))  # ear dents
tri((438, 626), (456, 606), (460, 634), (30, 104, 104))
# claw scratches on left arm and cushion
for i in range(4):
    line(92 + i * 16, 575, 78 + i * 16, 665, (225, 240, 235), 5)
    line(215 + i * 15, 505, 200 + i * 15, 585, (215, 235, 228), 4)
# stuffing escaping
for cx, cy in [(120, 640), (255, 560), (610, 600)]:
    for _ in range(14):
        circle(cx + random.randint(-22, 22), cy + random.randint(-14, 14), random.randint(4, 9), (245, 242, 230))
# orange fur everywhere on sofa
FUR = (240, 150, 60)
for _ in range(260):
    x = random.randint(180, 610); y = random.randint(480, 745)
    line(x, y, x + random.randint(-9, 9), y + random.randint(2, 7), FUR, 2)
# paw prints across seat
for cx, cy in [(250, 700), (330, 672), (420, 706), (520, 668)]:
    ellipse(cx, cy, 15, 11, (24, 88, 90))
    for dx in (-16, -6, 5, 15):
        ellipse(cx + dx, cy - 16, 5, 7, (24, 88, 90))
# toppled cushion on floor
for y in range(815, 905):
    for x in range(300, 520):
        if ((x - 410) / 112) ** 2 + ((y - 860) / 46) ** 2 <= 1:
            set_px(x, y, (214, 120, 90))
ellipse(410, 852, 88, 32, (228, 140, 105))
for i in range(4):
    line(360 + i * 22, 832, 348 + i * 22, 878, (250, 225, 205), 4)
for _ in range(60):
    x = random.randint(320, 500); y = random.randint(825, 895)
    line(x, y, x + random.randint(-8, 8), y + 5, FUR, 2)

# a trail of dusty paw prints leads from the sofa straight to the suspect
for cx, cy in [(560, 905), (640, 928), (720, 905), (792, 922)]:
    ellipse(cx, cy, 13, 9, (140, 100, 66))
    for dx in (-13, -4, 5, 13):
        ellipse(cx + dx, cy - 13, 4, 6, (140, 100, 66))

# THE CAT: sitting beside sofa, halo of innocence
CAT = (242, 152, 58); CREAM = (252, 230, 200); STRIPE = (205, 110, 38)
ellipse(855, 845, 95, 26, (150, 108, 72))     # shadow
# tail curled around, tip twitching up
for t in range(0, 180, 4):
    a = math.radians(t)
    circle(int(855 + 108 * math.cos(a)), int(838 - 30 * math.sin(a)), 17, CAT)
circle(962, 800, 19, CAT); circle(966, 772, 16, CREAM)
ellipse(855, 735, 88, 118, CAT)               # body
ellipse(855, 765, 52, 82, CREAM)              # belly
for i, y in enumerate(range(660, 830, 34)):   # stripes
    line(782, y, 812, y + 10, STRIPE, 7)
    line(928, y, 898, y + 10, STRIPE, 7)
ellipse(812, 848, 34, 16, CAT); ellipse(898, 848, 34, 16, CAT)  # feet
for cx in (812, 898):
    for dx in (-14, 0, 14):
        line(cx + dx, 838, cx + dx, 856, STRIPE, 3)
# head
tri((792, 560), (782, 468), (848, 528), CAT)  # ears
tri((918, 560), (928, 468), (862, 528), CAT)
tri((800, 545), (795, 492), (832, 528), (250, 190, 180))
tri((910, 545), (915, 492), (878, 528), (250, 190, 180))
circle(855, 580, 82, CAT)
ellipse(855, 622, 46, 34, CREAM)              # muzzle
for dx in (-30, 0, 30):
    line(855 + dx, 505, 855 + dx, 532, STRIPE, 6)
# huge innocent eyes looking up and away from the sofa
for cx in (822, 888):
    ellipse(cx, 572, 21, 27, (255, 255, 255))
    ellipse(cx + 7, 560, 12, 17, (40, 90, 60))
    ellipse(cx + 7, 560, 6, 12, (15, 15, 15))
    circle(cx + 3, 551, 5, (255, 255, 255))
    circle(cx + 11, 568, 3, (255, 255, 255))
# raised brows, tiny mouth: "who, me?"
line(800, 532, 842, 524, STRIPE, 5)
line(868, 524, 910, 532, STRIPE, 5)
tri((847, 606), (863, 606), (855, 616), (235, 120, 130))
line(855, 616, 855, 624, (120, 70, 50), 3)
for s in (-1, 1):
    for dy in (-8, 0, 8):
        line(855 + s * 30, 612 + dy, 855 + s * 105, 604 + dy * 2, (250, 250, 250), 3)
# one stray tuft of sofa stuffing stuck to its head
for _ in range(10):
    circle(905 + random.randint(-14, 14), 512 + random.randint(-8, 8), random.randint(4, 8), (245, 242, 230))
# halo
for t in range(0, 360, 2):
    a = math.radians(t)
    circle(int(855 + 58 * math.cos(a)), int(452 + 15 * math.sin(a)), 5, (252, 214, 92))

def chunk(tag, data):
    c = struct.pack('>I', len(data)) + tag + data
    return c + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)

raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9))
       + chunk(b'IEND', b''))
# The grader mounts a writable /output; MAKEFUN_OUTPUT_DIR lets the same
# program be rehearsed locally against a scratch directory.
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.png'), 'wb') as f:
    f.write(png)
