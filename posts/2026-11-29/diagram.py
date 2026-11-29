def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER, MUTED = k["INK"], k["OCHRE"], k["WATER"], k["MUTED"]
    lab = k["sans"](30, 700)
    small = k["sans"](26, 400)
    cx = (x0 + x1) // 2
    h = y1 - y0
    top = y0 + max(10, (h - 470) // 2)

    def ctext(x, y, s, f, fill):
        tw = d.textlength(s, font=f)
        d.text((x - tw / 2, y), s, font=f, fill=fill)

    # the same choice
    bw, bh = 460, 100
    d.rounded_rectangle([cx - bw // 2, top, cx + bw // 2, top + bh], 18, outline=INK, width=5)
    ctext(cx, top + 16, "SAME CHOICE", lab, INK)
    ctext(cx, top + 58, "runs a red light", small, MUTED)

    # branches
    split = top + bh + 50
    lx, rx = x0 + 200, x1 - 200
    d.line([cx, top + bh, cx, split], fill=INK, width=6)
    d.line([lx, split, rx, split], fill=INK, width=6)
    by = split + 70
    for x in (lx, rx):
        d.line([x, split, x, by], fill=INK, width=6)
        d.polygon([(x - 14, by - 18), (x + 14, by - 18), (x, by)], fill=INK)

    # luck label
    d.ellipse([cx - 50, split - 30, cx + 50, split + 30], fill=k["CREAM"], outline=OCHRE, width=4)
    ctext(cx, split - 17, "luck", k["sans"](26, 700), OCHRE)

    # outcomes
    ow, oh = 330, 200
    for x, t1, t2, t3, col in ((lx, "NO ONE", "CROSSING", "a fine, at most", WATER),
                               (rx, "A CHILD", "CROSSING", "prison, lifelong blame", OCHRE)):
        yb = by + 10
        d.rounded_rectangle([x - ow // 2, yb, x + ow // 2, yb + oh], 18, outline=col, width=5)
        ctext(x, yb + 24, t1, lab, col)
        ctext(x, yb + 64, t2, lab, col)
        ctext(x, yb + 128, t3, small, INK)
