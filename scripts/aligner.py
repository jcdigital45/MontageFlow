# Calage du script sur la voix SANS Whisper (secours : PC trop faible, modèle introuvable, pas d'internet).
# Usage, dans videos/<nom>/audio/ :  python <skill>/scripts/aligner.py voice.mp3 ../script.txt
# Écrit words.json (même format que transcribe.py), puis lancer tighten.py comme d'habitude.
# Principe : on repère les pauses de la voix, on y accroche les fins de phrases et de virgules du script,
# puis on répartit les mots de chaque morceau selon leur nombre de syllabes. Précision ~0,1-0,2 s :
# suffisant pour le montage ; Whisper reste plus précis quand il est disponible.
import json, re, subprocess, sys
import numpy as np

if len(sys.argv) < 3: sys.exit("usage : python aligner.py voice.mp3 script.txt")
audio, script = sys.argv[1], sys.argv[2]
SR, HOP = 16000, 160   # trames de 10 ms
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True, check=True).stdout, np.float32)
fr = x[: len(x) // HOP * HOP].reshape(-1, HOP)
db = 20 * np.log10(np.sqrt((fr ** 2).mean(axis=1)) + 1e-9)
floor, peak = np.percentile(db, 10), np.percentile(db, 95)
thr = floor + max(10.0, (peak - floor) * .28)
voiced = np.convolve((db > thr).astype(float), np.ones(5) / 5, "same") > .4
T = len(voiced) * HOP / SR

def runs(mask, val):
    out, i = [], 0
    while i < len(mask):
        if mask[i] == val:
            j = i
            while j < len(mask) and mask[j] == val: j += 1
            out.append((i * HOP / SR, j * HOP / SR)); i = j
        else: i += 1
    return out
speech = runs(voiced, True)
if not speech: sys.exit("aucune parole détectée dans l'audio")
t0, t1 = speech[0][0], speech[-1][1]
gaps = [(a, b) for a, b in runs(voiced, False) if b - a >= .12 and a > t0 and b < t1]

text = open(script, encoding="utf8").read()
words = re.findall(r"\S+", text)
SYMB = {"%": "pour cent", "€": "euros", "$": "dollars", "&": "et", "+": "plus", "=": "égale", "@": "arobase"}
def _say(tok):
    """écrit en toutes lettres les nombres et symboles (num2words si installé), pour estimer leur durée parlée"""
    out = []
    for part in re.findall(r"\d+(?:[.,]\d+)?|[^\d]+", tok):
        if re.fullmatch(r"\d+(?:[.,]\d+)?", part):
            try:
                from num2words import num2words
                out.append(num2words(float(part.replace(",", ".")) if re.search(r"[.,]", part) else int(part), lang="fr"))
            except Exception: out.append("ba" * min(4, 1 + len(part) // 2))   # sans num2words : ~1 syllabe par 2 chiffres
        else: out.append(" ".join(SYMB.get(c, c) for c in part))
    return " ".join(out)
def syl(w):
    w = re.sub(r"[^a-zàâäéèêëîïôöûùüÿœæ ]", "", _say(w.lower()))
    n = len(re.findall(r"[aeiouyàâäéèêëîïôöûùüÿœæ]+", w))
    if w.endswith("e") and n > 1: n -= .6   # e muet final
    return max(.8, n)
wt = [syl(w) for w in words]
# morceaux = groupes de mots séparés par une ponctuation (pause probable)
chunks, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    if re.search(r"[.,;:!?…»)]$", w): chunks.append(cur); cur = []
if cur: chunks.append(cur)

# axe « temps de parole » (pauses retirées) pour placer les frontières attendues
sp_total = sum(b - a for a, b in speech)
def speech_to_real(s):
    acc = 0.0
    for a, b in speech:
        if acc + (b - a) >= s: return a + (s - acc)
        acc += b - a
    return t1
W = sum(wt); bounds, acc, used = [], 0.0, set()
for c in chunks[:-1]:
    acc += sum(wt[i] for i in c)
    exp = speech_to_real(sp_total * acc / W)
    best = None
    for k, (a, b) in enumerate(gaps):
        if k in used or (bounds and a < bounds[-1][1] + .1): continue
        dist = abs((a + b) / 2 - exp)
        score = dist - .25 * min(b - a, .8)   # les longues pauses attirent les fins de phrase
        if dist < 1.0 and (best is None or score < best[0]): best = (score, k, a, b)
    prev_end = bounds[-1][1] if bounds else t0
    if best: used.add(best[1]); bounds.append((best[2], best[3]))
    else: e_ = max(exp, prev_end + .15); bounds.append((e_, e_))
spans, s_ = [], t0
for a, b in bounds: spans.append((s_, a)); s_ = b
spans.append((s_, t1))

segs = []
for c, (a, b) in zip(chunks, spans):
    # répartir les mots sur la parole réelle du morceau (les petites pauses internes ne comptent pas)
    inner = [(max(a, p), min(b, q)) for p, q in speech if q > a and p < b] or [(a, b)]
    tot = sum(q - p for p, q in inner) or (b - a) or .1
    def at(s):
        acc2 = 0.0
        for p, q in inner:
            if acc2 + (q - p) >= s: return p + (s - acc2)
            acc2 += q - p
        return inner[-1][1]
    cw = sum(wt[i] for i in c); pos = 0.0; ws = []
    for i in c:
        st = at(tot * pos / cw); pos += wt[i]; en = at(tot * pos / cw)
        ws.append({"w": words[i], "s": round(st, 3), "e": round(max(en, st + .05), 3)})
    segs.append({"start": ws[0]["s"], "end": ws[-1]["e"], "text": " ".join(words[i] for i in c), "words": ws})
json.dump(segs, open("words.json", "w", encoding="utf8"), ensure_ascii=False, indent=0)
snapped = sum(1 for a, b in bounds if b > a)
print(f"words.json : {len(words)} mots calés sur {T:.1f} s de voix ({len(chunks)} morceaux, {snapped}/{len(bounds)} fins de phrase accrochées à une pause)")
if snapped < .6 * max(1, len(bounds)): print("  ! peu de pauses reconnues : vérifier que le texte correspond exactement à la voix off")
