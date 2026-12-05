def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, WATER, MUTED = k["INK"], k["OCHRE"], k["WATER"], k["MUTED"]
    lab = k["sans"](28, 600)
    small = k["sans"](24, 400)
    ROAD = (120, 120, 118)
    RUB = (60, 60, 64)
    GLASS = (235, 240, 242)
    gap = 60
    pw = (x1 - x0 - gap) // 2
    h = y1 - y0
    road_y = y0 + int(h * 0.55)

    def panel(px, pressed, title, note):
        cx = px + pw // 2
        tw = d.textlength(title, font=lab)
        d.text((cx - tw / 2, y0 + 10), title, font=lab, fill=INK)
        # road surface
        d.rectangle([px, road_y, px + pw, road_y + 150], fill=ROAD)
        # housing cut into road
        hw = 300
        d.rectangle([cx - hw // 2, road_y - 2, cx + hw // 2, road_y + 120], fill=(80, 80, 80), outline=INK, width=3)
        # water pool
        d.rectangle([cx - hw // 2 + 6, road_y + 80, cx + hw // 2 - 6, road_y + 116], fill=WATER)
        drop = 60 if pressed else 0
        # rubber pad
        top = road_y - 60 + drop
        d.rounded_rectangle([cx - 120, top, cx + 120, road_y + 70], radius=30, fill=RUB)
        # lenses
        for lx in (cx - 55, cx + 55):
            d.ellipse([lx - 26, top + 6, lx + 26, top + 58], fill=GLASS, outline=INK, width=3)
        if pressed:
            # tyre (lower part only)
            d.rounded_rectangle([cx - 190, road_y - 150, cx + 190, road_y + 2], radius=60, fill=INK)
            for i in range(-3, 4):
                tx = cx + i * 48
                d.line([tx, road_y - 130, tx, road_y - 20], fill=(70, 74, 80), width=6)
            d.text((cx - d.textlength("TYRE", font=small) / 2, road_y - 210), "TYRE", font=small, fill=MUTED)
            d.line([cx, road_y - 176, cx, road_y - 158], fill=MUTED, width=3)
            # splash
            for sx, sgn in ((cx - 205, -1), (cx + 205, 1)):
                for i in range(3):
                    x = sx + sgn * i * 18
                    d.ellipse([x - 7, road_y - 30 - i * 14, x + 7, road_y - 16 - i * 14], fill=WATER)
        else:
            # headlight beam in and straight back
            by = top + 32
            ax, ay = px + 10, by - 130
            bx, bay = cx - 82, by - 6
            d.line([ax, ay, bx, bay], fill=OCHRE, width=6)
            d.polygon([(bx, bay), (bx - 26, bay - 4), (bx - 10, bay - 24)], fill=OCHRE)
            d.line([bx - 6, bay + 26, ax - 4, ay + 34], fill=OCHRE, width=6)
            d.polygon([(ax - 4, ay + 34), (ax + 22, ay + 36), (ax + 8, ay + 56)], fill=OCHRE)
            d.text((px + 6, ay - 44), "light in, light back", font=small, fill=OCHRE)
        nw = d.textlength(note, font=small)
        d.text((cx - nw / 2, road_y + 166), note, font=small, fill=MUTED)

    panel(x0, False, "AT REST", "lenses catch headlights")
    panel(x0 + pw + gap, True, "TYRE ON TOP", "rubber wipes, water rinses")
