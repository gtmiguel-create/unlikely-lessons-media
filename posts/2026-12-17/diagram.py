def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, WATER, OCHRE, MUTED = k["INK"], k["WATER"], k["OCHRE"], k["MUTED"]
    head, val, lab = k["sans"](28, 600), k["sans"](28, 600), k["sans"](26, 400)
    tag = k["sans"](28, 700)
    data = [("1 Mar", 647.50), ("4 Apr", 931.05), ("2 May", 1323.92), ("1 Jun", 1908.68), ("30 Jun", 2750.00)]
    n, gap = len(data), 36
    w = (x1 - x0 - gap * (n - 1)) / n

    def mid(x, y, t, f, c):
        d.text((x + (w - d.textlength(t, font=f)) / 2, y), t, font=f, fill=c)

    d.text((x0, y0), "Price tag", font=head, fill=OCHRE)
    ty = y0 + 48
    d.text((x0, ty + 92), "What you paid, in cruzeiros reais", font=head, fill=WATER)
    base = y1 - 50
    top = ty + 92 + 48 + 44
    for i, (m, v) in enumerate(data):
        x = x0 + i * (w + gap)
        d.rounded_rectangle([x, ty, x + w, ty + 60], 10, fill=OCHRE)
        mid(x, ty + 13, "1 URV", tag, INK)
        h = (base - top) * v / 2750
        d.rectangle([x, base - h, x + w, base], fill=WATER)
        mid(x, base - h - 42, f"{v:,.2f}", val, INK)
        mid(x, base + 14, m, lab, MUTED)
    d.line([x0, base, x1, base], fill=INK, width=4)
