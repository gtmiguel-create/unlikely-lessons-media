def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    yr, lab = k["serif"](52), k["sans"](34, 400)
    events = [
        ("1661", "Islands promised in the dowry"),
        ("1665", "English take the main island"),
        ("1668", "Leased to the Company for £10"),
        ("1687", "Company makes it its main base"),
        ("1845", "Seven islands joined into one"),
    ]
    n = len(events)
    top, bot = y0 + 40, y1 - 80
    step = (bot - top) / (n - 1)
    lx = x0 + 20
    d.line([lx, top, lx, bot], fill=INK, width=5)
    for i, (y, t) in enumerate(events):
        cy = int(top + i * step)
        r = 16
        d.ellipse([lx - r, cy - r, lx + r, cy + r], fill=OCHRE if i in (0, n - 1) else k["CREAM"], outline=INK, width=4)
        d.text((lx + 45, cy - 32), y, font=yr, fill=OCHRE if i == 2 else INK)
        d.text((lx + 200, cy - 20), t, font=lab, fill=INK)
