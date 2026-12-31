import math


def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER, MUTED, CREAM = k["INK"], k["OCHRE"], k["WATER"], k["MUTED"], k["CREAM"]
    lab = k["sans"](32, 600)
    note = k["sans"](26, 400)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 - 10
    r = min((x1 - x0) // 2 - 150, (y1 - y0) // 2 - 70)
    steps = ["Catch a rat", "Cut off the tail", "Let it go", "It breeds"]
    pts = []
    for i in range(4):
        a = -math.pi / 2 + i * math.pi / 2
        pts.append((cx + int(r * 1.15 * math.cos(a)), cy + int(r * math.sin(a))))
    # arrows between nodes along the loop
    for i in range(4):
        (ax, ay), (bx, by) = pts[i], pts[(i + 1) % 4]
        sx, sy = ax + (bx - ax) * 0.30, ay + (by - ay) * 0.30
        ex, ey = ax + (bx - ax) * 0.70, ay + (by - ay) * 0.70
        d.line([sx, sy, ex, ey], fill=MUTED, width=5)
        ang = math.atan2(ey - sy, ex - sx)
        h = 22
        d.polygon([(ex, ey),
                   (ex - h * math.cos(ang - 0.45), ey - h * math.sin(ang - 0.45)),
                   (ex - h * math.cos(ang + 0.45), ey - h * math.sin(ang + 0.45))], fill=MUTED)
    for i, ((px, py), t) in enumerate(zip(pts, steps)):
        tw = d.textlength(t, font=lab)
        col = OCHRE if i == 1 else INK
        d.rounded_rectangle([px - tw / 2 - 26, py - 36, px + tw / 2 + 26, py + 36], radius=36, fill=col)
        d.text((px - tw / 2, py - 19), t, font=lab, fill=CREAM)
    c1 = "1 tail = 1 cent"
    big = k["serif"](46, italic=True)
    cw = d.textlength(c1, font=big)
    d.text((cx - cw / 2, cy - 30), c1, font=big, fill=OCHRE)
