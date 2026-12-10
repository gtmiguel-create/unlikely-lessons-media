def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    lab = k["sans"](30, 700)
    num = k["sans"](36, 500)
    small = k["sans"](30, 600)
    bx0 = x0 + 40
    bx1 = x1 - 40
    bw = bx1 - bx0
    bh = 96
    total = 2 * (36 + bh) + 70 + 60
    top = y0 + max(0, (y1 - y0 - total) // 2)
    # bar 1: what the giver paid
    d.text((bx0, top), "WHAT THE GIVER PAID", font=lab, fill=MUTED)
    t1 = top + 46
    d.rectangle([bx0, t1, bx1, t1 + bh], fill=INK)
    s = "$100"
    d.text((bx1 - 20 - d.textlength(s, font=num), t1 + 26), s, font=num, fill=(243, 238, 227))
    # bar 2: what it was worth to the recipient
    t2 = t1 + bh + 70
    d.text((bx0, t2), "WHAT IT WAS WORTH TO YOU", font=lab, fill=MUTED)
    t2b = t2 + 46
    a = bx0 + int(bw * 0.67)
    b = bx0 + int(bw * 0.90)
    d.rectangle([bx0, t2b, a, t2b + bh], fill=INK)
    # uncertain zone 67-90, lost zone after
    for xx in range(a, b, 14):
        d.line([xx, t2b + bh, min(xx + 30, b), t2b], fill=OCHRE, width=4)
    d.rectangle([a, t2b, b, t2b + bh], outline=OCHRE, width=3)
    d.rectangle([b, t2b, bx1, t2b + bh], outline=MUTED, width=2)
    s = "$67–90"
    d.text((bx0 + 20, t2b + 26), s, font=num, fill=(243, 238, 227))
    note = "Lost: a tenth to a third of the price"
    d.text((bx0, t2b + bh + 26), note, font=small, fill=OCHRE)
