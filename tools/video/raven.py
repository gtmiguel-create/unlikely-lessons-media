"""Corvo — personagem da Unlikely Lessons, desenhado em vetor (cairo).

draw_raven(ctx, x, y, s, mouth=0..1, blink=0..1, tilt=rad, look=(-1..1, -1..1), bob=px)
Origem (x, y) = ponto entre as patas, em cima do poleiro. s = escala (1 ≈ 520 px de altura).
"""
import math

import cairo

INK = (0x1B / 255, 0x24 / 255, 0x30 / 255)
CREAM = (0xF3 / 255, 0xEE / 255, 0xE3 / 255)
OCHRE = (0xC8 / 255, 0x86 / 255, 0x2A / 255)

BODY = (0.075, 0.090, 0.115)       # preto-azulado
WING = (0.045, 0.055, 0.075)
SHEEN = (0.30, 0.40, 0.55)         # brilho azul das penas
BEAK = (0.17, 0.19, 0.23)
BEAK_HI = (0.36, 0.39, 0.45)
LEG = (0.20, 0.21, 0.24)


def _rgb(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], a)


def books(ctx, x, y, s):
    """Pilha de três livros (o poleiro). Topo da pilha em y."""
    specs = [  # (largura, altura, cor, deslocamento x)
        (300, 46, OCHRE, -10),
        (330, 52, CREAM, 8),
        (290, 44, (0.28, 0.36, 0.48), -4),
    ]
    cy = y
    for w, h, col, dx in specs:
        w, h, dx = w * s, h * s, dx * s
        x0 = x - w / 2 + dx
        ctx.rectangle(x0, cy, w, h)
        _rgb(ctx, col)
        ctx.fill()
        # páginas
        ctx.rectangle(x0 + w - 18 * s, cy + 7 * s, 12 * s, h - 14 * s)
        _rgb(ctx, CREAM if col != CREAM else (0.85, 0.80, 0.70))
        ctx.fill()
        # lombada
        ctx.rectangle(x0 + 26 * s, cy + 9 * s, 70 * s, 6 * s)
        _rgb(ctx, INK, 0.35)
        ctx.fill()
        cy += h


def draw_raven(ctx, x, y, s=1.0, mouth=0.0, blink=0.0, tilt=0.0, look=(0.0, 0.0), bob=0.0):
    ctx.save()
    ctx.translate(x, y + bob)
    ctx.scale(s, s)

    # ---- cauda (leque curto, por trás)
    for ang, ln in ((2.25, 140), (2.5, 160), (2.75, 140)):
        ctx.save()
        ctx.translate(-55, -55)
        ctx.rotate(ang)
        ctx.move_to(0, -16)
        ctx.curve_to(ln * 0.5, -24, ln, -14, ln + 12, 0)
        ctx.curve_to(ln, 14, ln * 0.5, 24, 0, 16)
        ctx.close_path()
        _rgb(ctx, WING)
        ctx.fill_preserve()
        _rgb(ctx, SHEEN, 0.35)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.restore()

    # ---- patas
    _rgb(ctx, LEG)
    ctx.set_line_width(9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lx in (-18, 26):
        ctx.move_to(lx, -55)
        ctx.line_to(lx + 4, 0)
        ctx.stroke()
        for dx in (-22, 0, 22):
            ctx.move_to(lx + 4, 0)
            ctx.line_to(lx + 4 + dx, 4)
            ctx.stroke()

    # ---- silhueta: primeiro o contorno de luz de corpo e cabeça, depois os preenchimentos
    def body_path():
        ctx.move_to(95, -250)
        ctx.curve_to(150, -200, 140, -90, 90, -50)
        ctx.curve_to(40, -15, -40, -20, -80, -50)
        ctx.curve_to(-120, -90, -90, -200, -20, -250)
        ctx.curve_to(20, -275, 70, -270, 95, -250)
        ctx.close_path()

    def head_xf():
        ctx.translate(60, -255)
        ctx.rotate(tilt)

    _rgb(ctx, SHEEN, 0.55)
    ctx.set_line_width(8)
    body_path()
    ctx.stroke()
    ctx.save()
    head_xf()
    ctx.arc(0, -55, 78, 0, 2 * math.pi)
    ctx.stroke()
    ctx.restore()

    # ---- corpo
    ctx.move_to(95, -250)
    ctx.curve_to(150, -200, 140, -90, 90, -50)
    ctx.curve_to(40, -15, -40, -20, -80, -50)
    ctx.curve_to(-120, -90, -90, -200, -20, -250)
    ctx.curve_to(20, -275, 70, -270, 95, -250)
    ctx.close_path()
    _rgb(ctx, BODY)
    ctx.fill()

    # ---- asa (com recortes de penas)
    ctx.move_to(-5, -215)
    ctx.curve_to(60, -200, 80, -120, 40, -70)
    ctx.line_to(10, -40)
    ctx.line_to(-5, -62)
    ctx.line_to(-30, -35)
    ctx.line_to(-45, -60)
    ctx.line_to(-80, -40)
    ctx.curve_to(-110, -90, -80, -190, -5, -215)
    ctx.close_path()
    _rgb(ctx, WING)
    ctx.fill_preserve()
    _rgb(ctx, SHEEN, 0.35)
    ctx.set_line_width(3)
    ctx.stroke()
    # brilhos da asa
    _rgb(ctx, SHEEN, 0.45)
    ctx.set_line_width(4)
    for k in range(3):
        ctx.move_to(-60 + k * 22, -165 + k * 18)
        ctx.curve_to(-30 + k * 22, -150 + k * 18, 0 + k * 18, -125 + k * 14, 15 + k * 12, -100 + k * 12)
        ctx.stroke()

    # pescoço
    ctx.move_to(10, -265)
    ctx.curve_to(20, -300, 110, -300, 120, -250)
    ctx.line_to(100, -200)
    ctx.line_to(20, -210)
    ctx.close_path()
    _rgb(ctx, BODY)
    ctx.fill()

    # ---- cabeça (roda com tilt à volta do pescoço)
    ctx.save()
    ctx.translate(60, -255)
    ctx.rotate(tilt)

    # penas eriçadas da garganta (característica do corvo)
    ctx.move_to(40, -20)
    for i, (px, py) in enumerate([(70, 30), (55, 15), (48, 48), (30, 22), (20, 55), (5, 20)]):
        ctx.line_to(px, py)
    ctx.line_to(-10, 0)
    ctx.close_path()
    _rgb(ctx, BODY)
    ctx.fill()

    # cabeça
    ctx.arc(0, -55, 78, 0, 2 * math.pi)
    _rgb(ctx, BODY)
    ctx.fill()

    # pena-assinatura ocre: uma pena fina que curva para trás
    ctx.move_to(-6, -130)
    ctx.curve_to(-30, -168, -70, -176, -96, -160)
    ctx.curve_to(-70, -160, -38, -150, -22, -124)
    ctx.close_path()
    _rgb(ctx, OCHRE)
    ctx.fill()

    # bico inferior (roda com a boca)
    ctx.save()
    ctx.translate(60, -38)
    ctx.rotate(0.42 * mouth)
    ctx.move_to(0, 0)
    ctx.curve_to(50, 4, 100, 6, 128, 2)
    ctx.curve_to(100, 18, 40, 24, 0, 18)
    ctx.close_path()
    _rgb(ctx, BEAK)
    ctx.fill()
    ctx.restore()

    # interior da boca
    if mouth > 0.05:
        ctx.save()
        ctx.translate(60, -38)
        ctx.move_to(4, -2)
        ctx.line_to(100, -4)
        ctx.line_to(100 * math.cos(0.42 * mouth), 100 * math.sin(0.42 * mouth))
        ctx.close_path()
        ctx.set_source_rgb(0.45, 0.16, 0.18)
        ctx.fill()
        ctx.restore()

    # bico superior (grande, ligeiramente curvo — corvo, não gralha)
    ctx.move_to(52, -78)
    ctx.curve_to(110, -82, 170, -62, 196, -36)
    ctx.curve_to(186, -34, 178, -36, 170, -38)
    ctx.curve_to(130, -40, 90, -40, 58, -34)
    ctx.curve_to(48, -50, 46, -66, 52, -78)
    ctx.close_path()
    _rgb(ctx, BEAK)
    ctx.fill()
    ctx.move_to(70, -72)
    ctx.curve_to(115, -74, 150, -62, 176, -46)
    _rgb(ctx, BEAK_HI, 0.8)
    ctx.set_line_width(4)
    ctx.stroke()

    # olho
    ex, ey = 18, -72
    ctx.arc(ex, ey, 26, 0, 2 * math.pi)
    _rgb(ctx, CREAM)
    ctx.fill()
    lx, ly = look
    ix, iy = ex + 6 + 7 * lx, ey + 5 * ly
    ctx.arc(ix, iy, 16, 0, 2 * math.pi)
    _rgb(ctx, OCHRE)
    ctx.fill()
    ctx.arc(ix + 1, iy, 9, 0, 2 * math.pi)
    ctx.set_source_rgb(0.03, 0.03, 0.04)
    ctx.fill()
    ctx.arc(ix + 5, iy - 5, 3.5, 0, 2 * math.pi)
    _rgb(ctx, CREAM)
    ctx.fill()

    # pálpebra (piscar)
    if blink > 0.01:
        ctx.save()
        ctx.arc(ex, ey, 27, 0, 2 * math.pi)
        ctx.clip()
        h = 56 * blink
        ctx.rectangle(ex - 30, ey - 30, 60, h)
        _rgb(ctx, BODY)
        ctx.fill()
        ctx.restore()
    # sobrancelha (dá expressão)
    ctx.move_to(-8, -104)
    ctx.curve_to(10, -112, 32, -110, 46, -100)
    _rgb(ctx, WING)
    ctx.set_line_width(9)
    ctx.stroke()

    ctx.restore()  # cabeça
    ctx.restore()


if __name__ == "__main__":
    import sys
    W, H = 1500, 700
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(*INK)
    ctx.paint()
    poses = [dict(), dict(mouth=1.0), dict(blink=1.0), dict(tilt=-0.15, look=(1, -1), mouth=0.5)]
    for i, p in enumerate(poses):
        cx = 190 + i * 370
        books(ctx, cx, 560, 0.8)
        draw_raven(ctx, cx, 560, 0.8, **p)
    surf.write_to_png(sys.argv[1] if len(sys.argv) > 1 else "poses.png")
