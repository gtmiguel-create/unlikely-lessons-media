def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    lab, small = k["sans"](28, 700), k["sans"](26, 400)
    h = y1 - y0
    top = y0 + max(0, (h - 330) // 2)
    shades = [(16, 32, 78), (24, 52, 112), (34, 76, 148), (48, 102, 178),
              None, (104, 152, 214), (140, 180, 228), (178, 206, 240)]
    n = len(shades)
    gap = 14
    sw = (x1 - x0 - 40 - gap * (n - 1)) / n
    sx = x0 + 20
    sy0, sy1 = top + 60, top + 230
    t = "DARKEST  →  LIGHTEST"
    d.text(((x0 + x1) / 2 - d.textlength(t, font=lab) / 2, top), t, font=lab, fill=INK)
    for i, c in enumerate(shades):
        a = sx + i * (sw + gap)
        if c:
            d.rectangle([a, sy0, a + sw, sy1], fill=c)
        else:
            # dashed outline for the blank
            y = sy0
            while y < sy1:
                d.line([a, y, a, min(y + 14, sy1)], fill=OCHRE, width=4)
                d.line([a + sw, y, a + sw, min(y + 14, sy1)], fill=OCHRE, width=4)
                y += 26
            xx = a
            while xx < a + sw:
                d.line([xx, sy0, min(xx + 14, a + sw), sy0], fill=OCHRE, width=4)
                d.line([xx, sy1, min(xx + 14, a + sw), sy1], fill=OCHRE, width=4)
                xx += 26
            q = k["serif"](80, True) if "serif" in k else lab
            d.text((a + sw / 2 - d.textlength("?", font=q) / 2, (sy0 + sy1) / 2 - 50), "?", font=q, fill=OCHRE)
            cx = a + sw / 2
    t = "never seen"
    d.text((cx - d.textlength(t, font=small) / 2, sy1 + 22), t, font=small, fill=OCHRE)
