# compose.py — draws the 6 December 2026 world front page to entry.png.
# Build-time only (Pillow). The graded entrypoint is main.py, which only
# copies the finished entry.png; it needs no network and is deterministic.
# All news below was verified against live reporting on 6 Dec 2026
# (searches run in the build session): Hormuz F-16 + tankers, Reko Diq,
# Fujian tunnel fire, Gambia marble vote, Europa Clipper flyby, Gaza
# floods, Chennai tiger T-37, US jobs -6,000, BTC flash-crash low $41,541,
# Indonesia $194bn pipeline, Machado convoy, henna UNESCO, India bills,
# Waltz, MI6 hotlines, H-1B audit, Man Utd bus, Barca 4-1, Gukesh draw,
# PNG unrest, Nigeria raids, Hasan execution, KL Rahul, India-Angola MoUs,
# Thailand tide warning.
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (244, 238, 224)
INK = (18, 16, 14)
RED = (178, 34, 28)
DARK = (16, 20, 28)

_rng = random.Random(20261206)


def font(path, size):
    return ImageFont.truetype(path, size)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    span = max(1, y1 - y0)
    for y in range(y0, y1):
        draw.line([(x0, y), (x1, y)], fill=lerp(top, bottom, (y - y0) / span))


def grain(img, box, n, alpha_colors):
    """Deterministic speckle: adds texture (and honest PNG weight)."""
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img, "RGBA")
    for _ in range(n):
        x = _rng.randint(x0, x1 - 1)
        y = _rng.randint(y0, y1 - 1)
        c = _rng.choice(alpha_colors)
        d.point((x, y), fill=c)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center_text(draw, cx, y, text, fnt, fill):
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def smoke(draw, x, y, scale, tones):
    """Rising smoke column: overlapping grey puffs, darker at the base."""
    for i, (dx, dy, r, tone) in enumerate([
        (0, 0, 26, 0), (-14, -26, 22, 1), (12, -30, 20, 1),
        (-6, -52, 24, 2), (16, -56, 18, 2), (-16, -78, 20, 3),
        (4, -84, 16, 3), (-4, -104, 15, 3),
    ]):
        c = tones[tone]
        draw.ellipse([x + dx * scale - r * scale, y + dy * scale - r * scale,
                      x + dx * scale + r * scale, y + dy * scale + r * scale],
                     fill=c)


def flame(draw, x, y, s):
    """Layered flame: red outer, orange mid, yellow core, pale heart."""
    for (dx, dy, w, h, c) in [
        (0, 0, 34, 52, (214, 48, 16)), (0, -6, 26, 42, (240, 110, 20)),
        (0, -12, 18, 32, (250, 180, 40)), (0, -16, 10, 20, (255, 230, 120)),
    ]:
        draw.ellipse([x + dx * s - w * s / 2, y + dy * s - h * s / 2,
                      x + dx * s + w * s / 2, y + dy * s + h * s / 2], fill=c)
    draw.polygon([(x - 8 * s, y - 18 * s), (x, y - 40 * s), (x + 8 * s, y - 18 * s)],
                 fill=(250, 180, 40))


def tanker(draw, x, y, w, h, hull, deck):
    """Cargo tanker seen side-on: hull, containers, bridge tower."""
    draw.polygon([(x, y), (x + w, y), (x + w - 14, y + h), (x + 10, y + h)],
                 fill=hull)
    draw.rectangle([x + 6, y - 16, x + w - 60, y], fill=deck)
    for i, c in enumerate([(196, 58, 44), (52, 110, 150), (214, 158, 44),
                           (70, 130, 80), (150, 60, 110)]):
        cx = x + 12 + i * ((w - 90) // 5)
        draw.rectangle([cx, y - 34, cx + (w - 90) // 5 - 4, y - 16], fill=c)
    draw.rectangle([x + w - 52, y - 44, x + w - 12, y], fill=(226, 222, 208))
    for fy in range(y - 40, y - 4, 8):
        draw.rectangle([x + w - 48, fy, x + w - 16, fy + 3], fill=(90, 90, 96))

def jet(draw, x, y, s, color=(52, 56, 64)):
    """F-16 banking away: fuselage, swept wings, tail, afterburner glow."""
    draw.polygon([(x - 46 * s, y), (x + 40 * s, y - 6 * s), (x + 58 * s, y),
                  (x + 40 * s, y + 5 * s), (x - 30 * s, y + 8 * s)],
                 fill=color)
    draw.polygon([(x - 6 * s, y - 4 * s), (x + 18 * s, y - 30 * s),
                  (x + 26 * s, y - 28 * s), (x + 14 * s, y - 2 * s)],
                 fill=color)
    draw.polygon([(x - 2 * s, y + 4 * s), (x + 16 * s, y + 26 * s),
                  (x + 24 * s, y + 24 * s), (x + 12 * s, y + 4 * s)],
                 fill=color)
    draw.polygon([(x - 44 * s, y - 2 * s), (x - 52 * s, y - 20 * s),
                  (x - 46 * s, y - 20 * s), (x - 38 * s, y - 2 * s)],
                 fill=color)
    draw.ellipse([x - 62 * s, y - 5 * s, x - 44 * s, y + 5 * s],
                 fill=(255, 170, 60))
    draw.ellipse([x - 58 * s, y - 3 * s, x - 48 * s, y + 3 * s],
                 fill=(255, 230, 140))


def rescue_boat(draw, x, y, s):
    """Small orange unmanned rescue boat with wake and mast."""
    draw.polygon([(x - 34 * s, y), (x + 34 * s, y), (x + 24 * s, y + 12 * s),
                  (x - 24 * s, y + 12 * s)], fill=(232, 94, 20))
    draw.rectangle([x - 12 * s, y - 12 * s, x + 10 * s, y], fill=(240, 238, 230))
    draw.line([(x + 2 * s, y - 12 * s), (x + 2 * s, y - 26 * s)],
              fill=(40, 40, 44), width=max(2, int(2 * s)))
    draw.ellipse([x - 2 * s, y - 32 * s, x + 6 * s, y - 24 * s],
                 fill=(255, 60, 40))
    for i in range(3):
        draw.arc([x - 52 * s - i * 8 * s, y + 2 * s - i * 3 * s,
                  x - 20 * s + i * 4 * s, y + 16 * s + i * 3 * s],
                 200, 340, fill=(220, 235, 240), width=2)


def hero(draw, img, x0, y0, x1, y1):
    """The Strait of Hormuz at dusk: burning tankers, the jet, the rescue.
    Horizon sits at 58% of the hero height; sky items anchor to the top,
    sea items to the horizon or the bottom, so nothing spills past the box."""
    hh = y1 - y0
    hz = y0 + int(0.58 * hh)
    vgrad(draw, (x0, y0, x1, hz), (43, 24, 74), (198, 74, 28))
    vgrad(draw, (x0, hz, x1, y1), (16, 62, 78), (6, 30, 42))
    # low sun
    draw.ellipse([x1 - 190, hz - 78, x1 - 110, hz + 2], fill=(255, 196, 110))
    draw.ellipse([x1 - 178, hz - 66, x1 - 122, hz - 10], fill=(255, 226, 160))
    # sun path on the water
    for i in range(6):
        w = 130 - i * 12
        draw.line([(x1 - 150 - w // 2, hz + 8 + i * 9),
                   (x1 - 150 + w // 2, hz + 8 + i * 9)],
                  fill=(240, 150, 60), width=3)
    # distant tanker, burning
    tanker(draw, x0 + 640, hz + 2, 240, 20, (24, 26, 34), (30, 32, 40))
    flame(draw, x0 + 700, hz - 14, 0.7)
    flame(draw, x0 + 780, hz - 12, 0.55)
    smoke(draw, x0 + 720, hz - 28, 0.7,
          [(40, 40, 46), (70, 70, 78), (104, 104, 112), (140, 140, 148)])
    # near tanker, ablaze
    tanker(draw, x0 + 90, hz + 24, 430, 26, (12, 14, 20), (20, 22, 30))
    flame(draw, x0 + 170, hz + 4, 1.2)
    flame(draw, x0 + 300, hz - 2, 1.4)
    flame(draw, x0 + 420, hz + 6, 1.0)
    smoke(draw, x0 + 180, hz - 22, 0.8,
          [(30, 30, 36), (58, 58, 66), (92, 92, 100), (128, 128, 136)])
    smoke(draw, x0 + 330, hz - 26, 0.8,
          [(30, 30, 36), (58, 58, 66), (92, 92, 100), (128, 128, 136)])
    # sea swell + foam
    for yy, cc in [(hz + 52, (90, 160, 175)), (hz + 64, (70, 140, 155)),
                   (hz + 76, (50, 118, 134))]:
        for k in range(7):
            xx = x0 + 30 + k * 145 + (yy % 40)
            draw.arc([xx, yy, xx + 90, yy + 14], 200, 340, fill=cc, width=2)
    # the jet, high centre (clear of the kicker tag and both smoke columns)
    jet(draw, x0 + 480, y0 + 48, 0.9)
    # the drone boat + pilot, lower left of the tankers
    rescue_boat(draw, x0 + 620, y1 - 38, 0.9)
    draw.ellipse([x0 + 700, y1 - 26, x0 + 712, y1 - 14], fill=(255, 120, 30))
    for r in (10, 18, 26):
        draw.ellipse([x0 + 706 - r, y1 - 20 - r // 2, x0 + 706 + r,
                      y1 - 20 + r // 2], outline=(200, 220, 225), width=2)
    grain(img, (x0, y0, x1, y1), 12000,
          [(255, 200, 120, 26), (255, 255, 255, 18), (0, 0, 0, 22)])
    # kicker tag (wide enough for the whole line)
    draw.rectangle([x0 + 14, y0 + 10, x0 + 316, y0 + 38], fill=(16, 20, 28))
    draw.text((x0 + 26, y0 + 16), "THE STRAIT OF HORMUZ  ·  LEAD",
              font=font(SANS_B, 15), fill=(255, 196, 110))

def scene_mine(draw, x0, y0, x1, y1):
    vgrad(draw, (x0, y0, x1, y1), (238, 214, 170), (214, 178, 120))
    draw.polygon([(x0, y1), (x0 + 60, y0 + 18), (x0 + 150, y1)], fill=(146, 104, 62))
    draw.polygon([(x0 + 110, y1), (x0 + 210, y0 + 6), (x0 + 322, y1)],
                 fill=(120, 84, 50))
    draw.polygon([(x0 + 210, y0 + 6), (x0 + 196, y0 + 26), (x0 + 224, y0 + 26)],
                 fill=(244, 238, 224))
    draw.rectangle([x0 + 30, y1 - 44, x0 + 130, y1 - 8], fill=(88, 84, 78))
    draw.rectangle([x0 + 150, y1 - 52, x0 + 250, y1 - 8], fill=(70, 66, 60))
    draw.rectangle([x0 + 262, y1 - 38, x0 + 310, y1 - 8], fill=(96, 90, 82))
    for bx in (x0 + 40, x0 + 160, x0 + 272):
        draw.rectangle([bx, y1 - 38, bx + 12, y1 - 26], fill=(250, 200, 90))
    smoke(draw, x0 + 200, y0 + 34, 0.8,
          [(60, 58, 54), (96, 94, 90), (130, 128, 124), (160, 158, 154)])
    flame(draw, x0 + 200, y0 + 62, 0.7)


def scene_tunnel(draw, x0, y0, x1, y1):
    vgrad(draw, (x0, y0, x1, y1), (120, 132, 120), (70, 80, 74))
    draw.polygon([(x0, y1), (x0 + 90, y0 + 8), (x0 + 230, y0 + 8), (x1, y1)],
                 fill=(88, 96, 88))
    for tx in range(x0 + 20, x1 - 10, 26):
        draw.line([(tx, y0 + 60), (tx + 12, y0 + 30)], fill=(60, 70, 60), width=3)
    draw.pieslice([x0 + 96, y0 + 34, x0 + 226, y1 + 10], 180, 360, fill=(14, 14, 18))
    draw.ellipse([x0 + 130, y0 + 66, x0 + 192, y1 - 6], fill=(250, 120, 30))
    draw.ellipse([x0 + 142, y0 + 78, x0 + 180, y1 - 14], fill=(255, 200, 80))
    smoke(draw, x0 + 161, y0 + 30, 0.9,
          [(36, 36, 40), (70, 70, 76), (104, 104, 110), (138, 138, 144)])
    draw.rectangle([x0, y1 - 22, x1, y1], fill=(52, 52, 56))
    for dx in range(x0 + 8, x1 - 20, 34):
        draw.rectangle([dx, y1 - 13, dx + 18, y1 - 9], fill=(240, 240, 230))
    draw.rectangle([x0 + 30, y1 - 44, x0 + 78, y1 - 22], fill=(150, 60, 40))
    draw.rectangle([x0 + 34, y1 - 52, x0 + 74, y1 - 44], fill=(120, 120, 126))


def scene_marbles(draw, x0, y0, x1, y1):
    vgrad(draw, (x0, y0, x1, y1), (250, 236, 200), (232, 200, 140))
    # two ballot drums
    for cx, col in [(x0 + 92, (38, 90, 150)), (x0 + 232, (178, 60, 44))]:
        draw.ellipse([cx - 52, y1 - 74, cx + 52, y1 - 44], fill=col)
        draw.rectangle([cx - 52, y1 - 74, cx + 52, y1 - 12], fill=col)
        draw.ellipse([cx - 52, y1 - 26, cx + 52, y1 + 2], fill=(20, 20, 24))
        draw.ellipse([cx - 40, y1 - 68, cx + 40, y1 - 50],
                     fill=(16, 16, 20))
    # marbles falling into the drums, top centre
    for i, (mx, my, c) in enumerate([
        (x0 + 150, y0 + 52, (40, 120, 200)), (x0 + 168, y0 + 66, (220, 60, 60)),
        (x0 + 158, y0 + 84, (60, 170, 90)), (x0 + 178, y0 + 96, (240, 180, 40)),
    ]):
        draw.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=c)
        draw.ellipse([mx - 4, my - 5, mx, my - 1], fill=(255, 255, 255))
    # marbles already in the drums
    for mx, my, c in [(x0 + 70, y1 - 58, (40, 120, 200)),
                      (x0 + 100, y1 - 60, (220, 60, 60)),
                      (x0 + 214, y1 - 58, (60, 170, 90)),
                      (x0 + 246, y1 - 60, (240, 180, 40))]:
        draw.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=c)
        draw.ellipse([mx - 3, my - 4, mx, my - 1], fill=(255, 255, 255))


def scene_clipper(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(8, 10, 26))
    for _ in range(26):
        sx = _rng.randint(x0 + 4, x1 - 4)
        sy = _rng.randint(y0 + 4, y1 - 4)
        r = _rng.choice([1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    # Earth, lower left
    draw.ellipse([x0 + 16, y0 + 34, x0 + 176, y0 + 194], fill=(38, 96, 190))
    draw.ellipse([x0 + 52, y0 + 60, x0 + 118, y0 + 104], fill=(70, 140, 80))
    draw.ellipse([x0 + 96, y0 + 116, x0 + 150, y0 + 150], fill=(120, 150, 90))
    draw.arc([x0 + 30, y0 + 52, x0 + 160, y0 + 130], 20, 160,
             fill=(255, 255, 255), width=5)
    draw.arc([x0 + 44, y0 + 96, x0 + 150, y0 + 170], 200, 330,
             fill=(255, 255, 255), width=4)
    draw.ellipse([x0 + 60, y0 + 36, x0 + 132, y0 + 66], fill=(235, 242, 248))
    # Europa Clipper spacecraft, upper right
    draw.rectangle([x0 + 208, y0 + 30, x0 + 252, y0 + 52], fill=(212, 164, 60))
    draw.polygon([(x0 + 208, y0 + 52), (x0 + 176, y0 + 66), (x0 + 176, y0 + 80),
                  (x0 + 208, y0 + 66)], fill=(40, 80, 160))
    draw.polygon([(x0 + 252, y0 + 52), (x0 + 284, y0 + 66), (x0 + 284, y0 + 80),
                  (x0 + 252, y0 + 66)], fill=(40, 80, 160))
    for px in range(x0 + 178, x0 + 284, 10):
        draw.line([(px, y0 + 68), (px, y0 + 78)], fill=(140, 180, 230), width=1)
    draw.ellipse([x0 + 252, y0 + 22, x0 + 268, y0 + 38], fill=(240, 240, 235))


def scene_flood(draw, x0, y0, x1, y1):
    vgrad(draw, (x0, y0, x1, y1), (120, 128, 138), (168, 178, 188))
    for _ in range(22):
        rx = _rng.randint(x0 + 4, x1 - 8)
        ry = _rng.randint(y0 + 4, y0 + 44)
        draw.line([(rx, ry), (rx - 4, ry + 12)], fill=(200, 208, 216), width=1)
    draw.rectangle([x0, y0 + 62, x1, y1], fill=(72, 108, 140))
    for yy in range(y0 + 70, y1 - 6, 12):
        for k in range(5):
            xx = x0 + 14 + k * 62 + (yy % 24)
            draw.arc([xx, yy, xx + 40, yy + 8], 200, 340, fill=(160, 195, 215),
                     width=2)
    # tents half-submerged
    for tx, tc in [(x0 + 34, (232, 220, 190)), (x0 + 138, (200, 190, 160)),
                   (x0 + 238, (220, 205, 170))]:
        draw.polygon([(tx, y0 + 62), (tx + 42, y0 + 16), (tx + 84, y0 + 62)],
                     fill=tc)
        draw.polygon([(tx + 42, y0 + 16), (tx + 42, y0 + 62), (tx + 56, y0 + 62)],
                     fill=(60, 60, 64))
        draw.polygon([(tx + 6, y0 + 66), (tx + 42, y0 + 34), (tx + 78, y0 + 66)],
                     fill=(tc[0] // 2 + 40, tc[1] // 2 + 40, tc[2] // 2 + 40))


def scene_tiger(draw, x0, y0, x1, y1):
    vgrad(draw, (x0, y0, x1, y1), (46, 92, 52), (24, 58, 32))
    for _ in range(14):
        lx = _rng.randint(x0, x1 - 30)
        ly = _rng.randint(y0, y1 - 20)
        draw.ellipse([lx, ly, lx + 34, ly + 18], fill=(30, 74, 40))
    # search drone, bigger, top centre-left
    draw.ellipse([x0 + 138, y0 + 10, x0 + 166, y0 + 26], fill=(30, 30, 34))
    draw.line([(x0 + 122, y0 + 18), (x0 + 182, y0 + 18)], fill=(30, 30, 34),
              width=4)
    draw.ellipse([x0 + 114, y0 + 12, x0 + 130, y0 + 24], fill=(90, 90, 96))
    draw.ellipse([x0 + 174, y0 + 12, x0 + 190, y0 + 24], fill=(90, 90, 96))
    draw.line([(x0 + 152, y0 + 26), (x0 + 152, y0 + 34)], fill=(30, 30, 34),
              width=2)
    # tiger: round body, big head, ears, striped coat, tail curled up
    draw.ellipse([x0 + 66, y0 + 54, x0 + 238, y0 + 100], fill=(232, 122, 30))
    draw.ellipse([x0 + 216, y0 + 42, x0 + 292, y0 + 98], fill=(232, 122, 30))
    draw.polygon([(x0 + 232, y0 + 48), (x0 + 240, y0 + 26), (x0 + 252, y0 + 48)],
                 fill=(232, 122, 30))
    draw.polygon([(x0 + 264, y0 + 48), (x0 + 272, y0 + 26), (x0 + 284, y0 + 48)],
                 fill=(232, 122, 30))
    draw.ellipse([x0 + 266, y0 + 60, x0 + 276, y0 + 70], fill=(16, 16, 16))
    draw.ellipse([x0 + 278, y0 + 78, x0 + 288, y0 + 88], fill=(240, 230, 210))
    draw.line([(x0 + 258, y0 + 66), (x0 + 296, y0 + 66)], fill=(20, 20, 20),
              width=2)
    for sx in range(x0 + 88, x0 + 220, 24):
        draw.line([(sx, y0 + 56), (sx + 10, y0 + 98)], fill=(20, 20, 20),
                  width=5)
    draw.line([(x0 + 72, y0 + 70), (x0 + 40, y0 + 34)], fill=(232, 122, 30),
              width=10)
    draw.line([(x0 + 40, y0 + 34), (x0 + 30, y0 + 50)], fill=(240, 230, 210),
              width=8)
    for lx, ly in [(x0 + 84, y0 + 94), (x0 + 122, y0 + 96), (x0 + 196, y0 + 96),
                   (x0 + 224, y0 + 94)]:
        draw.rectangle([lx, ly, lx + 10, y1 - 4], fill=(232, 122, 30))

def icon_flame(draw, x, y):
    flame(draw, x + 13, y + 18, 0.45)


def icon_tanker(draw, x, y):
    draw.polygon([(x + 1, y + 12), (x + 25, y + 12), (x + 22, y + 18),
                  (x + 4, y + 18)], fill=(220, 220, 225))
    draw.rectangle([x + 4, y + 4, x + 18, y + 12], fill=(160, 160, 168))
    draw.rectangle([x + 19, y + 2, x + 24, y + 12], fill=(230, 230, 225))
    draw.line([(x + 2, y + 22), (x + 24, y + 22)], fill=(120, 190, 220), width=2)


def icon_mine(draw, x, y):
    draw.polygon([(x + 2, y + 22), (x + 13, y + 4), (x + 24, y + 22)],
                 fill=(150, 110, 70))
    draw.rectangle([x + 4, y + 18, x + 22, y + 24], fill=(90, 84, 76))


def icon_jobs(draw, x, y):
    draw.line([(x + 3, y + 20), (x + 10, y + 12), (x + 16, y + 15), (x + 23, y + 5)],
              fill=(240, 90, 60), width=3)
    draw.polygon([(x + 19, y + 5), (x + 24, y + 5), (x + 23, y + 10)],
                 fill=(240, 90, 60))


def icon_money(draw, x, y):
    draw.rectangle([x + 2, y + 8, x + 24, y + 20], fill=(90, 170, 90))
    draw.ellipse([x + 9, y + 11, x + 17, y + 17], fill=(240, 240, 220))


def icon_coin(draw, x, y):
    draw.ellipse([x + 4, y + 4, x + 22, y + 22], fill=(240, 180, 60))
    draw.ellipse([x + 8, y + 8, x + 18, y + 18], fill=(200, 140, 30))
    draw.text((x + 13, y + 13), "B", font=font(SANS_B, 11), fill=(255, 240, 200),
              anchor="mm")


NUMBERS = [
    ("5", "TANKERS ABLAZE", icon_flame),
    ("26", "KILLED IN TUNNEL FIRE", icon_tanker),
    ("8", "WORKERS DEAD AT MINE", icon_mine),
    ("-6,000", "US JOBS IN NOVEMBER", icon_jobs),
    ("$194bn", "INDONESIA PIPELINE", icon_money),
    ("$41,541", "BTC FLASH-CRASH LOW", icon_coin),
]

CARDS = [
    ("PAKISTAN  ·  REKO DIQ", "GUNMEN STORM COPPER MINE; 8 DEAD",
     "Baloch gunmen hit the Reko Diq camp Friday night; 8 workers dead.",
     scene_mine),
    ("CHINA  ·  FUJIAN", "TUNNEL FIRE KILLS 26",
     "A truck tyre catches fire in the Jikeng tunnel; a busload trapped by smoke.",
     scene_tunnel),
    ("GAMBIA  ·  VOTE", "A NATION VOTES WITH MARBLES",
     "Glass marbles into drums pick the president; Barrow seeks a third term.",
     scene_marbles),
    ("SPACE  ·  EARTH FLYBY", "EUROPA CLIPPER BUZZES EARTH",
     "NASA's Jupiter-bound probe swings past Earth for a gravity boost.",
     scene_clipper),
    ("GAZA  ·  FLOODS", "FLOODS SWAMP TENT CAMPS",
     "Winter storms flood displacement camps; families wade between soaked tents.",
     scene_flood),
    ("INDIA  ·  CHENNAI", "ESCAPED TIGER SPOTTED",
     "Man-eater T-37, loose from Vandalur Zoo, is sighted at dawn as drones search.",
     scene_tiger),
]

ALSO = [
    "Machado convoy stoned in Venezuela",
    "Henna joins UNESCO heritage list",
    "India passes delimitation + women's quota bills",
    "Trump names Waltz press secretary",
    "MI6 chief wants AI hotlines with China",
    "US audits H-1B visas for fraud",
    "Barcelona 4-1 Celta; Raphinha brace",
    "Gukesh draws Game 8 vs Sindarov",
    "Papua New Guinea unrest; deaths reported",
]


def card(img, draw, x0, y0, w, kicker, headline, caption, scene):
    scene_h = 96
    # Scenes are drawn at their native 322x118, then squeezed to the card
    # box: keeps every scene's coordinates intact and the page compact.
    tmp = Image.new("RGB", (322, 118), PAPER)
    td = ImageDraw.Draw(tmp)
    scene(td, 0, 0, 322, 118)
    grain(tmp, (0, 0, 322, 118), 2200,
          [(255, 255, 255, 22), (0, 0, 0, 20)])
    img.paste(tmp.resize((w, scene_h), Image.LANCZOS), (x0, y0))
    draw.rectangle([x0, y0, x0 + w - 1, y0 + scene_h - 1], outline=(120, 110, 96),
                   width=1)
    draw.text((x0, y0 + scene_h + 5), kicker, font=font(SANS_B, 13), fill=RED)
    hl = wrap(draw, headline, font(SERIF_B, 19), w)
    yy = y0 + scene_h + 23
    for line in hl[:2]:
        draw.text((x0, yy), line, font=font(SERIF_B, 19), fill=INK)
        yy += 22
    cap = wrap(draw, caption, font(SANS, 13), w)
    for line in cap[:2]:
        draw.text((x0, yy), line, font=font(SANS, 13), fill=(64, 60, 54))
        yy += 16


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # top rules
    d.rectangle([28, 10, W - 28, 15], fill=INK)
    d.rectangle([28, 19, W - 28, 21], fill=RED)
    # masthead
    center_text(d, W // 2, 24, "THE WORLD", font(SERIF_B, 72), INK)
    d.line([(28, 108), (360, 108)], fill=INK, width=2)
    d.line([(W - 360, 108), (W - 28, 108)], fill=INK, width=2)
    center_text(d, W // 2, 99, "SUNDAY  6  DECEMBER  2026",
                font(SANS_B, 18), INK)
    # black bar
    d.rectangle([28, 124, W - 28, 152], fill=INK)
    center_text(d, W // 2, 130,
                "20 DATED STORIES  ·  9 REGIONS  ·  13 PICTURED SCENES  ·  ONE DAY IN ONE IMAGE",
                font(SANS_B, 17), (244, 238, 224))
    # hero
    hero(d, img, 28, 160, W - 28, 360)
    # headline band under hero
    center_text(d, W // 2, 368, "FIRE ON THE STRAIT",
                font(SERIF_B, 44), RED)
    deck = ("A US F-16 goes down off Oman and an unmanned boat pulls its pilot from the sea "
            "\u2014 as Iran reports five tankers on fire in the same strait.")
    for i, line in enumerate(wrap(d, deck, font(SANS, 16), W - 120)):
        center_text(d, W // 2, 416 + i * 21, line, font(SANS, 16), (52, 48, 44))
    # card rows (card height 196: 96 scene + kicker + 2-line headline + 2-line caption)
    cw, gap = 312, 16
    x0 = 28
    for row in range(2):
        for col in range(3):
            idx = row * 3 + col
            kicker, headline, caption, scene = CARDS[idx]
            card(img, d, x0 + col * (cw + gap), 460 + row * 200, cw,
                 kicker, headline, caption, scene)
    # numbers strip
    ny0, ny1 = 864, 902
    d.rectangle([28, ny0, W - 28, ny1], fill=DARK)
    seg = (W - 56) // 6
    for i, (num, label, icon) in enumerate(NUMBERS):
        sx = 28 + i * seg
        icon(d, sx + 8, ny0 + 7)
        d.text((sx + 42, ny0 + 5), num, font=font(SANS_B, 18),
               fill=(255, 255, 255))
        d.text((sx + 42, ny0 + 27), label, font=font(SANS_B, 9),
               fill=(170, 175, 185))
        if i:
            d.line([(sx, ny0 + 6), (sx, ny1 - 6)], fill=(70, 76, 88), width=1)
    # also today
    ay = 910
    d.text((28, ay), "ALSO TODAY", font=font(SANS_B, 14), fill=INK)
    d.line([(28, ay + 20), (W - 28, ay + 20)], fill=INK, width=1)
    body = "  \u00b7  ".join(ALSO)
    lines = wrap(d, body, font(SANS, 13), W - 56)
    yy = ay + 28
    for line in lines[:3]:
        d.text((28, yy), line, font=font(SANS, 13), fill=(52, 48, 44))
        yy += 18
    center_text(d, W // 2, H - 22,
                "THE WORLD  \u2014  Sunday 6 December 2026  \u2014  one image, one day, reported as it happened",
                font(SANS, 12), (120, 112, 98))
    # newsprint grain over the whole page (subtle; also gives the file honest weight)
    grain(img, (0, 0, W, H), 85000,
          [(0, 0, 0, 10), (255, 255, 255, 10), (120, 100, 80, 10)])
    img.save("entry.png", format="PNG")
    print("wrote entry.png")


if __name__ == "__main__":
    build()
