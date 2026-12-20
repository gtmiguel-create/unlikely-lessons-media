def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED, CREAM = k["INK"], k["OCHRE"], k["MUTED"], k["CREAM"]
    RED = (178, 52, 40)
    head = k["sans"](30, 700)
    day = k["sans"](30, 600)
    num = k["serif"](64)
    w = x1 - x0
    rows = [
        ("1892", [("SUN", "3", 0), ("MON", "4", 0), ("MON", "4", 1), ("TUE", "5", 0)], "Monday, twice"),
        ("2011", [("WED", "28", 0), ("THU", "29", 0), ("FRI", "30", 2), ("SAT", "31", 0)], "Friday, never"),
    ]
    gap = 24
    cw = (w - 3 * gap) / 4
    ch = 150
    total = 2 * (50 + ch) + 70
    y = y0 + max(0, (y1 - y0 - total) // 2)
    for year, cells, label in rows:
        d.text((x0, y), year, font=head, fill=OCHRE)
        tw = d.textlength(label, font=head)
        d.text((x1 - tw, y), label, font=head, fill=INK)
        y += 50
        for i, (dn, n, mode) in enumerate(cells):
            cx = x0 + i * (cw + gap)
            box_ = [cx, y, cx + cw, y + ch]
            if mode == 1:
                d.rectangle(box_, fill=OCHRE)
                col = CREAM
            elif mode == 2:
                d.rectangle(box_, outline=MUTED, width=3)
                col = MUTED
            else:
                d.rectangle(box_, outline=INK, width=3)
                col = INK
            tw = d.textlength(dn, font=day)
            d.text((cx + (cw - tw) / 2, y + 16), dn, font=day, fill=col)
            tw = d.textlength(n, font=num)
            d.text((cx + (cw - tw) / 2, y + 56), n, font=num, fill=col)
            if mode == 2:
                d.line([cx + 12, y + ch - 12, cx + cw - 12, y + 12], fill=RED, width=8)
        y += ch + 70
