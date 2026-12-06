def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    lab = k["sans"](30, 700)
    small = k["sans"](24, 400)
    FR = (222, 214, 196)
    ES = (236, 206, 160)
    h = y1 - y0
    by = y0 + int(h * 0.72)  # border line
    # France (top) and Spain (bottom)
    d.rectangle([x0, y0, x1, by], fill=FR)
    pts = []
    import math
    for i in range(0, 61):
        x = x0 + (x1 - x0) * i / 60
        pts.append((x, by + 12 * math.sin(i / 4.0)))
    d.polygon([(x0, y1)] + pts + [(x1, y1)], fill=ES)
    d.line(pts, fill=INK, width=4)
    d.rectangle([x0, y0, x1, y1], outline=INK, width=3)
    d.text((x0 + 24, y0 + 20), "FRANCE", font=lab, fill=INK)
    d.text((x0 + 24, y1 - 50), "SPAIN", font=lab, fill=INK)
    # Llívia enclave
    cx, cy = x0 + int((x1 - x0) * 0.62), y0 + int(h * 0.36)
    rx, ry = 105, 62
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=ES, outline=INK, width=4)
    tw = d.textlength("LLÍVIA", font=lab)
    d.text((cx - tw / 2, cy - 18), "LLÍVIA", font=lab, fill=INK)
    # road from enclave to Spain through France
    rx0 = cx - 40
    y = cy + ry
    while y < by - 4:
        d.line([rx0, y, rx0, min(y + 16, by - 4)], fill=OCHRE, width=8)
        y += 28
    # bracket + label for corridor
    bx = rx0 - 30
    d.line([bx, cy + ry + 6, bx, by - 8], fill=INK, width=3)
    d.line([bx, cy + ry + 6, bx + 12, cy + ry + 6], fill=INK, width=3)
    d.line([bx, by - 8, bx + 12, by - 8], fill=INK, width=3)
    t1, t2 = "road across", "~1.6 km of France"
    ly = (cy + ry + by) / 2 - 30
    d.text((bx - 20 - d.textlength(t2, font=small), ly), t1, font=small, fill=INK)
    d.text((bx - 20 - d.textlength(t2, font=small), ly + 30), t2, font=small, fill=INK)
    # 33 villages hint
    import random
    rnd = random.Random(7)
    placed = 0
    while placed < 33:
        px = rnd.randint(x0 + 30, x1 - 30)
        py = rnd.randint(y0 + 70, by - 30)
        if abs(px - cx) < rx + 40 and abs(py - cy) < ry + 40:
            continue
        if abs(px - rx0) < 260 and cy < py < by:
            continue
        if px < x0 + 200 and py < y0 + 70:
            continue
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=MUTED)
        placed += 1
    note = "• the 33 villages that went to France"
    d.text((x1 - 24 - d.textlength(note, font=small), y0 + 24), note, font=small, fill=MUTED)
