import random


def draw(d, box, k):
    x0, y0, x1, y1 = box
    INK, OCHRE, MUTED = k["INK"], k["OCHRE"], k["MUTED"]
    GREEN = (110, 140, 80)
    lab = k["sans"](28, 700)
    small = k["sans"](24, 400)
    w = x1 - x0
    h = y1 - y0
    pw = int(w * 0.27)
    ph = min(300, h - 140)
    top = y0 + (h - ph) // 2 - 10
    panels = [x0, x0 + (w - pw) // 2, x1 - pw]

    def centred(text, font, cx, y, fill):
        tw = d.textlength(text, font=font)
        d.text((cx - tw / 2, y), text, font=font, fill=fill)

    titles = ["ALONE", "TOUCHED", "CROWDED"]
    notes = [["green, avoids", "others"], ["serotonin", "about triples"], ["seeks others,", "can swarm"]]
    for i, px in enumerate(panels):
        d.rectangle([px, top, px + pw, top + ph], outline=INK, width=4)
        cx = px + pw // 2
        centred(titles[i], lab, cx, top - 44, INK)
        for j, line in enumerate(notes[i]):
            centred(line, small, cx, top + ph + 14 + j * 30, MUTED)
    # panel 1: one green dot
    cx, cy = panels[0] + pw // 2, top + ph // 2
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=GREEN, outline=INK, width=3)
    # panel 2: one dot with touch marks on one side, plus up arrow
    cx = panels[1] + pw // 2
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=OCHRE, outline=INK, width=3)
    for dy in (-30, 0, 30):
        d.line([cx - 80, cy + dy, cx - 40, cy + dy // 2], fill=INK, width=4)
    ax = cx + 62
    d.line([ax, cy + 50, ax, cy - 40], fill=OCHRE, width=7)
    d.polygon([(ax - 16, cy - 36), (ax + 16, cy - 36), (ax, cy - 62)], fill=OCHRE)
    # panel 3: many dots
    rnd = random.Random(7)
    px = panels[2]
    placed = []
    tries = 0
    while len(placed) < 30 and tries < 5000:
        tries += 1
        x = rnd.randint(px + 24, px + pw - 24)
        y = rnd.randint(top + 24, top + ph - 24)
        if any((x - a) ** 2 + (y - b) ** 2 < 30 ** 2 for a, b in placed):
            continue
        placed.append((x, y))
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=OCHRE, outline=INK, width=2)
    # arrows between panels
    for a, b in ((panels[0] + pw, panels[1]), (panels[1] + pw, panels[2])):
        ya = top + ph // 2
        d.line([a + 10, ya, b - 22, ya], fill=INK, width=5)
        d.polygon([(b - 8, ya), (b - 26, ya - 11), (b - 26, ya + 11)], fill=INK)
