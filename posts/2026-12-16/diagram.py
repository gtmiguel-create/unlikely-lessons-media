def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER, CREAM, MUTED = k["INK"], k["OCHRE"], k["WATER"], k["CREAM"], k["MUTED"]
    lab, small = k["sans"](27, 700), k["sans"](24, 500)
    top = y0 + max(0, (y1 - y0 - 360) // 2)
    ya, yb = top + 90, top + 270
    a, b = x0 + 25, x1 - 25
    even = [a + (b - a) * i / 5 for i in range(6)]
    real = [a + (b - a) * f for f in (0, 0.07, 0.15, 0.24, 0.55, 1)]
    d.text((x0, top), "ON THE MAP", font=lab, fill=INK)
    for p, q in zip(even, real):
        for i in range(0, 20, 2):
            f, g = i / 20, (i + 1) / 20
            ys, h = ya + 22, yb - ya - 44
            d.line([p + (q - p) * f, ys + h * f, p + (q - p) * g, ys + h * g], fill=MUTED, width=2)
    for y, xs, col in ((ya, even, WATER), (yb, real, OCHRE)):
        d.line([a, y, b, y], fill=col, width=12)
        for x in xs:
            d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=CREAM, outline=INK, width=5)
    d.text((x0, yb + 38), "ON THE GROUND", font=lab, fill=INK)
    t = "simplified example"
    d.text((x1 - d.textlength(t, font=small), yb + 40), t, font=small, fill=MUTED)
