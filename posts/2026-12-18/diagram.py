def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, WATER, OCHRE, MUTED = k["INK"], k["WATER"], k["OCHRE"], k["MUTED"]
    head, lab, small = k["sans"](28, 700), k["sans"](30, 600), k["sans"](26, 400)

    d.text((x0, y0), "Blodgett's errors, re-measured (2025)", font=head, fill=INK)
    rows = [("Pull of the horizon", "about 20°", 20, WATER, "even with no paint at all"),
            ("The dazzle stripes", "about 7°", 7, OCHRE, "the part the paint added")]
    avail = y1 - y0 - 70
    rh = min(190, avail // 2)
    scale = (x1 - x0 - 10) / 24
    y = y0 + 70 + max(0, (avail - 2 * rh) // 2)
    for name, val, deg, col, note in rows:
        d.text((x0, y), name, font=lab, fill=INK)
        bw = int(deg * scale)
        d.rounded_rectangle([x0, y + 46, x0 + bw, y + 46 + 62], 8, fill=col)
        tx = x0 + bw + 18
        if tx + d.textlength(val, font=lab) > x1:
            tx = x0 + bw - 18 - d.textlength(val, font=lab)
        d.text((tx, y + 60), val, font=lab, fill=INK)
        d.text((x0, y + 122), note, font=small, fill=MUTED)
        y += rh
