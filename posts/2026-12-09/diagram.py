def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    head = k["sans"](26, 700)
    big = k["serif"](64) if "serif" in k else k["sans"](60, 700)
    small = k["sans"](28, 400)
    gap = 40
    cw = (x1 - x0 - 80 - gap) // 2
    ch = 430
    top = y0 + max(0, (y1 - y0 - ch) // 2)
    cards = [
        ("TASK A", 3, "Expires in", "10 minutes", True),
        ("TASK B", 5, "Can wait", "until later", False),
    ]
    for i, (lab, n, l1, l2, urgent) in enumerate(cards):
        cx0 = x0 + 40 + i * (cw + gap)
        cx1 = cx0 + cw
        d.rounded_rectangle([cx0, top, cx1, top + ch], radius=18,
                            outline=OCHRE if urgent else INK, width=4)
        tw = d.textlength(lab, font=head)
        d.text(((cx0 + cx1) / 2 - tw / 2, top + 28), lab, font=head, fill=MUTED)
        # chocolates as drops
        r = 16
        span = n * (2 * r) + (n - 1) * 12
        sx = (cx0 + cx1) / 2 - span / 2
        cy = top + 120
        for j in range(n):
            px = sx + j * (2 * r + 12) + r
            d.polygon([(px, cy - r - 14), (px - r, cy + 2), (px + r, cy + 2)], fill=INK)
            d.ellipse([px - r, cy - r + 4, px + r, cy + r + 4], fill=INK)
        t = f"{n} chocolates"
        tw = d.textlength(t, font=small)
        d.text(((cx0 + cx1) / 2 - tw / 2, cy + 40), t, font=small, fill=INK)
        # clock
        ccx, ccy, cr = (cx0 + cx1) / 2, top + 270, 38
        col = OCHRE if urgent else MUTED
        d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], outline=col, width=5)
        if urgent:
            d.pieslice([ccx - cr + 8, ccy - cr + 8, ccx + cr - 8, ccy + cr - 8], -90, -30, fill=OCHRE)
        d.line([ccx, ccy, ccx, ccy - cr + 12], fill=col, width=4)
        for m, txt in enumerate((l1, l2)):
            f = k["sans"](28, 700 if (urgent and m == 1) else 400)
            tw = d.textlength(txt, font=f)
            d.text(((cx0 + cx1) / 2 - tw / 2, top + 322 + m * 36), txt, font=f, fill=OCHRE if urgent else INK)
