def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    RED = (170, 70, 55)
    head = k["sans"](26, 700)
    row = k["sans"](32, 400)
    rows = [
        ("Horns covered in skin", True),
        ("Deer-like body", True),
        ("Cloven hooves", True),
        ("Bright, patterned coat", True),
        ("Gentle nature", True),
        ("One horn", False),
    ]
    rh = 70
    total = 50 + rh * len(rows)
    top = y0 + max(0, (y1 - y0 - total) // 2)
    left = x0 + 40
    colx = x1 - 140
    d.text((left, top), "A QILIN SHOULD HAVE...", font=head, fill=MUTED)
    tw = d.textlength("GIRAFFE", font=head)
    d.text((colx - tw / 2 + 20, top), "GIRAFFE", font=head, fill=MUTED)
    y = top + 50
    for label, ok in rows:
        d.line([left, y, x1 - 40, y], fill=INK, width=2)
        d.text((left, y + 16), label, font=row, fill=INK)
        cx, cy = colx + 20, y + rh // 2
        if ok:
            d.line([cx - 18, cy, cx - 4, cy + 14], fill=OCHRE, width=7)
            d.line([cx - 4, cy + 14, cx + 22, cy - 16], fill=OCHRE, width=7)
        else:
            d.line([cx - 16, cy - 16, cx + 16, cy + 16], fill=RED, width=7)
            d.line([cx - 16, cy + 16, cx + 16, cy - 16], fill=RED, width=7)
            nt = "(it has two)"
            d.text((left + d.textlength(label, font=row) + 16, y + 22), nt, font=k["sans"](26, 400), fill=MUTED)
        y += rh
    d.line([left, y, x1 - 40, y], fill=INK, width=2)
