def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER, MUTED = k["INK"], k["OCHRE"], k["WATER"], k["MUTED"]
    lab = k["sans"](28, 700)
    small = k["sans"](24, 400)
    big = k["serif"](54)
    rows = [("ALMOST 400 MILLION YEARS AGO", "~400", OCHRE),
            ("70 MILLION YEARS AGO", "372", WATER),
            ("TODAY", "365", INK)]
    rh = 150
    total = rh * 3 + 50
    top = y0 + max(0, (y1 - y0 - total) // 2)
    sx0, sx1 = x0 + 20, x1 - 190
    for i, (label, num, col) in enumerate(rows):
        y = top + i * rh
        d.text((sx0, y), label, font=lab, fill=col)
        by0, by1 = y + 44, y + 110
        d.rounded_rectangle([sx0, by0, sx1, by1], 14, fill=k["CREAM"], outline=col, width=4)
        n = int(num.strip("~")) // 4
        step = (sx1 - sx0 - 24) / n
        for j in range(n):
            x = sx0 + 12 + j * step
            d.line([x, by0 + 12, x, by1 - 12], fill=col, width=2)
        d.text((sx1 + 24, by0 - 14), num, font=big, fill=col)
        tw = d.textlength("days", font=small)
        d.text((sx1 + 26, by1 + 2), "days", font=small, fill=MUTED)
    y = top + 3 * rh + 4
    s = "One growth line per day, one band per year (lines shown 1 in 4)"
    tw = d.textlength(s, font=small)
    d.text(((x0 + x1 - tw) / 2, y), s, font=small, fill=MUTED)
