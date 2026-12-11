def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, CREAM, MUTED = k["INK"], k["OCHRE"], k["CREAM"], k["MUTED"]
    lab = k["sans"](26, 600)
    small = k["sans"](24, 400)
    cx = (x0 + x1) // 2 + 90
    cy = (y0 + y1) // 2 + 10
    fw, fh = 150, 200
    # light source, upper left
    lx, ly = x0 + 70, y0 + 40
    d.ellipse([lx - 34, ly - 34, lx + 34, ly + 34], fill=OCHRE, outline=INK, width=4)
    d.text((lx - 40, ly + 46), "LIGHT", font=lab, fill=INK)
    # rays
    for dy in (-30, 20, 70):
        d.line([lx + 44, ly + 14 + dy // 3, cx - fw - 8, cy - 60 + dy], fill=OCHRE, width=4)
    # face: lit half (cream) and shadow half (ink)
    face = [cx - fw, cy - fh, cx + fw, cy + fh]
    d.ellipse(face, fill=(250, 246, 238), outline=INK, width=5)
    d.chord(face, -90, 90, fill=(70, 76, 86), outline=INK, width=5)
    # Rembrandt triangle on shadow cheek
    tri = [(cx + 8, cy + 2), (cx + 92, cy + 2), (cx + 8, cy + 92)]
    d.polygon(tri, fill=OCHRE)
    # eyes
    d.ellipse([cx - 92, cy - 50, cx - 42, cy - 26], outline=INK, width=4)
    d.ellipse([cx + 42, cy - 50, cx + 92, cy - 26], outline=CREAM, width=4)
    # nose and mouth
    d.line([cx - 6, cy - 30, cx - 26, cy + 50, cx + 4, cy + 56], fill=INK, width=4)
    d.line([cx - 50, cy + 110, cx + 50, cy + 110], fill=CREAM, width=4)
    d.line([cx - 50, cy + 110, cx, cy + 110], fill=INK, width=4)
    # label for triangle
    tx = cx + fw + 30
    d.line([cx + 70, cy + 30, tx - 8, cy + 120], fill=INK, width=3)
    d.text((tx - 20, cy + 126), "the triangle", font=lab, fill=INK)
