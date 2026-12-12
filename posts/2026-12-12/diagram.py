def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, CREAM, MUTED, WATER = k["INK"], k["OCHRE"], k["CREAM"], k["MUTED"], k["WATER"]
    lab = k["sans"](26, 700)
    sym = k["serif"](46)
    small = k["sans"](22, 600)
    n = 7
    gap = 14
    bw = (x1 - x0 - gap * (n - 1)) // n
    bh = 80

    def row(y, title, cells):
        d.text((x0, y), title, font=lab, fill=INK)
        y += 42
        for i, (txt, kind) in enumerate(cells):
            if txt is None:
                continue
            bx = x0 + i * (bw + gap)
            fill = {"n": CREAM, "x": OCHRE, "e": INK}[kind]
            fg = {"n": INK, "x": INK, "e": CREAM}[kind]
            d.rectangle([bx, y, bx + bw, y + bh], fill=fill, outline=INK, width=4)
            f = small if kind == "e" else sym
            tw = d.textlength(txt, font=f)
            bb = d.textbbox((0, 0), txt, font=f)
            th = bb[3] - bb[1]
            d.text((bx + (bw - tw) / 2, y + (bh - th) / 2 - bb[1]), txt, font=f, fill=fg)
        return y + bh

    total = 3 * (42 + bh) + 2 * 50
    y = y0 + max(0, (y1 - y0 - total) // 2)
    y = row(y, "SENT FROM TOURS", [("A", "n"), ("B", "n"), ("C", "n"), ("X", "x"), ("ERROR", "e"), ("D", "n"), ("E", "n")])
    y += 50
    y = row(y, "WHAT THE OFFICIAL COPY SAID", [("A", "n"), ("B", "n"), ("C", "n"), ("D", "n"), ("E", "n"), (None, "n"), (None, "n")])
    y += 50
    y2 = row(y, "WHAT BORDEAUX WATCHED FOR", [(None, "n"), (None, "n"), (None, "n"), ("X", "x"), (None, "n"), (None, "n"), (None, "n")])
    bx = x0 + 4 * (bw + gap)
    d.text((bx, y2 - bh + 8), "= prices", font=lab, fill=INK)
    d.text((bx, y2 - bh + 44), "up or down", font=lab, fill=INK)
