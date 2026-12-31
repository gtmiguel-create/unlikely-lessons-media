"""Vídeo de teste Unlikely Lessons — 'Great Hanoi Rat Hunt' (1080x1920, 30 fps).

python3 video.py frames 1.0 12.5 ...   -> PNGs de verificação
python3 video.py render                -> out/hanoi.mp4
"""
import math
import os
import re
import subprocess
import sys

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from raven import CREAM, INK, OCHRE, books, draw_raven

W, H, FPS = 1080, 1920, 30
FD = "/home/claude/unlikely-lessons-media/fonts"
OUT = "/home/claude/raven/out"
NAVY2 = (0x24 / 255, 0x32 / 255, 0x46 / 255)
NAVY3 = (0x30 / 255, 0x42 / 255, 0x5C / 255)
RED = (0.72, 0.22, 0.20)


def serif(sz, italic=False):
    return ImageFont.truetype(f"{FD}/DMSerif{'Italic' if italic else ''}.ttf", sz)


def sans(sz, wt=400):
    f = ImageFont.truetype(f"{FD}/Inter.ttf", sz)
    f.set_variation_by_axes([min(32, max(14, sz)), wt])
    return f


def rgb255(c):
    return tuple(int(v * 255) for v in c)


# ------------------------------------------------------------------ guião
SCENES = [
    ("hook", "Hanoi, 1902",
     "In 1902, Hanoi paid people to kill rats. So people started farming them."),
    ("sewers", "Brand-new sewers",
     "Under French rule, the city built new sewers. The rats loved them. And with plague spreading in the region, that was a real threat."),
    ("count", "Paid by the rat",
     "So Hanoi hired rat catchers, paid by the rat. By June, they were killing over ten thousand on some days. One day, more than twenty thousand."),
    ("bounty", "One cent per tail",
     "Then the bounty opened to everyone. One cent per rat. And to avoid piles of dead rats, you only had to hand in the tail."),
    ("maths", "People did the maths",
     "People did the maths. A rat without a tail can still make more rats. And more rats meant more cents."),
    ("farms", "Rat farms",
     "Soon, tailless rats were running around the city. Inspectors found farms breeding rats outside Hanoi. The bounty was scrapped."),
    ("archive", "The cobra effect",
     "Economists call this trap the cobra effect. But it's Hanoi's rats that left the paperwork."),
    ("lesson", "The lesson",
     "The lesson? Pay for proof of a result, and you'll get the proof. Not always the result."),
    ("cta", "",
     "One unlikely story. One lesson. Every day."),
]

LEAD = 0.35   # silêncio no início de cada cena
TAIL = 0.55   # silêncio no fim


def syllables(w):
    return max(1, len(re.findall(r"[aeiouy]+", w.lower().strip(".,?!'"))))


def build_timeline():
    """Estimativa de tempos (sem voz real): devolve cenas com palavras temporizadas."""
    t0 = 0.0
    out = []
    for key, label, text in SCENES:
        words = text.split()
        t = t0 + LEAD
        timed = []
        for w in words:
            d = 0.10 + 0.046 * len(w.strip(".,?!"))
            timed.append((w, t, t + d))
            t += d
            if w.endswith((".", "?", "!")):
                t += 0.32
            elif w.endswith(","):
                t += 0.15
        end = t + TAIL
        out.append(dict(key=key, label=label, text=text, start=t0, end=end, words=timed))
        t0 = end
    return out


TL = build_timeline()
TOTAL = TL[-1]["end"]


def scene_at(t):
    for s in TL:
        if s["start"] <= t < s["end"]:
            return s
    return TL[-1]


def mouth_at(scene, t):
    for w, a, b in scene["words"]:
        if a <= t < b:
            n = syllables(w)
            f = (t - a) / (b - a) * n
            return math.sin(math.pi * (f % 1.0)) ** 0.7
    return 0.0


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


# ------------------------------------------------------------------ desenhos
def rat(ctx, x, y, s, tail=True, flip=False, col=NAVY3, eye=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    if tail:
        ctx.move_to(-60, 5)
        ctx.curve_to(-110, 0, -120, -40, -165, -30)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(7)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.save()
    ctx.scale(1.0, 0.62)
    ctx.arc(0, -10, 70, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgb(*col)
    ctx.fill()
    ctx.move_to(40, -40)
    ctx.line_to(105, -8)
    ctx.line_to(45, 18)
    ctx.close_path()
    ctx.fill()
    ctx.arc(42, -42, 20, 0, 2 * math.pi)
    ctx.fill()
    ctx.arc(42, -42, 10, 0, 2 * math.pi)
    ctx.set_source_rgb(0.55, 0.40, 0.42)
    ctx.fill()
    if eye:
        ctx.arc(68, -18, 6, 0, 2 * math.pi)
        ctx.set_source_rgb(*CREAM)
        ctx.fill()
    ctx.restore()


def coin(ctx, x, y, r):
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source_rgb(*OCHRE)
    ctx.fill()
    ctx.arc(x, y, r * 0.82, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.18)
    ctx.set_line_width(max(3, r * 0.06))
    ctx.stroke()


def arrow(ctx, x0, y0, x1, y1, col=CREAM, a=1.0):
    ctx.set_source_rgba(col[0], col[1], col[2], a)
    ctx.set_line_width(8)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0)
    ctx.line_to(x1 - 20, y1)
    ctx.stroke()
    ctx.move_to(x1, y1)
    ctx.line_to(x1 - 30, y1 - 20)
    ctx.line_to(x1 - 30, y1 + 20)
    ctx.close_path()
    ctx.fill()


# área da ilustração
IX, IY, IW, IH = 90, 430, 900, 600
CX, CY = IX + IW / 2, IY + IH / 2


def illus(ctx, key, lt, dur, texts):
    """Desenha a ilustração da cena (cairo). lt = tempo local. Texto vai para 'texts' (PIL)."""
    if key == "hook":
        rat(ctx, CX - 60, CY + 60, 1.6)
        k = ease((lt - 1.0) / 0.5)
        if k > 0:
            coin(ctx, CX + 230, CY - 120 - 30 * k, 80 * k)
            texts.append(("1¢", CX + 230, CY - 150 - 30 * k + 0, serif(int(90 * k) or 1), rgb255(INK), "mm"))
        k2 = ease((lt - 3.2) / 0.5)
        for i in range(3):
            if k2 > 0:
                rat(ctx, CX - 300 + i * 110, CY + 230, 0.45 * k2, col=NAVY3)
    elif key == "sewers":
        for i, r in enumerate((330, 270, 210)):
            ctx.arc(CX, CY + 200, r, math.pi, 2 * math.pi)
            ctx.set_source_rgb(*(NAVY2 if i % 2 == 0 else (0.09, 0.12, 0.17)))
            ctx.fill()
        ctx.rectangle(CX - 330, CY + 200, 660, 90)
        ctx.set_source_rgb(0.09, 0.12, 0.17)
        ctx.fill()
        ctx.rectangle(CX - 330, CY + 230, 660, 14)
        ctx.set_source_rgba(0.30, 0.42, 0.56, 0.6)
        ctx.fill()
        # bricks
        ctx.set_source_rgba(1, 1, 1, 0.05)
        ctx.set_line_width(3)
        for a in range(0, 180, 15):
            ra = math.radians(180 + a)
            ctx.move_to(CX + 270 * math.cos(ra), CY + 200 + 270 * math.sin(ra))
            ctx.line_to(CX + 330 * math.cos(ra), CY + 200 + 330 * math.sin(ra))
            ctx.stroke()
        eyes = [(-120, 120), (60, 150), (150, 90), (-30, 60), (-180, 180), (100, 190)]
        for i, (ex, ey) in enumerate(eyes):
            if lt > 0.8 + i * 0.45:
                bl = 1.0 if (int((lt + i) * 1.3) % 7) else 0.2
                for dx in (-9, 9):
                    ctx.arc(CX + ex + dx, CY + ey, 6, 0, 2 * math.pi)
                    ctx.set_source_rgba(OCHRE[0], OCHRE[1], OCHRE[2], bl)
                    ctx.fill()
        # rótulo de perigo da peste depois da segunda frase
        if lt > 4.2:
            k = ease((lt - 4.2) / 0.4)
            texts.append(("PLAGUE", CX, IY + 20, sans(54, 800), rgb255(RED) + (int(255 * k),), "mt"))
    elif key == "count":
        # contador
        ws = scene_at(TL_START["count"] + lt)["words"]
        t_ten = next(a for w, a, b in ws if w.startswith("ten")) - TL_START["count"]
        t_twenty = next(a for w, a, b in ws if w == "One") - TL_START["count"]
        t_twenty_end = next(b for w, a, b in ws if w.startswith("twenty")) - TL_START["count"]
        if lt < t_ten:
            n = int(10000 * ease(lt / t_ten) ** 2)
        elif lt < t_twenty:
            n = 10000
        else:
            n = int(10000 + 10000 * ease((lt - t_twenty) / max(0.3, t_twenty_end - t_twenty)))
        texts.append((f"{n:,}", CX, CY - 40, serif(190), rgb255(CREAM), "mm"))
        texts.append(("rats killed in a day", CX, CY + 110, sans(46, 500), rgb255(OCHRE), "mm"))
        for i in range(min(12, n // 1700)):
            rat(ctx, IX + 70 + (i % 6) * 150, CY + 230 + (i // 6) * 70, 0.32, col=NAVY3, eye=False)
    elif key == "bounty":
        coin(ctx, CX - 210, CY, 150)
        texts.append(("1¢", CX - 210, CY - 20, serif(150), rgb255(INK), "mm"))
        k = ease((lt - 2.6) / 0.5)
        if k > 0:
            texts.append(("=", CX, CY - 20, serif(150), rgb255(CREAM) + (int(255 * k),), "mm"))
            ctx.move_to(CX + 110, CY + 40)
            ctx.curve_to(CX + 180, CY - 80, CX + 260, CY + 90, CX + 360, CY - 60)
            ctx.set_source_rgba(0.75, 0.55, 0.57, k)
            ctx.set_line_width(16)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
            texts.append(("one tail", CX + 235, CY + 130, sans(44, 600), rgb255(CREAM) + (int(255 * k),), "mm"))
    elif key == "maths":
        k1, k2, k3 = (ease((lt - a) / 0.4) for a in (1.4, 2.6, 4.2))
        rat(ctx, IX + 150, CY, 0.9, tail=False)
        # cicatriz da cauda
        ctx.arc(IX + 150 - 60, CY + 5, 7, 0, 2 * math.pi)
        ctx.set_source_rgb(*RED)
        ctx.fill()
        texts.append(("no tail", IX + 150, CY + 110, sans(40, 600), rgb255(CREAM), "mt"))
        if k1 > 0:
            arrow(ctx, IX + 270, CY - 10, IX + 400, CY - 10, a=k1)
        for i in range(4):
            if k2 > 0:
                rat(ctx, IX + 470 + (i % 2) * 110, CY - 70 + (i // 2) * 110, 0.38 * k2)
        if k3 > 0:
            arrow(ctx, IX + 640, CY - 10, IX + 760, CY - 10, a=k3)
            for i in range(3):
                coin(ctx, IX + 830, CY + 60 - i * 34, 52 * k3)
    elif key == "farms":
        for r in range(2):
            for c in range(3):
                x = IX + 70 + c * 270
                y = IY + 90 + r * 230
                ctx.rectangle(x, y, 230, 190)
                ctx.set_source_rgb(*NAVY2)
                ctx.fill()
                rat(ctx, x + 115, y + 125, 0.55, tail=False)
                ctx.set_source_rgba(CREAM[0], CREAM[1], CREAM[2], 0.35)
                ctx.set_line_width(4)
                for b in range(1, 6):
                    ctx.move_to(x + b * 38, y)
                    ctx.line_to(x + b * 38, y + 190)
                    ctx.stroke()
                ctx.rectangle(x, y, 230, 190)
                ctx.stroke()
        k = ease((lt - 5.0) / 0.25)
        if k > 0:
            texts.append(("stamp", CX, CY, None, None, k))
    elif key == "archive":
        # pasta de arquivo
        ctx.rectangle(CX - 300, CY - 170, 600, 380)
        ctx.set_source_rgb(*OCHRE)
        ctx.fill()
        ctx.rectangle(CX - 300, CY - 210, 220, 60)
        ctx.fill()
        for i in range(3):
            ctx.rectangle(CX - 260 + i * 14, CY - 150 - i * 10, 520, 300)
            ctx.set_source_rgb(*(CREAM if i == 2 else (0.88, 0.84, 0.75)))
            ctx.fill()
        ctx.set_source_rgba(INK[0], INK[1], INK[2], 0.25)
        ctx.set_line_width(5)
        for ln in range(5):
            ctx.move_to(CX - 200, CY - 60 + ln * 40)
            ctx.line_to(CX + 220 - (ln % 2) * 90, CY - 60 + ln * 40)
            ctx.stroke()
        texts.append(("HANOI · 1902 · RATS", CX + 28, CY - 120, sans(38, 800), rgb255(INK), "mm"))
    elif key == "lesson":
        g = cairo.RadialGradient(CX, CY, 50, CX, CY, 560)
        g.add_color_stop_rgba(0, 1, 0.85, 0.55, 0.10)
        g.add_color_stop_rgba(1, 1, 0.85, 0.55, 0.0)
        ctx.set_source(g)
        ctx.paint()
        k1 = ease((lt - 0.9) / 0.5)
        k2 = ease((lt - 3.6) / 0.5)
        texts.append(("wrap", "Pay for proof of a result, and you'll get the proof.", CY - 150, serif(78), rgb255(CREAM) + (int(255 * k1),)))
        texts.append(("wrap", "Not always the result.", CY + 140, serif(84, True), rgb255(OCHRE) + (int(255 * k2),)))
    elif key == "cta":
        texts.append(("wrap", "One unlikely story.\nOne lesson.\nEvery day.", CY - 140, serif(96), rgb255(CREAM)))
        texts.append(("Follow @unlikely.lessons", CX, CY + 230, sans(48, 700), rgb255(OCHRE), "mm"))


TL_START = {s["key"]: s["start"] for s in TL}


# ------------------------------------------------------------------ texto (PIL)
def draw_texts(img, texts):
    d = ImageDraw.Draw(img, "RGBA")
    for item in texts:
        if item[0] == "wrap":
            _, txt, y, font, fill = item
            lines = []
            for para in txt.split("\n"):
                cur = ""
                for w in para.split():
                    t = (cur + " " + w).strip()
                    if d.textlength(t, font=font) <= IW - 20:
                        cur = t
                    else:
                        lines.append(cur)
                        cur = w
                lines.append(cur)
            lh = int(font.size * 1.18)
            y0 = y - (len(lines) * lh) / 2
            for i, ln in enumerate(lines):
                d.text((W / 2, y0 + i * lh), ln, font=font, fill=fill, anchor="mt")
        elif item[0] == "stamp":
            _, x, y, _, _, k = item
            st = Image.new("RGBA", (860, 190), (0, 0, 0, 0))
            sd = ImageDraw.Draw(st)
            a = int(255 * k)
            sd.rounded_rectangle([6, 6, 854, 184], 18, outline=rgb255(RED) + (a,), width=12)
            sd.text((430, 95), "BOUNTY SCRAPPED", font=sans(70, 800), fill=rgb255(RED) + (a,), anchor="mm")
            sc = 1.6 - 0.6 * k
            st = st.resize((int(860 * sc), int(190 * sc))).rotate(-12, expand=True, resample=Image.BICUBIC)
            img.alpha_composite(st, (int(x - st.width / 2), int(y - st.height / 2)))
        else:
            txt, x, y, font, fill, anchor = item
            if font is None:
                continue
            d.text((x, y), txt, font=font, fill=fill, anchor=anchor)


CAP_FONT = sans(60, 800)


def caption_chunks(scene):
    """Divide as palavras em grupos de até 4 (quebra também na pontuação)."""
    chunks, cur = [], []
    for item in scene["words"]:
        cur.append(item)
        if len(cur) == 4 or item[0].endswith((".", ",", "?", "!")):
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    return chunks


def draw_caption(img, scene, t):
    if scene["key"] in ("cta", "lesson"):
        return
    chunks = caption_chunks(scene)
    active = None
    for ch in chunks:
        if ch[0][1] - 0.05 <= t <= ch[-1][2] + 0.25:
            active = ch
    if active is None:
        return
    d = ImageDraw.Draw(img, "RGBA")
    words = [w for w, a, b in active]
    space = d.textlength(" ", font=CAP_FONT)
    widths = [d.textlength(w, font=CAP_FONT) for w in words]
    total = sum(widths) + space * (len(words) - 1)
    x = W / 2 - total / 2
    y = 1150
    pad = 26
    d.rounded_rectangle([x - pad, y - 52, x + total + pad, y + 52], 22, fill=(10, 14, 20, 190))
    started = [i for i, (w, a, b) in enumerate(active) if a <= t]
    hi = started[-1] if started else -1
    for i, ((w, a, b), wd) in enumerate(zip(active, widths)):
        col = rgb255(OCHRE) if i == hi else rgb255(CREAM)
        d.text((x, y), w, font=CAP_FONT, fill=col, anchor="lm")
        x += wd + space


# ------------------------------------------------------------------ frame
LABEL_FONT = serif(78)
BRAND_FONT = sans(26, 700)


def frame(t):
    sc = scene_at(t)
    lt = t - sc["start"]
    dur = sc["end"] - sc["start"]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(*INK)
    ctx.paint()

    # ilustração com fade de entrada/saída
    a_in = ease(lt / 0.35)
    a_out = 1 - ease((lt - (dur - 0.25)) / 0.25) if sc is not TL[-1] else 1.0
    alpha = min(a_in, a_out)
    texts = []
    ctx.push_group()
    illus(ctx, sc["key"], lt, dur, texts)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(alpha)

    # corvo
    bob = 4 * math.sin(t * 2.1)
    period = 3.7
    ph = (t % period) / period
    blink = 1.0 - abs((ph - 0.97) / 0.03) if ph > 0.94 else 0.0
    blink = max(0.0, blink)
    m = mouth_at(sc, t)
    tilt = -0.06 + 0.05 * math.sin(t * 0.9) + (0.04 if m > 0.2 else 0)
    look = (0.6, -0.2 + 0.3 * math.sin(t * 0.5))
    if sc["key"] in ("lesson", "cta"):
        look = (0.2, 0.0)
    books(ctx, 320, 1600, 0.85)
    draw_raven(ctx, 320, 1600, 0.85, mouth=m, blink=blink, tilt=tilt, look=look, bob=bob)

    img = Image.frombuffer("RGBA", (W, H), surf.get_data(), "raw", "BGRA", 0, 1).copy()
    d = ImageDraw.Draw(img, "RGBA")
    d.text((W / 2, 150), "UNLIKELY LESSONS", font=BRAND_FONT, fill=rgb255(OCHRE), anchor="mm")
    if sc["label"]:
        d.text((W / 2, 300), sc["label"], font=LABEL_FONT, fill=rgb255(CREAM) + (int(255 * alpha),), anchor="mm")
        d.rectangle([W / 2 - 45, 360, W / 2 + 45, 366], fill=rgb255(OCHRE) + (int(255 * alpha),))

    # aplica alpha ao texto da ilustração
    if texts:
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw_texts(layer, texts)
        if alpha < 1:
            r, g, b, a = layer.split()
            a = a.point(lambda v: int(v * alpha))
            layer = Image.merge("RGBA", (r, g, b, a))
        img.alpha_composite(layer)
    draw_caption(img, sc, t)
    return img.convert("RGB")


def render():
    os.makedirs(OUT, exist_ok=True)
    parts = []
    for i, sc in enumerate(TL):
        n0 = round(sc["start"] * FPS)
        n1 = round(sc["end"] * FPS)
        tmp = f"{OUT}/part_{i:02d}.tmp.mp4"
        final = f"{OUT}/part_{i:02d}.mp4"
        p = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
             "-pix_fmt", "yuv420p", tmp],
            stdin=subprocess.PIPE)
        for n in range(n0, n1):
            p.stdin.write(frame(n / FPS).tobytes())
        p.stdin.close()
        if p.wait() == 0:
            os.replace(tmp, final)
        parts.append(final)
        print("scene", i, sc["key"], f"{sc['end'] - sc['start']:.1f}s", flush=True)
    with open(f"{OUT}/list.txt", "w") as f:
        for pth in parts:
            f.write(f"file '{pth}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt",
                    "-c", "copy", f"{OUT}/hanoi.mp4"], check=True)
    print("total", f"{TOTAL:.1f}s")


if __name__ == "__main__":
    if sys.argv[1] == "frames":
        os.makedirs(OUT, exist_ok=True)
        for ts in sys.argv[2:]:
            frame(float(ts)).save(f"{OUT}/f_{ts}.png")
        print(f"total {TOTAL:.1f}s", [(s['key'], round(s['start'], 1)) for s in TL])
    else:
        render()
