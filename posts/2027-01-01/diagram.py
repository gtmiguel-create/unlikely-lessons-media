def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED, CREAM = k["INK"], k["OCHRE"], k["MUTED"], k["CREAM"]
    lab = k["sans"](30, 600)
    yr = k["sans"](28, 600)
    note = k["sans"](24, 400)
    big = k["serif"](40, italic=True)
    L, R = x0 + 40, x1 - 40
    y_start, y_end = 1931, 2080

    def X(y):
        return L + (R - L) * (y - y_start) / (y_end - y_start)

    def bar(y, label, free_year, col, tag):
        h = 70
        d.text((L, y - 48), label, font=lab, fill=INK)
        d.rounded_rectangle([L, y, X(free_year), y + h], radius=12, fill=MUTED)
        d.rounded_rectangle([X(free_year), y, R, y + h], radius=12, fill=col)
        d.text((L + 18, y + 20), "protected", font=note, fill=CREAM)
        d.text((X(free_year) + 16, y + 20), "free", font=note, fill=CREAM)
        fx = X(free_year)
        d.line([fx, y - 10, fx, y + h + 10], fill=INK, width=4)
        tw = d.textlength(tag, font=big)
        tx = min(max(fx - tw / 2, L), R - tw)
        d.text((tx, y + h + 14), tag, font=big, fill=col)

    top = y0 + 70
    bar(top, "United States: 95 years from 1931", 2026, OCHRE, "free in 2027")
    bar(top + 230, "Spain and the EU: life + 70 years", 2059, OCHRE, "free in 2060")

    # axis
    ay = top + 470
    d.line([L, ay, R, ay], fill=INK, width=4)
    for y, t in ((1931, "1931"), (1989, "1989: Dalí dies"), (2027, "2027"), (2060, "2060")):
        x = X(y)
        d.line([x, ay - 12, x, ay + 12], fill=INK, width=4)
        tw = d.textlength(t, font=yr)
        tx = min(max(x - tw / 2, L), R - tw)
        d.text((tx, ay + 20), t, font=yr, fill=INK)
