def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, WATER, OCHRE, MUTED = k["INK"], k["WATER"], k["OCHRE"], k["MUTED"]
    lab = k["sans"](32, 600)
    quote = k["serif"](40, italic=True)
    note = k["sans"](26, 400)
    w = x1 - x0
    top = y0 + 30
    rows = [
        ("18-year-olds, looking ahead", "\u201cI'll change a little.\u201d", WATER, 0.28),
        ("28-year-olds, looking back", "\u201cI changed a lot.\u201d", OCHRE, 0.92),
    ]
    y = top
    for title, q, col, frac in rows:
        d.text((x0, y), title, font=lab, fill=INK)
        y += 52
        d.rounded_rectangle([x0, y, x0 + int(w * frac), y + 44], radius=8, fill=col)
        y += 60
        d.text((x0, y), q, font=quote, fill=col)
        y += 90
    d.line([x0, y, x1, y], fill=MUTED, width=2)
    d.text((x0, y + 16), "Same ten years of life. Illustration, not the study's data.", font=note, fill=MUTED)
