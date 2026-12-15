def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER, CREAM = k["INK"], k["OCHRE"], k["WATER"], k["CREAM"]
    lab, small = k["sans"](27, 700), k["sans"](25, 500)
    h = 400
    top = y0 + max(0, (y1 - y0 - h) // 2)
    sea = top + 230
    cxs = (x0 + 120, (x0 + x1) // 2, x1 - 120)

    def centre(cx, y, t, f, c):
        d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=c)

    # ship
    c = cxs[0]
    d.polygon([(c - 85, sea - 45), (c + 85, sea - 45), (c + 55, sea), (c - 55, sea)], fill=INK)
    d.line([c, sea - 45, c, sea - 185], fill=INK, width=6)
    d.polygon([(c + 8, sea - 175), (c + 75, sea - 65), (c + 8, sea - 65)], outline=INK, width=5)
    # islet with 30 day dots above
    c = cxs[1]
    d.pieslice([c - 125, sea - 55, c + 125, sea + 55], 180, 360, fill=OCHRE)
    for i in range(30):
        px, py = c - 108 + (i % 10) * 24, sea - 165 + (i // 10) * 28
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=OCHRE)
    # walled city
    c = cxs[2]
    d.rectangle([c - 100, sea - 90, c + 100, sea], fill=INK)
    for i in range(5):
        d.rectangle([c - 100 + i * 45, sea - 112, c - 80 + i * 45, sea - 88], fill=INK)
    d.rectangle([c - 30, sea - 170, c + 30, sea - 90], fill=INK)
    d.polygon([(c - 40, sea - 170), (c + 40, sea - 170), (c, sea - 210)], fill=OCHRE)
    d.pieslice([c - 24, sea - 58, c + 24, sea - 10], 180, 360, fill=CREAM)
    d.rectangle([c - 24, sea - 34, c + 24, sea], fill=CREAM)
    # sea line, arrows
    d.line([x0, sea + 3, x1, sea + 3], fill=WATER, width=7)
    for a, b in ((cxs[0] + 105, cxs[1] - 140), (cxs[1] + 140, cxs[2] - 115)):
        d.line([a, sea - 30, b - 14, sea - 30], fill=WATER, width=6)
        d.polygon([(b, sea - 30), (b - 22, sea - 43), (b - 22, sea - 17)], fill=WATER)
    for c, a, b, col in ((cxs[0], "ARRIVE", "from a plague area", INK),
                         (cxs[1], "WAIT", "30 days, outside", OCHRE),
                         (cxs[2], "ENTER", "the city", INK)):
        centre(c, sea + 34, a, lab, col)
        centre(c, sea + 72, b, small, INK)
