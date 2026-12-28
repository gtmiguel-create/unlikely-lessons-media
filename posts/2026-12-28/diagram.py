import random


def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, WATER, OCHRE, MUTED = k["INK"], k["WATER"], k["OCHRE"], k["MUTED"]
    lab, small = k["sans"](26, 700), k["sans"](24, 400)
    surf = y0 + 40
    bottom = y1 - 40
    lw, rw = x0 + 10, x1 - 10
    # crater bowl
    def edge(y):
        t = (y - surf) / (bottom - surf)
        inset = int(170 * t * t)
        return lw + inset, rw - inset
    mid = surf + int((bottom - surf) * 0.30)
    # warm cap
    for y in range(surf, bottom):
        a, b = edge(y)
        col = (176, 205, 216) if y < mid else WATER
        d.line([a, y, b, y], fill=col)
    # crater outline
    pts_l = [edge(y)[0] for y in range(surf, bottom + 1, 4)]
    pts_r = [edge(y)[1] for y in range(surf, bottom + 1, 4)]
    ys = list(range(surf, bottom + 1, 4))
    d.line(list(zip(pts_l, ys)), fill=INK, width=6)
    d.line(list(zip(pts_r, ys)), fill=INK, width=6)
    a, b = edge(bottom)
    d.line([a, bottom, b, bottom], fill=INK, width=6)
    d.line([lw - 10, surf, lw + 40, surf], fill=INK, width=6)
    d.line([rw - 40, surf, rw + 10, surf], fill=INK, width=6)
    # dashed layer boundary
    a, b = edge(mid)
    for xx in range(a + 10, b - 10, 30):
        d.line([xx, mid, xx + 15, mid], fill=INK, width=3)
    # bubbles of dissolved CO2
    rnd = random.Random(7)
    cx = (x0 + x1) // 2
    yl = mid + int((bottom - mid) * 0.38)
    placed = []
    tries = 0
    while len(placed) < 45 and tries < 5000:
        tries += 1
        y = rnd.randint(mid + 25, bottom - 20)
        a, b = edge(y)
        x = rnd.randint(a + 25, b - 25)
        if abs(x - cx) < 180 and yl - 25 < y < yl + 85:
            continue
        if any((x - px) ** 2 + (y - py) ** 2 < 40 ** 2 for px, py in placed):
            continue
        placed.append((x, y))
        r = rnd.choice([5, 6, 8])
        d.ellipse([x - r, y - r, x + r, y + r], outline=(243, 238, 227), width=3)
    # labels
    d.text((lw + 50, surf + 22), "WARM SURFACE WATER", font=lab, fill=INK)
    d.text((lw + 50, surf + 56), "a lid on everything below", font=small, fill=INK)
    cx = (x0 + x1) // 2
    t1 = "COLD DEEP WATER"
    t2 = "full of dissolved CO2"
    yl = mid + int((bottom - mid) * 0.38)
    for t, f, dy in ((t1, lab, 0), (t2, small, 34)):
        tw = d.textlength(t, font=f)
        d.rectangle([cx - tw / 2 - 12, yl + dy - 4, cx + tw / 2 + 12, yl + dy + 30], fill=WATER)
        d.text((cx - tw / 2, yl + dy), t, font=f, fill=(243, 238, 227))
    # gas seeping in from below
    for xx in (cx - 60, cx, cx + 60):
        d.line([xx, bottom + 38, xx, bottom + 8], fill=OCHRE, width=5)
        d.polygon([(xx - 10, bottom + 12), (xx + 10, bottom + 12), (xx, bottom - 4)], fill=OCHRE)
    d.text((cx + 90, bottom + 8), "volcanic CO2 seeps in", font=small, fill=OCHRE)
