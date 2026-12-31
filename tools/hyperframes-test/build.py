"""Gera hanoi/index.html (HyperFrames) a partir do guião, da voz e dos sons.

python3 build.py            -> tempos estimados (sem voz)
python3 build.py voice.mp3  -> tempos tirados da voz real (silêncios + energia)
"""
import json
import math
import os
import re
import subprocess
import sys

import numpy as np

PROJ = "/home/claude/hf/hanoi"
FPS_MOUTH = 15

SCENES = [
    ("hook", "Hanoi, 1902", [
        "In 1902, Hanoi paid people to kill rats.", "So people started farming them."]),
    ("sewers", "Brand-new sewers", [
        "Under French rule, the city built new sewers.", "The rats loved them.",
        "And with plague spreading in the region, that was a real threat."]),
    ("count", "Paid by the rat", [
        "So Hanoi hired rat catchers, paid by the rat.",
        "By June, they were killing over ten thousand on some days.", "One day, more than twenty thousand."]),
    ("bounty", "One cent per tail", [
        "Then the bounty opened to everyone.", "One cent per rat.",
        "And to avoid piles of dead rats, you only had to hand in the tail."]),
    ("maths", "People did the maths", [
        "People did the maths.", "A rat without a tail can still make more rats.", "And more rats meant more cents."]),
    ("farms", "Rat farms", [
        "Soon, tailless rats were running around the city.",
        "Inspectors found farms breeding rats outside Hanoi.", "The bounty was scrapped."]),
    ("archive", "The cobra effect", [
        "Economists call this trap the cobra effect.", "But it's Hanoi's rats that left the paperwork."]),
    ("lesson", "The lesson", [
        "The lesson?", "Pay for proof of a result, and you'll get the proof.", "Not always the result."]),
    ("cta", "", ["One unlikely story.", "One lesson.", "Every day."]),
]
SENTS = [s for _, _, ss in SCENES for s in ss]


def estimate():
    t, out = 0.4, []
    for s in SENTS:
        d = sum(0.10 + 0.046 * len(w) for w in s.split()) + 0.1
        out.append((t, t + d))
        t += d + 0.42
    return out, t + 0.6, None


def from_voice(path):
    dur = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).decode())
    log = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=noise=-36dB:d=0.1", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    sil = list(zip(starts, ends[:len(starts)]))
    # fala começa no fim do primeiro silêncio (se houver silêncio inicial)
    speech0 = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    speech1 = sil[-1][0] if sil and sil[-1][1] >= dur - 0.05 else dur
    inner = [(a, b) for a, b in sil if a > speech0 + 0.05 and b < speech1 - 0.05]
    # alinhamento: escolher, por programação dinâmica, os silêncios que melhor separam as frases
    def spoken(t):
        t = t.replace("1902", "nineteen oh two")
        return len(re.sub(r"[^A-Za-z ]", "", t)) + 3 * len(re.findall(r"[,.?!]", t))
    chars = np.array([spoken(s) for s in SENTS], float)
    n = len(SENTS)
    rate = (speech1 - speech0 - sum(b - a for a, b in inner) * 0.8) / chars.sum()
    exp = chars * rate
    m = len(inner)
    INF = 1e18
    f = np.full((n, m), INF)
    back = np.zeros((n, m), int)
    for j in range(m):
        dd = inner[j][0] - speech0
        f[0][j] = ((dd - exp[0]) / (exp[0] + .4)) ** 2 - .3 * (inner[j][1] - inner[j][0])
    for i in range(1, n - 1):
        for j in range(i, m):
            best, bk = INF, -1
            for k in range(i - 1, j):
                if f[i - 1][k] >= INF:
                    continue
                dd = inner[j][0] - inner[k][1]
                c = f[i - 1][k] + ((dd - exp[i]) / (exp[i] + .4)) ** 2 - .3 * (inner[j][1] - inner[j][0])
                if c < best:
                    best, bk = c, k
            f[i][j], back[i][j] = best, bk
    best, bj = INF, -1
    for j in range(n - 2, m):
        dd = speech1 - inner[j][1]
        c = f[n - 2][j] + ((dd - exp[n - 1]) / (exp[n - 1] + .4)) ** 2
        if c < best:
            best, bj = c, j
    picks = [bj]
    for i in range(n - 2, 0, -1):
        picks.append(back[i][picks[-1]])
    picks = picks[::-1]
    bounds = [inner[j] for j in picks]
    times, cur = [], speech0
    for a, b in bounds:
        times.append((cur, a))
        cur = b
    times.append((cur, speech1))
    # envelope para o bico
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"])
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 16000 // FPS_MOUTH
    rms = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
    ref = np.percentile(rms[rms > 0.005], 90) if np.any(rms > 0.005) else 1
    env = np.clip(rms / ref, 0, 1)
    return times, dur + 0.4, env


def words_for(times):
    words = []
    for (a, b), s in zip(times, SENTS):
        ws = s.split()
        wts = np.array([len(w) + 2 for w in ws], float)
        edges = a + np.concatenate([[0], np.cumsum(wts)]) / wts.sum() * (b - a)
        for i, w in enumerate(ws):
            words.append((w, float(edges[i]), float(edges[i + 1])))
    return words


def main():
    voice = sys.argv[1] if len(sys.argv) > 1 else None
    times, total, env = from_voice(voice) if voice else estimate()
    words = words_for(times)
    # cenas: começam no início da primeira frase (menos 0.35 s) e acabam no início da cena seguinte
    idx, scene_t = 0, []
    for key, label, ss in SCENES:
        a = times[idx][0]
        idx += len(ss)
        scene_t.append(a)
    scene_rng = []
    for i, (key, label, ss) in enumerate(SCENES):
        st = 0.0 if i == 0 else max(0.0, scene_t[i] - 0.35)
        en = (scene_t[i + 1] - 0.35) if i + 1 < len(SCENES) else total
        scene_rng.append((key, label, round(st, 3), round(en - st, 3)))
    # sentenças por cena (tempos locais para as animações)
    sent_t, k = {}, 0
    for (key, label, ss), (_, _, st, _) in zip(SCENES, scene_rng):
        sent_t[key] = [(round(times[k + j][0] - st, 3), round(times[k + j][1] - st, 3)) for j in range(len(ss))]
        k += len(ss)
    # palavras-chave (tempo global de uma palavra)
    def wt(word, after=0.0):
        for w, a, b in words:
            if a >= after and re.sub(r"\W", "", w.lower()) == word:
                return a
        raise KeyError(word)
    cues = {
        "ten": wt("ten"), "twenty": wt("twenty"), "one_day": wt("one", wt("ten")),
        "cent": wt("cent"), "tail": wt("tail", wt("cent")),
        "without": wt("without"), "more_rats": wt("make"), "cents": wt("cents"),
        "scrapped": wt("scrapped"), "plague": wt("plague"), "farming": wt("farming"),
        "cobra": wt("cobra"), "paperwork": wt("paperwork"), "not_always": wt("not", wt("proof")),
        "inspectors": wt("inspectors"),
    }
    data = dict(total=round(total, 3), scenes=scene_rng, sent=sent_t, words=words, cues=cues,
                env=[round(float(v), 2) for v in env] if env is not None else None,
                voice=os.path.basename(voice) if voice else None)
    json.dump(data, open(f"{PROJ}/timeline.json", "w"), indent=1)
    from template import render
    open(f"{PROJ}/index.html", "w").write(render(data))
    print("total", round(total, 1), "s;", [(s[0], s[2], s[3]) for s in scene_rng])


if __name__ == "__main__":
    main()
