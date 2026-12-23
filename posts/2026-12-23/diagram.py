def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER, MUTED = k["INK"], k["OCHRE"], k["WATER"], k["MUTED"]
    lab, small = k["sans"](28, 700), k["sans"](24, 500)
    top = y0 + max(0, (y1 - y0 - 380) // 2)
    a, b = x0 + 10, x1 - 10
    rows = (("HOW MUCH YOU THINK THEY LIKED YOU", 0.58, WATER),
            ("HOW MUCH THEY ACTUALLY LIKED YOU", 0.82, OCHRE))
    y = top
    for label, f, col in rows:
        d.text((a, y), label, font=lab, fill=INK)
        by = y + 50
        d.rectangle([a, by, b, by + 70], outline=INK, width=4)
        d.rectangle([a + 4, by + 4, a + int((b - a) * f), by + 66], fill=col)
        y += 170
    gx1, gx2 = a + int((b - a) * 0.58), a + int((b - a) * 0.82)
    gy = top + 50 + 70 + 170 + 70 + 30
    d.line([gx1, gy, gx2, gy], fill=INK, width=4)
    for gx in (gx1, gx2):
        d.line([gx, gy - 14, gx, gy + 14], fill=INK, width=4)
    t = "the liking gap"
    d.text(((gx1 + gx2 - d.textlength(t, font=lab)) / 2, gy + 18), t, font=lab, fill=INK)
    s = "simplified example"
    d.text((a, gy + 18), s, font=small, fill=MUTED)
