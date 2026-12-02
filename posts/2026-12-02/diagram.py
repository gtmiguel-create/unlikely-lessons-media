def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    lab, val = k["sans"](34, 500), k["serif"](48)
    rows = [("Start of a month", 3.7), ("After a holiday", 10.2),
            ("Start of a week", 14.4), ("Start of a year", 82.1)]
    n = len(rows)
    step = (y1 - y0 - 20) / n
    bh = 30
    maxw = (x1 - x0) - 210
    for i, (name, v) in enumerate(rows):
        ty = int(y0 + 10 + i * step)
        d.text((x0, ty), name, font=lab, fill=INK)
        by = ty + 50
        w = max(14, int(maxw * v / 82.1))
        col = OCHRE if i == n - 1 else INK
        d.rectangle([x0, by, x0 + w, by + bh], fill=col)
        d.text((x0 + w + 20, by - 12), f"+{v:g}%", font=val, fill=col)
