def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER = k["INK"], k["OCHRE"], k["WATER"]
    lab = k["sans"](27, 700)
    small = k["sans"](24, 500)
    SAND, CORE = (222, 196, 150), (170, 134, 88)
    h = min(520, y1 - y0)
    top = y0 + max(0, (y1 - y0 - h) // 2)
    base = top + h - 70
    crest = (x0 + 470, top + 140)
    left = (x0 + 20, base)
    right = (x0 + 800, base)

    d.polygon([left, crest, right], fill=SAND)
    core = [(left[0] + 120, base), (crest[0], crest[1] + 75), (right[0] - 95, base)]
    d.polygon(core, fill=CORE)
    d.line(core, fill=INK, width=3)
    d.line([left, crest, right], fill=INK, width=5)
    d.line([x0, base, x1, base], fill=INK, width=5)

    def on_face(t):
        return (crest[0] + (right[0] - crest[0]) * t, crest[1] + (right[1] - crest[1]) * t)

    grains = [on_face(t) for t in (0.3, 0.5, 0.7)]
    for gx, gy in grains:
        d.ellipse([gx - 10, gy - 26, gx + 10, gy - 6], fill=OCHRE, outline=INK, width=2)
    sx, sy = on_face(0.15)
    for r in (40, 75, 110):
        d.arc([sx - r + 20, sy - r - 30, sx + r + 20, sy + r - 30], 250, 340, fill=WATER, width=5)

    # Paris label (right-aligned to the box) pointing at the avalanche
    t1 = "PARIS:"
    t2 = "the sliding grains?"
    w2 = d.textlength(t2, font=lab)
    lx = x1 - w2
    d.text((lx, top + 150), t1, font=lab, fill=OCHRE)
    d.text((lx, top + 186), t2, font=lab, fill=OCHRE)
    gx, gy = grains[2]
    d.line([lx + 60, top + 228, gx + 14, gy - 26], fill=OCHRE, width=4)

    # Caltech label pointing at the buried boundary
    d.text((x0, top), "CALTECH:", font=lab, fill=WATER)
    d.text((x0, top + 36), "the layers inside?", font=lab, fill=WATER)
    bx = core[0][0] + (core[1][0] - core[0][0]) * 0.55
    by = core[0][1] + (core[1][1] - core[0][1]) * 0.55
    d.line([x0 + 120, top + 78, bx, by], fill=WATER, width=4)

    # legend
    ly = base + 22
    d.rectangle([x0, ly, x0 + 34, ly + 28], fill=SAND, outline=INK, width=2)
    d.text((x0 + 48, ly), "loose dry sand", font=small, fill=INK)
    lx2 = x0 + 330
    d.rectangle([lx2, ly, lx2 + 34, ly + 28], fill=CORE, outline=INK, width=2)
    d.text((lx2 + 48, ly), "firmer layer below", font=small, fill=INK)
