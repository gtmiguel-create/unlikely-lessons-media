def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, CREAM, MUTED = k["INK"], k["OCHRE"], k["CREAM"], k["MUTED"]
    lab = k["sans"](28, 700)
    small = k["sans"](24, 500)
    q = k["serif"](110)
    gap = 120
    pw = (x1 - x0 - gap) // 2
    ph = min(330, y1 - y0)
    top = y0 + max(0, (y1 - y0 - ph) // 2)

    def panel(px, title, note, solid):
        d.rectangle([px, top, px + pw, top + ph], outline=INK, width=4)
        tw = d.textlength(title, font=lab)
        d.text((px + (pw - tw) / 2, top + 24), title, font=lab, fill=INK)
        s = 96
        cy = top + 90 + s // 2 + 10
        cx1 = px + pw * 0.3
        cx2 = px + pw * 0.7
        if solid:
            d.rectangle([cx1 - s / 2, cy - s / 2, cx1 + s / 2, cy + s / 2], fill=OCHRE, outline=INK, width=4)
            d.ellipse([cx2 - s / 2, cy - s / 2, cx2 + s / 2, cy + s / 2], fill=OCHRE, outline=INK, width=4)
        else:
            for i in range(0, s, 12):
                d.line([cx1 - s / 2 + i, cy - s / 2, cx1 - s / 2 + i + 6, cy - s / 2], fill=INK, width=4)
                d.line([cx1 - s / 2 + i, cy + s / 2, cx1 - s / 2 + i + 6, cy + s / 2], fill=INK, width=4)
                d.line([cx1 - s / 2, cy - s / 2 + i, cx1 - s / 2, cy - s / 2 + i + 6], fill=INK, width=4)
                d.line([cx1 + s / 2, cy - s / 2 + i, cx1 + s / 2, cy - s / 2 + i + 6], fill=INK, width=4)
            for a in range(0, 360, 20):
                d.arc([cx2 - s / 2, cy - s / 2, cx2 + s / 2, cy + s / 2], a, a + 10, fill=INK, width=4)
        nw = d.textlength(note, font=small)
        d.text((px + (pw - nw) / 2, top + ph - 58), note, font=small, fill=MUTED)

    panel(x0, "TOUCH", "known for years", True)
    panel(x0 + pw + gap, "SIGHT", "brand new", False)
    bb = d.textbbox((0, 0), "?", font=q)
    qx = x0 + pw + (gap - (bb[2] - bb[0])) / 2 - bb[0]
    d.text((qx, top + ph / 2 - (bb[3] - bb[1]) / 2 - bb[1]), "?", font=q, fill=OCHRE)
