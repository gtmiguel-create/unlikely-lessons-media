def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, CREAM = k["INK"], k["CREAM"]
    R, G, B = (196, 70, 60), (80, 150, 90), (60, 100, 170)
    lab = k["sans"](34, 700)
    note = k["sans"](26, 500)
    n, cell, gap = 4, 112, 8
    size = n * cell + (n - 1) * gap
    gx = (x0 + x1 - size) // 2
    gy = y0 + 30
    for r in range(n):
        for c in range(n):
            if r % 2 == 0:
                col, t = (R, "R") if c % 2 == 0 else (G, "G")
            else:
                col, t = (G, "G") if c % 2 == 0 else (B, "B")
            x, y = gx + c * (cell + gap), gy + r * (cell + gap)
            d.rounded_rectangle([x, y, x + cell, y + cell], radius=10, fill=col)
            tw = d.textlength(t, font=lab)
            d.text((x + (cell - tw) / 2, y + cell / 2 - 22), t, font=lab, fill=CREAM)
    # outline one 2x2 tile
    d.rounded_rectangle([gx - 8, gy - 8, gx + 2 * cell + gap + 8, gy + 2 * cell + gap + 8],
                        radius=14, outline=INK, width=5)
    ly = gy + size + 30
    items = [(G, "50% green"), (R, "25% red"), (B, "25% blue")]
    widths = [28 + 12 + d.textlength(t, font=note) for _, t in items]
    total = sum(widths) + 40 * (len(items) - 1)
    x = (x0 + x1 - total) / 2
    for (col, t), w in zip(items, widths):
        d.rounded_rectangle([x, ly + 2, x + 28, ly + 30], radius=6, fill=col)
        d.text((x + 40, ly), t, font=note, fill=INK)
        x += w + 40
