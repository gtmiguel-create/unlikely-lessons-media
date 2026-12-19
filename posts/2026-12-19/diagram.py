import math


def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    RED, GREEN = (178, 52, 40), (58, 128, 78)
    lab = k["sans"](36, 700)
    small = k["sans"](24, 400)
    h = y1 - y0
    top = y0 + 40
    base = y1 - 70
    arm = 190

    def post(cx, angle, lamp, label, note):
        # pillar
        d.rectangle([cx - 15, top + 10, cx + 15, base], fill=INK)
        d.rectangle([cx - 50, base, cx + 50, base + 16], fill=INK)
        # lamp box
        d.rectangle([cx - 40, top + 160, cx + 40, top + 240], fill=INK)
        d.ellipse([cx - 26, top + 174, cx + 26, top + 226], fill=lamp)
        # arms, pivoting near the top
        py = top + 10
        a = math.radians(angle)
        for s in (-1, 1):
            ex = cx + s * arm * math.cos(a)
            ey = py + arm * math.sin(a)
            d.line([cx, py, ex, ey], fill=RED, width=28)
        d.ellipse([cx - 14, py - 14, cx + 14, py + 14], fill=OCHRE, outline=INK, width=3)
        tw = d.textlength(label, font=lab)
        d.text((cx - tw / 2, base + 30), label, font=lab, fill=INK)
        for i, ln in enumerate(note):
            tw = d.textlength(ln, font=small)
            d.text((cx - tw / 2, top + 150 + i * 32), ln, font=small, fill=MUTED)

    w = x1 - x0
    post(x0 + w // 4, 0, RED, "STOP", [])
    post(x0 + 3 * w // 4, 45, GREEN, "CAUTION", [])
