"""HTML da composição HyperFrames (Hanói, 1902). render(data) -> str."""
import json
import re

W, H = 1080, 1920

RAT = """<symbol id="rat" viewBox="-175 -60 290 110">
  <path d="M-60 5 C-110 0 -120 -40 -165 -30" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" class="tail"/>
  <ellipse cx="0" cy="-6" rx="70" ry="43" fill="currentColor"/>
  <path d="M40 -40 L105 -8 L45 18 Z" fill="currentColor"/>
  <circle cx="42" cy="-42" r="20" fill="currentColor"/><circle cx="42" cy="-42" r="10" fill="#8c6669"/>
  <circle cx="68" cy="-18" r="6" fill="#F3EEE3"/>
</symbol>
<symbol id="ratnt" viewBox="-175 -60 290 110">
  <ellipse cx="0" cy="-6" rx="70" ry="43" fill="currentColor"/>
  <path d="M40 -40 L105 -8 L45 18 Z" fill="currentColor"/>
  <circle cx="42" cy="-42" r="20" fill="currentColor"/><circle cx="42" cy="-42" r="10" fill="#8c6669"/>
  <circle cx="68" cy="-18" r="6" fill="#F3EEE3"/>
  <circle cx="-68" cy="2" r="7" fill="#B8382F"/>
</symbol>
<symbol id="coin" viewBox="-50 -50 100 100">
  <circle r="48" fill="#C8862A"/><circle r="39" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="4"/>
  <text y="15" text-anchor="middle" font-family="DM Serif Display" font-size="44" fill="#1B2430">1¢</text>
</symbol>"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace("'", "&#39;")


def render(d):
    total = d["total"]
    sc = {k: (st, du) for k, _, st, du in d["scenes"]}
    labels = {k: lb for k, lb, _, _ in d["scenes"]}
    cues = d["cues"]

    def L(key, gt):  # tempo global -> local à cena
        return round(gt - sc[key][0], 3)

    html_scenes, js = [], []
    z = 2

    def scene(key, inner, extra_js):
        st, du = sc[key]
        lab = labels[key]
        label_html = f'<div class="label"><span>{esc(lab)}</span><i></i></div>' if lab else ""
        html_scenes.append(
            f'<div id="s-{key}" class="clip scene" data-start="{st}" data-duration="{du}" data-track-index="1" '
            f'data-track-kind="graphics" style="z-index:2"><div class="wrap" id="w-{key}">{label_html}{inner}</div></div>')
        js.append(f"""
  // ---- {key}
  tl.fromTo("#w-{key}", {{opacity:0, y:46, filter:"blur(10px)"}}, {{opacity:1, y:0, filter:"blur(0px)", duration:.45, ease:"power3.out"}}, {st});
  tl.to("#w-{key}", {{opacity:0, y:-30, filter:"blur(8px)", duration:.3, ease:"power2.in"}}, {round(st + du - 0.3, 3)});
""" + extra_js(st))

    # 1 hook
    scene("hook", """
      <div class="big" id="hook-a">In 1902, Hanoi paid people to kill rats.</div>
      <div class="big accent" id="hook-b">So people started<br>farming them.</div>
      <svg class="rats" id="hook-rats" viewBox="0 0 900 220" width="900" height="220">
        <use href="#rat" x="330" y="40" width="290" height="110" color="#30425C" id="hr0"/>
        <use href="#rat" x="60" y="120" width="190" height="72" color="#30425C" class="hr"/>
        <use href="#rat" x="260" y="135" width="190" height="72" color="#30425C" class="hr"/>
        <use href="#rat" x="460" y="125" width="190" height="72" color="#30425C" class="hr"/>
        <use href="#rat" x="660" y="138" width="190" height="72" color="#30425C" class="hr"/>
      </svg>""", lambda st: f"""
  tl.fromTo("#hook-a", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.5, ease:"power3.out"}}, {st + .15});
  tl.fromTo("#hr0", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.6, ease:"power2.out"}}, {st + .5});
  tl.fromTo("#hook-b", {{opacity:0, scale:.92}}, {{opacity:1, scale:1, duration:.45, ease:"back.out(2)"}}, {round(cues['farming'] - .9, 3)});
  tl.fromTo(".hr", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35, stagger:.12, ease:"back.out(2.5)"}}, {round(cues['farming'] - .3, 3)});
""")

    # 2 sewers
    eyes = "".join(
        f'<g class="eye" id="eye{i}"><circle cx="{x - 9}" cy="{y}" r="6"/><circle cx="{x + 9}" cy="{y}" r="6"/></g>'
        for i, (x, y) in enumerate([(330, 330), (510, 360), (600, 300), (420, 270), (270, 390), (550, 400)]))
    bricks = "".join(
        f'<line x1="{450 + 270 * __import__("math").cos(a)}" y1="{420 + 270 * __import__("math").sin(a)}" '
        f'x2="{450 + 330 * __import__("math").cos(a)}" y2="{420 + 330 * __import__("math").sin(a)}"/>'
        for a in [__import__("math").pi + i * __import__("math").pi / 12 for i in range(13)])
    scene("sewers", f"""
      <svg class="ill" id="sewer" viewBox="0 0 900 600" width="900" height="600">
        <path d="M120 420 A330 330 0 0 1 780 420 Z" fill="#243246"/>
        <path d="M180 420 A270 270 0 0 1 720 420 Z" fill="#161E2B"/>
        <g stroke="#ffffff" stroke-opacity=".06" stroke-width="3">{bricks}</g>
        <rect x="120" y="420" width="660" height="90" fill="#161E2B"/>
        <rect id="water" x="120" y="452" width="660" height="14" fill="#2F6F8F" opacity=".7"/>
        <g fill="#C8862A">{eyes}</g>
      </svg>
      <div class="stamp red" id="plague">PLAGUE</div>""", lambda st: f"""
  tl.fromTo("#sewer", {{scale:1}}, {{scale:1.12, duration:{round(sc['sewers'][1], 2)}, ease:"none"}}, {st});
  tl.fromTo(".eye", {{opacity:0}}, {{opacity:1, duration:.2, stagger:.45}}, {st + .8});
  tl.to(".eye", {{opacity:.15, duration:.08, yoyo:true, repeat:1, stagger:.6}}, {st + 4});
  tl.fromTo("#water", {{x:-20}}, {{x:20, duration:1.6, yoyo:true, repeat:5, ease:"sine.inOut"}}, {st});
  tl.fromTo("#plague", {{opacity:0, scale:1.7, rotation:-14}}, {{opacity:1, scale:1, rotation:-8, duration:.25, ease:"power4.in"}}, {round(cues['plague'], 3)});
""")

    # 3 count
    rats = "".join(f'<use href="#rat" x="{20 + (i % 6) * 145}" y="{20 + (i // 6) * 70}" width="150" height="57" color="#30425C" class="cr" id="cr{i}"/>' for i in range(12))
    scene("count", f"""
      <div class="num" id="num">0</div>
      <div class="sub" id="num-sub">rats killed in a day</div>
      <svg class="rats grid" viewBox="0 0 900 170" width="900" height="170">{rats}</svg>""",
          lambda st: f"""
  const cnt = {{v:0}};
  const setN = () => {{ document.getElementById("num").textContent = Math.round(cnt.v).toLocaleString("en-US"); }};
  tl.fromTo(cnt, {{v:0}}, {{v:10000, duration:{round(cues['ten'] + .5 - st - .4, 3)}, ease:"power2.in", onUpdate:setN}}, {st + .4});
  tl.to(cnt, {{v:20000, duration:{round(max(.6, cues['twenty'] + .6 - cues['one_day']), 3)}, ease:"power3.out", onUpdate:setN}}, {round(cues['one_day'], 3)});
  tl.fromTo(".cr", {{opacity:0, scale:.4}}, {{opacity:1, scale:1, duration:.25, stagger:.18, ease:"back.out(3)", transformOrigin:"50% 50%"}}, {st + .6});
  tl.fromTo("#num", {{scale:1}}, {{scale:1.12, duration:.18, yoyo:true, repeat:1, ease:"power2.out"}}, {round(cues['twenty'] + .5, 3)});
""")

    # 4 bounty
    scene("bounty", """
      <svg class="ill" viewBox="0 0 900 600" width="900" height="600">
        <g id="bcoin"><use href="#coin" x="80" y="150" width="300" height="300"/></g>
        <text id="beq" x="450" y="330" text-anchor="middle" font-family="DM Serif Display" font-size="150" fill="#F3EEE3">=</text>
        <path id="btail" d="M560 340 C630 220 710 390 820 240" fill="none" stroke="#C49A9C" stroke-width="18" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>
        <text id="btxt" x="690" y="460" text-anchor="middle" font-family="Inter" font-weight="600" font-size="44" fill="#F3EEE3">one tail</text>
      </svg>""", lambda st: f"""
  tl.fromTo("#bcoin", {{scaleX:0, opacity:0, transformOrigin:"230px 300px"}}, {{scaleX:1, opacity:1, duration:.6, ease:"back.out(2)"}}, {round(cues['cent'] - .2, 3)});
  tl.fromTo("#beq", {{opacity:0}}, {{opacity:1, duration:.3}}, {round(cues['tail'] - 1.6, 3)});
  tl.to("#btail", {{attr:{{"stroke-dashoffset":0}}, duration:.6, ease:"power2.out"}}, {round(cues['tail'] - 1.3, 3)});
  tl.fromTo("#btxt", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {round(cues['tail'] - .7, 3)});
""")

    # 5 maths
    babies = "".join(f'<use href="#rat" x="{470 + (i % 2) * 120}" y="{200 + (i // 2) * 120}" width="140" height="53" color="#30425C" class="baby"/>' for i in range(4))
    coins = "".join(f'<use href="#coin" x="790" y="{330 - i * 42}" width="96" height="96" class="mc"/>' for i in range(4))
    scene("maths", f"""
      <svg class="ill" viewBox="0 0 900 600" width="900" height="600">
        <use href="#ratnt" x="20" y="240" width="300" height="114" color="#30425C" id="mrat"/>
        <text x="170" y="420" text-anchor="middle" font-family="Inter" font-weight="600" font-size="38" fill="#F3EEE3" id="mlab">no tail</text>
        <path id="ma1" d="M330 300 L440 300" stroke="#F3EEE3" stroke-width="8" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>
        <path id="ma1h" d="M455 300 L428 282 L428 318 Z" fill="#F3EEE3" opacity="0"/>
        {babies}
        <path id="ma2" d="M670 300 L760 300" stroke="#F3EEE3" stroke-width="8" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>
        <path id="ma2h" d="M775 300 L748 282 L748 318 Z" fill="#F3EEE3" opacity="0"/>
        {coins}
      </svg>""", lambda st: f"""
  tl.fromTo("#mrat", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:.4}}, {st + .3});
  tl.fromTo("#mlab", {{opacity:0}}, {{opacity:1, duration:.3}}, {round(cues['without'] - .1, 3)});
  tl.to("#ma1", {{attr:{{"stroke-dashoffset":0}}, duration:.35}}, {round(cues['more_rats'] - .4, 3)});
  tl.to("#ma1h", {{opacity:1, duration:.1}}, {round(cues['more_rats'] - .1, 3)});
  tl.fromTo(".baby", {{opacity:0, scale:.3}}, {{opacity:1, scale:1, duration:.3, stagger:.12, ease:"back.out(3)", transformOrigin:"50% 50%"}}, {round(cues['more_rats'], 3)});
  tl.to("#ma2", {{attr:{{"stroke-dashoffset":0}}, duration:.35}}, {round(cues['cents'] - .9, 3)});
  tl.to("#ma2h", {{opacity:1, duration:.1}}, {round(cues['cents'] - .6, 3)});
  tl.fromTo(".mc", {{opacity:0, y:-160}}, {{opacity:1, y:0, duration:.32, stagger:.1, ease:"bounce.out"}}, {round(cues['cents'] - .45, 3)});
""")

    # 6 farms
    cages = ""
    for r in range(2):
        for c in range(3):
            x, y = 70 + c * 270, 90 + r * 230
            bars = "".join(f'<line x1="{x + b * 38}" y1="{y}" x2="{x + b * 38}" y2="{y + 190}"/>' for b in range(1, 6))
            cages += (f'<g class="cage"><rect x="{x}" y="{y}" width="230" height="190" fill="#243246"/>'
                      f'<use href="#ratnt" x="{x + 30}" y="{y + 80}" width="170" height="65" color="#30425C"/>'
                      f'<g stroke="#F3EEE3" stroke-opacity=".35" stroke-width="4">{bars}<rect x="{x}" y="{y}" width="230" height="190" fill="none"/></g></g>')
    scene("farms", f"""
      <svg class="ill" viewBox="0 0 900 600" width="900" height="600" id="farmsvg">{cages}</svg>
      <div class="stamp red big2" id="scrap">BOUNTY SCRAPPED</div>""", lambda st: f"""
  tl.fromTo(".cage", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.4, stagger:.15, ease:"power3.out"}}, {round(cues['inspectors'] - .2, 3)});
  tl.fromTo("#scrap", {{opacity:0, scale:1.8, rotation:-18}}, {{opacity:1, scale:1, rotation:-12, duration:.22, ease:"power4.in"}}, {round(cues['scrapped'] - .05, 3)});
  tl.fromTo("#farmsvg", {{x:0}}, {{x:10, duration:.05, yoyo:true, repeat:5}}, {round(cues['scrapped'] + .17, 3)});
""")

    # 7 archive
    lines = "".join(f'<line x1="250" y1="{300 + i * 40}" x2="{670 - (i % 2) * 90}" y2="{300 + i * 40}"/>' for i in range(5))
    scene("archive", f"""
      <svg class="ill" viewBox="0 0 900 600" width="900" height="600">
        <g id="folder"><rect x="150" y="130" width="600" height="380" fill="#C8862A"/><rect x="150" y="90" width="220" height="60" fill="#C8862A"/></g>
        <g id="pages">
          <rect class="pg" x="190" y="150" width="520" height="300" fill="#E0D6C0"/>
          <rect class="pg" x="204" y="140" width="520" height="300" fill="#E8DFCB"/>
          <rect class="pg" x="218" y="130" width="520" height="300" fill="#F3EEE3"/>
          <text x="478" y="190" text-anchor="middle" font-family="Inter" font-weight="800" font-size="36" fill="#1B2430">HANOI · 1902 · RATS</text>
          <g stroke="#1B2430" stroke-opacity=".25" stroke-width="5">{lines}</g>
        </g>
      </svg>
      <div class="sub cobra" id="cobra">“the cobra effect”</div>""", lambda st: f"""
  tl.fromTo("#folder", {{opacity:0, y:80}}, {{opacity:1, y:0, duration:.45, ease:"power3.out"}}, {st + .3});
  tl.fromTo(".pg", {{opacity:0, y:60, rotation:-6, transformOrigin:"50% 100%"}}, {{opacity:1, y:0, rotation:0, duration:.4, stagger:.12, ease:"power3.out"}}, {st + .55});
  tl.fromTo("#cobra", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.35}}, {round(cues['cobra'] - .2, 3)});
  tl.to("#pages", {{y:-14, duration:.3, yoyo:true, repeat:1}}, {round(cues['paperwork'], 3)});
""")

    # 8 lesson
    scene("lesson", """
      <div class="glow"></div>
      <div class="moral" id="mor-a">Pay for proof of a result, and you'll get the proof.</div>
      <div class="moral accent it" id="mor-b">Not always the result.</div>
      <div id="lr"><div class="lay" id="lr-books"></div><div class="lay" id="lr-body"></div></div>""", lambda st: f"""
  tl.fromTo("#lr", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:.7, ease:"power2.out"}}, {st + .2});
  tl.to("#lr-body", {{scaleY:1.022, scaleX:1.008, duration:.8, yoyo:true, repeat:{int(sc['lesson'][1] / .8) + 1}, ease:"sine.inOut"}}, {st});
  tl.fromTo("#mor-a", {{opacity:0, y:30, filter:"blur(8px)"}}, {{opacity:1, y:0, filter:"blur(0px)", duration:.6}}, {round(d['sent']['lesson'][1][0] + st - .1, 3)});
  tl.fromTo("#mor-b", {{opacity:0, y:30, filter:"blur(8px)"}}, {{opacity:1, y:0, filter:"blur(0px)", duration:.6}}, {round(cues['not_always'] - .1, 3)});
""")

    # 9 cta
    scene("cta", """
      <div class="big cta" id="cta-a">One unlikely story.<br>One lesson.<br>Every day.</div>
      <div class="follow" id="cta-b">Follow @unlikely.lessons</div>""", lambda st: f"""
  tl.fromTo("#cta-b", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.4}}, {st + 1.2});
""")

    # ---- legendas
    caps_html, caps_js = [], []
    groups, cur = [], []
    for w in d["words"]:
        cur.append(w)
        if len(cur) == 4 or w[0].endswith((".", ",", "?", "!")):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    lesson_st = sc["lesson"][0]
    gi = 0
    groups = [g for g in groups if g[0][1] < lesson_st - .05]
    for gidx, g in enumerate(groups):
        a, b = g[0][1], g[-1][2]
        spans = "".join(f'<span id="c{gi}_{j}">{esc(w)}</span> ' for j, (w, _, _) in enumerate(g))
        caps_html.append(f'<div class="cap" id="cap{gi}"><b>{spans.strip()}</b></div>')
        caps_js.append(f'tl.set("#cap{gi}", {{opacity:1, visibility:"visible"}}, {round(max(0, a - .04), 3)});')
        for j, (w, wa, wb) in enumerate(g):
            caps_js.append(f'tl.set("#c{gi}_{j}", {{color:"#C8862A"}}, {round(wa, 3)});')
            caps_js.append(f'tl.set("#c{gi}_{j}", {{color:"#F3EEE3"}}, {round(g[j + 1][1] if j + 1 < len(g) else b + .15, 3)});')
        nxt = groups[gidx + 1][0][1] - .05 if gidx + 1 < len(groups) else b + .3
        caps_js.append(f'tl.set("#cap{gi}", {{opacity:0, visibility:"hidden"}}, {round(min(b + .25, nxt), 3)});')
        gi += 1

    # ---- bico e piscar
    mouth_js = []
    if d.get("env"):
        prev = 0
        for i, v in enumerate(d["env"]):
            lvl = 0 if v < .10 else 1 if v < .32 else 2 if v < .62 else 3
            if lvl != prev:
                t = round(i / 15, 3)
                mouth_js.append(f'tl.set("#m{prev}", {{opacity:0}}, {t}); tl.set("#m{lvl}", {{opacity:1}}, {t});')
                prev = lvl
    else:
        import re as _re
        prev = 0
        for w, a, b in d["words"]:
            n = max(1, len(_re.findall(r"[aeiouy]+", w.lower())))
            for k in range(n):
                t0 = a + (b - a) * k / n
                for lvl, frac in ((2, .0), (3, .3), (1, .65)):
                    mouth_js.append(f'tl.set("#m{prev}", {{opacity:0}}, {round(t0 + frac * (b - a) / n, 3)}); tl.set("#m{lvl}", {{opacity:1}}, {round(t0 + frac * (b - a) / n, 3)});')
                    prev = lvl
            mouth_js.append(f'tl.set("#m{prev}", {{opacity:0}}, {round(b, 3)}); tl.set("#m0", {{opacity:1}}, {round(b, 3)});')
            prev = 0
    blink_js = []
    t = 2.3
    while t < total - .5:
        blink_js.append(f'tl.set("#blink", {{opacity:1}}, {round(t, 2)}); tl.set("#blink", {{opacity:0}}, {round(t + .13, 2)});')
        t += 3.7 if int(t) % 2 else 4.4

    # ---- sons
    trk = [5]
    def snd(id_, src, t, vol):
        trk[0] += 1
        return f'<audio id="{id_}" class="clip" src="assets/sfx/{src}.wav" data-start="{round(max(0, t), 3)}" data-volume="{vol}" data-track-index="{trk[0]}"></audio>'
    sounds = [
        snd("far-lesson", "whoosh_far", sc["lesson"][0] - .35, .3),
        snd("sq", "squeak", cues["farming"] - .25, .45),
        snd("drip", "drip", sc["sewers"][0] + .9, .5),
        snd("pl", "stamp", cues["plague"] + .22, .75),
        snd("coin1", "coin", cues["cent"] + .1, .6),
        snd("swish1", "swish", cues["tail"] - 1.3, .28),
        snd("coins1", "coins", cues["cents"] - .4, .5),
        snd("stamp1", "stamp", cues["scrapped"] + .17, .9),
        snd("paper1", "paper", sc["archive"][0] + .5, .5),
        snd("page1", "page", cues["paperwork"], .3),
        snd("chime1", "chime", cues["not_always"] - .1, .5),
    ]
    for i in range(4):
        sounds.append(snd(f"pop-h{i}", "pop", cues["farming"] - .3 + i * .12, .22))
        sounds.append(snd(f"pop-m{i}", "pop", cues["more_rats"] + i * .12, .2))
    for i in range(6):
        sounds.append(snd(f"tick{i}", "tick", sc["count"][0] + .6 + i * .45, .3))
        sounds.append(snd(f"latch{i}", "latch", cues["inspectors"] + .1 + i * .15, .22))
    voice = (f'<audio id="voice" class="clip" src="assets/{d["voice"]}" data-start="0" data-volume="1" data-track-index="4"></audio>'
             if d.get("voice") else "")

    return f"""<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family: "DM Serif Display"; src: url("assets/fonts/DMSerif.ttf"); }}
@font-face {{ font-family: "DM Serif Display"; font-style: italic; src: url("assets/fonts/DMSerifItalic.ttf"); }}
@font-face {{ font-family: "InterUL"; src: url("assets/fonts/Inter.ttf"); font-weight: 100 900; }}
:root {{ --ground:#1B2430; --ink:#F3EEE3; --ochre:#C8862A; --navy2:#243246; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:var(--ground); }}
#root {{ width:100%; height:100%; position:relative; font-family:"InterUL", Inter, sans-serif; color:var(--ink); }}
#bg {{ position:absolute; inset:0; background: radial-gradient(1200px 900px at 50% 35%, #223047 0%, #1B2430 60%, #141B25 100%); }}
.brand {{ position:absolute; top:200px; width:100%; text-align:center; font:700 26px "InterUL"; letter-spacing:.22em; color:var(--ochre); z-index:6; }}
.scene .wrap {{ position:absolute; inset:0; }}
.label {{ position:absolute; top:268px; width:100%; text-align:center; }}
.label span {{ font:78px "DM Serif Display"; }}
.label i {{ display:block; width:90px; height:6px; background:var(--ochre); margin:22px auto 0; }}
.big {{ position:absolute; left:108px; right:108px; text-align:center; font:84px/1.12 "DM Serif Display"; }}
#hook-a {{ top:440px; font-size:80px; }} #hook-b {{ top:690px; }}
.accent {{ color:var(--ochre); }}
.it, #hook-b {{ font-style:italic; }}
.rats {{ position:absolute; left:90px; top:1020px; transform:scale(1.1); transform-origin:50% 0; }}
.grid {{ top:1000px; }}
.ill {{ position:absolute; left:90px; top:520px; overflow:visible; transform:scale(1.12); transform-origin:50% 0; }}
.stamp {{ position:absolute; left:0; right:0; margin:auto; width:max-content; padding:10px 30px; border:12px solid currentColor; border-radius:18px; font:800 76px "InterUL"; letter-spacing:.02em; }}
.red {{ color:#B8382F; }}
#plague {{ top:1120px; font-size:60px; border-width:9px; }}
.big2 {{ top:760px; font-size:70px; }}
.num {{ position:absolute; top:560px; width:100%; text-align:center; font:200px "DM Serif Display"; }}
.sub {{ position:absolute; top:830px; width:100%; text-align:center; font:500 46px "InterUL"; color:var(--ochre); }}
.cobra {{ top:1250px; font:italic 64px "DM Serif Display"; }}
.glow {{ position:absolute; inset:0; background: radial-gradient(520px 520px at 50% 45%, rgba(255,215,140,.14), rgba(255,215,140,0)); }}
.moral {{ position:absolute; left:108px; right:108px; text-align:center; font:80px/1.16 "DM Serif Display"; }}
#mor-a {{ top:400px; font-size:74px; }} #mor-b {{ top:720px; font-size:74px; }}
#lr {{ position:absolute; left:260px; top:960px; width:560px; height:560px; }}
#lr .lay {{ position:absolute; inset:0; background:url("assets/raven/raven3d.png") center/100% 100% no-repeat;  }}
#lr-books {{ clip-path: inset(66% 0 0 0); }} #lr-body {{ clip-path: inset(0 0 34% 0); transform-origin:48% 66%; }}
.cta {{ top:480px; font-size:96px; }}
.follow {{ position:absolute; top:900px; width:100%; text-align:center; font:700 50px "InterUL"; color:var(--ochre); }}
#captions {{ z-index:7; }}
.cap {{ position:absolute; left:0; right:0; top:1420px; text-align:center; opacity:0; visibility:hidden; }}
.cap b {{ display:inline-block; max-width:900px; padding:14px 30px; border-radius:22px; background:rgba(10,14,20,.72); font:800 60px/1.15 "InterUL"; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
  <div id="bg"></div>
  <svg width="0" height="0" style="position:absolute"><defs>{RAT}</defs></svg>
  <div class="brand">UNLIKELY LESSONS</div>
  {''.join(html_scenes)}
  <div id="captions" class="clip" data-start="0" data-duration="{total}" data-track-index="2" data-track-kind="captions">{''.join(caps_html)}</div>
  {voice}
  {''.join(sounds)}
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
  {''.join(js)}
  {chr(10).join(caps_js)}
  window.__timelines["main"] = tl;
  tl.seek(0);
</script>
</body>
</html>
"""
