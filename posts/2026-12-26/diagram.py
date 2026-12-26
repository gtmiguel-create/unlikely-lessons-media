def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER, MUTED = k["INK"], k["OCHRE"], k["WATER"], k["MUTED"]
    lab, small = k["sans"](30, 700), k["sans"](26, 400)
    h = y1 - y0
    top = y0 + max(0, (h - 420) // 2)
    # tube
    tx0, tx1 = x0 + 120, x1 - 120
    ty0, ty1 = top + 50, top + 170
    d.rounded_rectangle([tx0, ty0, tx1, ty1], radius=60, fill=(214, 218, 222), outline=INK, width=5)
    t = "MERCURY TUBE (~1.5 m)"
    d.text(((tx0 + tx1) / 2 - d.textlength(t, font=lab) / 2, ty0 - 40), t, font=lab, fill=INK)
    # crystals
    for cx in (tx0 - 30, tx1 + 30):
        d.rectangle([cx - 18, ty0 + 5, cx + 18, ty1 - 5], fill=OCHRE, outline=INK, width=4)
    # pulses: 1 0 1 1 0 1
    cy = (ty0 + ty1) // 2
    bits = [1, 0, 1, 1, 0, 1, 0, 1]
    span = (tx1 - tx0 - 120) / (len(bits) - 1)
    for i, b in enumerate(bits):
        px = tx0 + 60 + i * span
        if b:
            d.ellipse([px - 20, cy - 20, px + 20, cy + 20], fill=WATER)
        else:
            d.ellipse([px - 8, cy - 8, px + 8, cy + 8], outline=MUTED, width=3)
    # direction arrow inside label
    t = "pulse = 1   ·   silence = 0   →"
    d.text(((tx0 + tx1) / 2 - d.textlength(t, font=small) / 2, ty1 + 16), t, font=small, fill=MUTED)
    t = "crystals at both ends"
    d.text(((tx0 + tx1) / 2 - d.textlength(t, font=small) / 2, ty1 + 56), t, font=small, fill=OCHRE)
    # return loop
    ly = ty1 + 190
    lx0, lx1 = tx0 - 30, tx1 + 30
    d.line([lx1, ty1 - 5, lx1, ly], fill=INK, width=6)
    d.line([lx1, ly, lx0, ly], fill=INK, width=6)
    d.line([lx0, ly, lx0, ty1 + 22], fill=INK, width=6)
    d.polygon([(lx0, ty1 - 2), (lx0 - 14, ty1 + 24), (lx0 + 14, ty1 + 24)], fill=INK)
    # amplifier box
    bw, bh = 340, 80
    bx = (lx0 + lx1) / 2 - bw / 2
    d.rectangle([bx, ly - bh / 2, bx + bw, ly + bh / 2], fill=k.get("BG", (243, 238, 227)), outline=OCHRE, width=5)
    t = "BOOST & RESEND"
    d.text((bx + bw / 2 - d.textlength(t, font=lab) / 2, ly - 18), t, font=lab, fill=INK)
