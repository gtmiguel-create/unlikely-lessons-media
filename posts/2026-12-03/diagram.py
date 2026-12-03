def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    lab, small, big = k["sans"](34, 600), k["sans"](30, 400), k["serif"](46)
    cy = y0 + (y1 - y0) // 2 - 20
    # timeline
    d.line([x0 + 10, cy, x1 - 10, cy], fill=INK, width=6)
    pts = [(x0 + 10, "Day 1", "Costs paid"), (x0 + (x1 - x0) * 0.38, "Month 12", "Earliest sale"),
           (x1 - 10, "Month 24–36", "Often sold")]
    for i, (x, t, s) in enumerate(pts):
        x = int(x)
        d.ellipse([x - 14, cy - 14, x + 14, cy + 14], fill=OCHRE if i == 0 else INK)
        anchor = "la" if i == 0 else ("ra" if i == 2 else "ma")
        d.text((x, cy + 34), t, font=lab, fill=INK, anchor=anchor)
        d.text((x, cy + 82), s, font=small, fill=MUTED, anchor=anchor)
    # the wait bracket
    by = cy - 70
    d.line([x0 + 10, by, x1 - 10, by], fill=MUTED, width=3)
    d.line([x0 + 10, by, x0 + 10, by + 22], fill=MUTED, width=3)
    d.line([x1 - 10, by, x1 - 10, by + 22], fill=MUTED, width=3)
    d.text(((x0 + x1) // 2, by - 16), "The wait: no income", font=big, fill=INK, anchor="md")
    # loan arrow
    ay = cy + 180
    d.rectangle([x0 + 10, ay, x0 + 10 + 330, ay + 64], fill=OCHRE)
    d.text((x0 + 30, ay + 32), "Bank loan", font=lab, fill=k["CREAM"], anchor="lm")
    d.text((x0 + 370, ay + 32), "60–80% of the value, up front", font=small, fill=INK, anchor="lm")
