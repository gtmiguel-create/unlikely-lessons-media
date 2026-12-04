def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, CREAM, OCHRE, MUTED = k["INK"], k["CREAM"], k["OCHRE"], k["MUTED"]
    lab = k["sans"](28, 600)
    small = k["sans"](24, 400)
    gap = 110
    size = min((x1 - x0 - gap) // 2, (y1 - y0) - 130)
    top = y0 + (y1 - y0 - size - 110) // 2 + 50
    lx = x0 + (x1 - x0 - 2 * size - gap) // 2
    rx = lx + size + gap

    def panel(px, wall, glass, lead, title, note):
        d.rectangle([px, top, px + size, top + size], fill=wall, outline=INK, width=4)
        m = int(size * 0.2)
        wx0, wy0, wx1, wy1 = px + m, top + m, px + size - m, top + size - m
        d.rectangle([wx0, wy0, wx1, wy1], fill=glass)
        # diamond lattice
        step = (wx1 - wx0) // 4
        d.rectangle([wx0, wy0, wx1, wy1], outline=lead, width=4)
        for i in range(-8, 9):
            for sgn in (1, -1):
                ax, ay = wx0 + i * step, wy0
                bx, by = ax + sgn * (wy1 - wy0), wy1
                # clip line to window rect
                pts = []
                for t in [j / 200 for j in range(201)]:
                    x = ax + (bx - ax) * t
                    if wx0 <= x <= wx1:
                        pts.append((x, ay + (by - ay) * t))
                if len(pts) > 1:
                    d.line([pts[0], pts[-1]], fill=lead, width=3)
        cx = px + size // 2
        tw = d.textlength(title, font=lab)
        d.text((cx - tw / 2, top - 46), title, font=lab, fill=INK)
        nw = d.textlength(note, font=small)
        d.text((cx - nw / 2, top + size + 16), note, font=small, fill=MUTED)

    panel(lx, (70, 62, 55), (250, 246, 236), INK, "THE ROOM", "bright glass, dark walls")
    panel(rx, (236, 228, 210), (60, 52, 44), CREAM, "THE PAPER", "light made it dark")
    ay = top + size // 2
    d.line([lx + size + 18, ay, rx - 30, ay], fill=OCHRE, width=7)
    d.polygon([(rx - 14, ay), (rx - 38, ay - 15), (rx - 38, ay + 15)], fill=OCHRE)
