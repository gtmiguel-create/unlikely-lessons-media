def draw(d, box, k):
    x0, y0, x1, y1 = box
    fx0, fx1 = x0, x1
    x0, x1 = x0 + 16, x1 - 16
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    lab, small = k["sans"](26, 700), k["sans"](22, 400)
    greet = k["serif"](34, True)
    W = x1 - x0
    bh = 300
    top = y0 + max(0, (y1 - y0 - bh - 120) // 2)
    side = int(W * 0.27)
    gap = 22
    mid = W - 2 * side - 2 * gap
    panels = ((x0, side, ("FEEDING", "THE HUNGRY"), INK),
              (x0 + side + gap, mid, ("A FAMILY", "TOAST"), OCHRE),
              (x0 + side + gap + mid + gap, side, ("CLOTHING", "THE NEEDY"), INK))
    d.rectangle([fx0, top - 16, fx1, top + bh + 16], outline=MUTED, width=2)
    for bx, bw, (l1, l2), col in panels:
        d.rectangle([bx, top, bx + bw, top + bh], outline=col, width=5 if col == OCHRE else 4)
        cx = bx + bw / 2
        for i, t in enumerate((l1, l2)):
            d.text((cx - d.textlength(t, font=lab) / 2, top + bh / 2 - 36 + i * 38), t, font=lab, fill=col)
    for i, t in enumerate(("side panel: charity", "centre: celebration", "side panel: charity")):
        bx, bw = panels[i][0], panels[i][1]
        d.text((bx + bw / 2 - d.textlength(t, font=small) / 2, top + bh + 30), t, font=small, fill=MUTED)
    g = "\u201cA Merry Christmas and a Happy New Year to You\u201d"
    d.text((x0 + W / 2 - d.textlength(g, font=greet) / 2, top + bh + 76), g, font=greet, fill=INK)
