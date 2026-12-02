"""Dev-time drawing of 'Biscuit the flour-dusted kitten' (1024x1024), v2.
Drawn at 2048 and downscaled for smooth edges. Output: entry.png
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample
W = H = 1024 * S

img = Image.new("RGB", (W, H), (251, 243, 220))
d = ImageDraw.Draw(img, "RGBA")


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(top, bottom, y0=0, y1=None):
    y1 = H if y1 is None else y1
    for y in range(y0, y1, 4):
        c = lerp(top, bottom, (y - y0) / max(1, y1 - y0))
        d.rectangle([0, y, W, y + 4], fill=c)


def composite(layer):
    global img, d
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")


# ---------- background: warm morning kitchen ----------
vgrad((253, 244, 219), (243, 214, 164))
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([-260 * S, -260 * S, 900 * S, 620 * S], fill=(255, 250, 225, 150))
glow = glow.filter(ImageFilter.GaussianBlur(180 * S))
composite(glow)
beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(beam)
bd.polygon([(180 * S, 0), (420 * S, 0), (1024 * S, 700 * S), (1024 * S, 940 * S)],
           fill=(255, 246, 205, 55))
beam = beam.filter(ImageFilter.GaussianBlur(60 * S))
composite(beam)
# faint wall seams (very subtle)
for x in range(0, W, 128 * S):
    d.line([(x, 0), (x, 700 * S)], fill=(214, 178, 120, 22), width=2 * S)

# ---------- counter: warm honey wood ----------
for y in range(700 * S, H, 4):
    t = (y - 700 * S) / (H - 700 * S)
    c = lerp((222, 172, 100), (186, 130, 62), t)
    d.rectangle([0, y, W, y + 4], fill=c)
for y in (790 * S, 900 * S):
    d.line([(0, y), (W, y)], fill=(150, 100, 45, 90), width=3 * S)
random.seed(7)
for _ in range(26):
    y0 = random.randint(710, 1010) * S
    x0 = random.randint(0, 900) * S
    ln = random.randint(80, 260) * S
    d.line([(x0, y0), (x0 + ln, y0 + random.randint(-4, 4) * S)],
           fill=(160, 108, 50, 55), width=2 * S)

# soft shadow under bowl
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(sh)
sd.ellipse([250 * S, 880 * S, 790 * S, 975 * S], fill=(90, 55, 20, 110))
sh = sh.filter(ImageFilter.GaussianBlur(28 * S))
composite(sh)

CREAM = (250, 236, 205)
CREAM_D = (232, 204, 158)
CREAM_L = (255, 248, 228)
CREAM_EAR = (240, 218, 178)
ORANGE = (214, 150, 80)
BOWL = (238, 228, 205)
BOWL_D = (206, 190, 158)
SAGE = (150, 168, 132)

# ---------- flour pile (left of bowl) ----------
d.ellipse([110 * S, 810 * S, 290 * S, 890 * S], fill=(255, 255, 252))
d.ellipse([140 * S, 780 * S, 270 * S, 840 * S], fill=(255, 255, 252))
d.ellipse([175 * S, 758 * S, 240 * S, 810 * S], fill=(255, 255, 255))
for _ in range(40):
    x = random.randint(100, 300) * S
    y = random.randint(770, 895) * S
    r = random.randint(2, 6) * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 220))

# ---------- wooden spoon (right, leaning) ----------
sp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
spd = ImageDraw.Draw(sp)
spd.line([(700 * S, 880 * S), (880 * S, 540 * S)], fill=(168, 113, 59, 255), width=26 * S)
spd.line([(700 * S, 880 * S), (880 * S, 540 * S)], fill=(196, 140, 82, 255), width=16 * S)
spd.ellipse([838 * S, 470 * S, 930 * S, 580 * S], fill=(168, 113, 59, 255))
spd.ellipse([852 * S, 488 * S, 916 * S, 562 * S], fill=(196, 140, 82, 255))
sp = sp.filter(ImageFilter.GaussianBlur(1 * S))
composite(sp)

# ---------- bowl body (flat top at rim level, rounded bottom) ----------
# body: pieslice of tall ellipse, centre y=696 -> top edge y=696, bottom 1076
d.pieslice([228 * S, 316 * S, 796 * S, 1076 * S], 0, 180, fill=BOWL)
# sage stripe band just under the rim
d.pieslice([228 * S, 316 * S, 796 * S, 1076 * S], 0, 180, fill=SAGE)
d.pieslice([228 * S, 360 * S, 796 * S, 1120 * S], 0, 180, fill=BOWL)
# body shading at bottom
shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shd = ImageDraw.Draw(shade)
shd.pieslice([228 * S, 316 * S, 796 * S, 1076 * S], 0, 180, fill=(120, 85, 50, 60))
shade = shade.filter(ImageFilter.GaussianBlur(30 * S))
composite(shade)
# rim outer
d.ellipse([222 * S, 600 * S, 802 * S, 716 * S], fill=BOWL_D)
# bowl interior (dark warm, kitten sits in it)
d.ellipse([252 * S, 612 * S, 772 * S, 704 * S], fill=(122, 78, 44))
d.ellipse([268 * S, 620 * S, 756 * S, 696 * S], fill=(146, 96, 54))

# ---------- kitten body (rising out of bowl, fills interior; hidden below rim) ----------
d.ellipse([380 * S, 570 * S, 644 * S, 700 * S], fill=CREAM)
for cx in (430, 482, 534, 586):
    d.ellipse([(cx - 34) * S, 612 * S, (cx + 34) * S, 662 * S], fill=CREAM_L)

# ---------- head ----------
# ears: tall, clearly poking above the head, slightly darker than bg so they read
def ear(cx, cy, flip):
    pts = [((cx - 66) * S, (cy + 55) * S), ((cx + 66) * S, (cy + 55) * S),
           ((cx + (22 if flip else -22)) * S, (cy - 95) * S)]
    d.polygon(pts, fill=CREAM_EAR)
    d.line(pts + [pts[0]], fill=CREAM_D, width=4 * S, joint="curve")
    inner = [((cx - 38) * S, (cy + 40) * S), ((cx + 38) * S, (cy + 40) * S),
             ((cx + (12 if flip else -12)) * S, (cy - 58) * S)]
    d.polygon(inner, fill=(244, 178, 168))
    # small flour dab ON the ear tip (not a ball floating above it)
    d.ellipse([((cx - 6)) * S, (cy - 93) * S, ((cx + 6)) * S, (cy - 81) * S],
              fill=(255, 255, 255, 230))
    d.ellipse([((cx - 10)) * S, (cy - 84) * S, ((cx - 4)) * S, (cy - 78) * S],
              fill=(255, 255, 255, 200))

ear(398, 335, False)
ear(626, 335, True)
# head tuft
d.polygon([(492 * S, 338 * S), (532 * S, 338 * S), (512 * S, 306 * S)], fill=CREAM)
# head
d.ellipse([340 * S, 320 * S, 684 * S, 640 * S], fill=CREAM)
# forehead tabby stripes: short, soft, low contrast
for i, dx in enumerate((-54, 0, 54)):
    d.arc([(512 + dx - 24) * S, 348 * S, (512 + dx + 24) * S, 420 * S],
          200, 340, fill=(228, 175, 110), width=5 * S)

# blush (soft)
for cx in (408, 616):
    bl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bld = ImageDraw.Draw(bl)
    bld.ellipse([(cx - 32) * S, 556 * S, (cx + 32) * S, 592 * S], fill=(244, 160, 150, 100))
    bl = bl.filter(ImageFilter.GaussianBlur(10 * S))
    composite(bl)

# ---------- eyes: huge amber, looking up ----------
def eye(cx, cy):
    d.ellipse([(cx - 46) * S, (cy - 50) * S, (cx + 46) * S, (cy + 50) * S], fill=(90, 55, 25))
    d.ellipse([(cx - 40) * S, (cy - 44) * S, (cx + 40) * S, (cy + 44) * S], fill=(232, 158, 32))
    d.ellipse([(cx - 28) * S, (cy - 32) * S, (cx + 28) * S, (cy + 32) * S], fill=(245, 192, 74))
    d.ellipse([(cx - 13) * S, (cy - 30) * S, (cx + 13) * S, (cy + 18) * S], fill=(30, 18, 8))
    d.ellipse([(cx - 24) * S, (cy - 36) * S, (cx - 4) * S, (cy - 16) * S], fill=(255, 255, 255))
    d.ellipse([(cx + 12) * S, (cy + 18) * S, (cx + 24) * S, (cy + 30) * S], fill=(255, 255, 255, 200))

eye(448, 478)
eye(576, 478)
d.arc([(448 - 48) * S, (478 - 58) * S, (448 + 48) * S, (478 + 30) * S], 200, 340,
      fill=(150, 100, 55), width=4 * S)
d.arc([(576 - 48) * S, (478 - 58) * S, (576 + 48) * S, (478 + 30) * S], 200, 340,
      fill=(150, 100, 55), width=4 * S)

# ---------- nose, mouth, whiskers ----------
d.polygon([(492 * S, 548 * S), (532 * S, 548 * S), (512 * S, 576 * S)], fill=(232, 130, 140))
d.ellipse([492 * S, 544 * S, 532 * S, 562 * S], fill=(232, 130, 140))
for (fx, fy, fr) in [(500, 552, 5), (516, 550, 6), (508, 562, 4), (522, 560, 4)]:
    d.ellipse([(fx - fr) * S, (fy - fr) * S, (fx + fr) * S, (fy + fr) * S],
              fill=(255, 255, 255, 235))
d.arc([492 * S, 572 * S, 512 * S, 598 * S], 0, 180, fill=(150, 100, 55), width=4 * S)
d.arc([512 * S, 572 * S, 532 * S, 598 * S], 0, 180, fill=(150, 100, 55), width=4 * S)
for side in (-1, 1):
    for (y0, y1) in ((530, 515), (555, 550), (578, 588)):
        x0 = 512 + side * 62
        x1 = 512 + side * 148
        d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=(255, 255, 255, 230), width=3 * S)
        d.ellipse([(x1 - 5) * S, (y1 - 5) * S, (x1 + 5) * S, (y1 + 5) * S],
                  fill=(255, 255, 255, 200))
random.seed(11)
for _ in range(26):
    x = random.randint(380, 644) * S
    y = random.randint(350, 570) * S
    r = random.randint(2, 5) * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 200))

# ---------- front rim lip over body, then paw on rim ----------
d.pieslice([222 * S, 600 * S, 802 * S, 716 * S], 0, 180, fill=BOWL)
d.pieslice([252 * S, 612 * S, 772 * S, 704 * S], 0, 180, fill=(146, 96, 54))
d.arc([222 * S, 600 * S, 802 * S, 716 * S], 0, 180, fill=(255, 250, 235), width=5 * S)

# (no tail: a draped tail read as a pipe in v2; the paw + spoon carry the scene)

# paw resting on the rim (right side, on the front edge)
paw = Image.new("RGBA", (W, H), (0, 0, 0, 0))
pd = ImageDraw.Draw(paw)
pd.ellipse([628 * S, 648 * S, 732 * S, 716 * S], fill=CREAM)
pd.ellipse([642 * S, 654 * S, 718 * S, 696 * S], fill=CREAM_L)
paw = paw.filter(ImageFilter.GaussianBlur(1 * S))
composite(paw)
for tx in (660, 680, 700):
    d.line([(tx * S, 660 * S), (tx * S, 684 * S)], fill=(190, 150, 105), width=3 * S)
for (fx, fy, fr) in [(652, 664, 4), (692, 660, 5), (672, 672, 4)]:
    d.ellipse([(fx - fr) * S, (fy - fr) * S, (fx + fr) * S, (fy + fr) * S],
              fill=(255, 255, 255, 230))

# ---------- warm light + dust motes + vignette ----------
warm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
wd = ImageDraw.Draw(warm)
wd.ellipse([-200 * S, -200 * S, 700 * S, 500 * S], fill=(255, 230, 170, 60))
warm = warm.filter(ImageFilter.GaussianBlur(120 * S))
composite(warm)
random.seed(21)
for _ in range(22):
    x = random.randint(60, 960) * S
    y = random.randint(60, 640) * S
    r = random.randint(1, 2) * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220, 110))
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.ellipse([-140 * S, -140 * S, W + 140 * S, H + 140 * S], outline=(120, 70, 20, 70), width=140 * S)
vig = vig.filter(ImageFilter.GaussianBlur(60 * S))
composite(vig)

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("/home/hatch/workspace/makefun-kitten-picture-entry/entry.png", optimize=True)
print("saved", out.size)
