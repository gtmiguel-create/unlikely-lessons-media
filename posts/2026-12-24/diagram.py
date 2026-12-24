def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER, MUTED = k["INK"], k["OCHRE"], k["WATER"], k["MUTED"]
    yr, lab, small = k["serif"](56), k["sans"](28, 700), k["sans"](25, 400)
    steps = (("1637", "SATIRE", "pamphlets and songs", "mocking buyers"),
             ("1841", "MACKAY", "the satire, retold", "as fact"),
             ("TODAY", "THE LEGEND", "a lesson repeated", "everywhere"))
    n = len(steps)
    gap = 40
    bw = (x1 - x0 - gap * (n - 1)) // n
    bh = 250
    top = y0 + max(0, (y1 - y0 - bh) // 2)
    for i, (y, t, l1, l2) in enumerate(steps):
        bx = x0 + i * (bw + gap)
        col = OCHRE if i == n - 1 else INK
        d.rectangle([bx, top, bx + bw, top + bh], outline=col, width=5)
        cx = bx + bw / 2
        for txt, f, fill, dy in ((y, yr, col, 26), (t, lab, INK, 104),
                                 (l1, small, MUTED, 156), (l2, small, MUTED, 190)):
            d.text((cx - d.textlength(txt, font=f) / 2, top + dy), txt, font=f, fill=fill)
        if i < n - 1:
            ax, ay = bx + bw + 6, top + bh // 2
            d.line([ax, ay, ax + gap - 16, ay], fill=WATER, width=5)
            d.polygon([(ax + gap - 6, ay), (ax + gap - 20, ay - 10), (ax + gap - 20, ay + 10)], fill=WATER)
