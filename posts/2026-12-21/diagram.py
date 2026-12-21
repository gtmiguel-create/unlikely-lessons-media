import math, datetime as dt

def sun(day, lat=40.0):
    # NOAA approximation, longitude 0, times in mean clock hours
    doy = day.timetuple().tm_yday
    g = 2 * math.pi / 365 * (doy - 1)
    eot = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                    - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    decl = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g)
            + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    la = math.radians(lat)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(la) * math.cos(decl))
                                - math.tan(la) * math.tan(decl)))
    noon = 720 - eot
    return noon - 4 * ha, noon + 4 * ha

def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    lab = k["sans"](28, 700)
    small = k["sans"](24, 500)
    start = dt.date(2026, 11, 20)
    days = [start + dt.timedelta(i) for i in range(62)]
    rises = [sun(x)[0] for x in days]
    sets = [sun(x)[1] for x in days]
    gx0, gx1 = x0 + 20, x1 - 20
    ph = (y1 - y0 - 200) // 2
    panels = [("SUNSET", sets, y0 + 40, min), ("SUNRISE", rises, y0 + 160 + ph, max)]
    def X(i):
        return gx0 + (gx1 - gx0) * i / (len(days) - 1)
    sol = (dt.date(2026, 12, 21) - start).days
    for name, vals, top, pick in panels:
        lo, hi = min(vals), max(vals)
        bot = top + ph
        def Y(v):
            return bot - 20 - (bot - top - 60) * (v - lo) / (hi - lo)
        d.text((gx0, top - 36), name, font=lab, fill=INK)
        if pick is min:
            n2 = "at 40°N"
            d.text((gx1 - d.textlength(n2, font=small), top - 34), n2, font=small, fill=MUTED)
        d.line([gx0, bot, gx1, bot], fill=MUTED, width=2)
        pts = [(X(i), Y(v)) for i, v in enumerate(vals)]
        d.line(pts, fill=INK, width=6, joint="curve")
        j = vals.index(pick(vals))
        cx, cy = pts[j]
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=OCHRE, outline=INK, width=3)
        word = "earliest" if pick is min else "latest"
        t = word + " · about " + ("8 Dec" if pick is min else "5 Jan")
        tw = d.textlength(t, font=small)
        tx = min(max(cx - tw / 2, gx0), gx1 - tw)
        ty = cy + 22 if pick is min else cy - 52
        d.text((tx, ty), t, font=small, fill=OCHRE)
        sx = X(sol)
        for yy in range(int(top), int(bot), 18):
            d.line([sx, yy, sx, yy + 9], fill=MUTED, width=3)
    t = "shortest day · 21 Dec"
    tw = d.textlength(t, font=small)
    d.text((X(sol) - tw / 2, y1 - 34), t, font=small, fill=MUTED)
