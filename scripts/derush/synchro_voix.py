# Cale une voix enregistrée à part (téléphone, micro externe) sur l'enregistrement d'écran fait EN MÊME TEMPS.
# Usage, dans videos/<nom>/ :  python <skill>/scripts/derush/synchro_voix.py ecran.mp4 voix_tel.m4a
# Écrit audio/voice.wav : la bonne voix, calée au centième sur l'écran, même durée que la vidéo.
# Méthode : on compare l'enveloppe sonore des deux pistes (corrélation) pour trouver le décalage de départ,
# puis on mesure ce décalage au début, au milieu et à la fin : deux appareils n'ont jamais exactement la même
# horloge, sur 50 min la voix peut glisser de plusieurs dixièmes de seconde. Ce glissement est corrigé.
import json, os, subprocess, sys
import numpy as np

if len(sys.argv) < 3: sys.exit("usage : python synchro_voix.py ecran.mp4 voix.m4a [sortie.wav]")
ecran, voix = sys.argv[1], sys.argv[2]
out = sys.argv[3] if len(sys.argv) > 3 else os.path.join("audio", "voice.wav")
SR = 8000

def pcm(path, sr=SR):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True)
    if r.returncode or not r.stdout: sys.exit(f"impossible de lire le son de {path}")
    return np.frombuffer(r.stdout, np.float32)

def env(x, hop=80):   # enveloppe d'énergie à 100 Hz, robuste aux différences de micro
    n = len(x) // hop
    e = np.log1p(50 * np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(axis=1)))
    e = e - np.convolve(e, np.ones(50) / 50, "same")   # garde les attaques (syllabes), pas le niveau
    return (e - e.mean()) / (e.std() + 1e-9)

def lag_of(a, b, max_lag):
    """décalage (en échantillons d'enveloppe) tel que b[t] ≈ a[t + lag]"""
    n = len(a) + len(b)
    f = np.fft.irfft(np.fft.rfft(a, 2 * n) * np.conj(np.fft.rfft(b, 2 * n)))
    f = np.concatenate([f[-max_lag:], f[: max_lag + 1]])
    k = int(np.argmax(f)); peak = f[k] / (np.sqrt((a ** 2).sum() * (b ** 2).sum()) + 1e-9)
    return k - max_lag, float(peak)

xa, xb = pcm(ecran), pcm(voix)
ea, eb = env(xa), env(xb)
dur_a, dur_b = len(xa) / SR, len(xb) / SR
max_lag = int(100 * min(120, max(dur_a, dur_b)))   # jusqu'à 2 min d'écart au départ
L, conf = lag_of(ea, eb, max_lag)
off = L / 100.0   # voix[t] ≈ écran[t + off]  -> l'écran a « off » s d'avance
print(f"décalage de départ : {off:+.2f} s (confiance {conf:.2f})")
if conf < .15: print("  ! correspondance faible : vérifier que les deux enregistrements ont bien été faits en même temps")

# affinage sur l'onde elle-même (au 1/8000 s) dans 9 fenêtres de 8 s, puis droite décalage = a + b·t :
# donne à la fois le décalage exact et le glissement d'horloge entre les deux appareils
def hp(x):   # passe-haut simple : les deux micros n'ont pas les mêmes graves
    return np.diff(x, prepend=x[:1])
ha, hb = hp(xa), hp(xb)
pts, W8 = [], SR * 8
for c in np.linspace(.06, .94, 9):
    tb = c * dur_b; ib = int(tb * SR); ia = int((tb + off) * SR)
    if ia - SR // 2 < 0 or ib < 0 or ia + W8 + SR // 2 > len(ha) or ib + W8 > len(hb): continue
    A = ha[ia - SR // 2: ia + W8 + SR // 2]; B = hb[ib: ib + W8]
    if np.abs(B).max() < 1e-4: continue
    n = len(A) + len(B)
    f = np.fft.irfft(np.fft.rfft(A, 2 * n) * np.conj(np.fft.rfft(B, 2 * n)))[: len(A) - len(B) + 1]
    k = int(np.argmax(f)); q = f[k] / (np.sqrt((B ** 2).sum() * (A[k: k + len(B)] ** 2).sum()) + 1e-9)
    if os.environ.get("MF_DEBUG"): print(f"   fenêtre {tb:6.1f} s : décalage {off + (k - SR // 2) / SR:+.3f} s, score {q:.2f}")
    if q > .03: pts.append((tb + 4, off + (k - SR // 2) / SR, q))
ratio = 1.0
if len(pts) >= 3:
    t_, o_, q_ = np.array(pts).T
    b_, a_ = np.polyfit(t_, o_, 1, w=q_)
    keep = np.abs(o_ - (a_ + b_ * t_)) < .015          # écarter les mesures aberrantes (> 15 ms de la tendance)
    if keep.sum() >= 3: b_, a_ = np.polyfit(t_[keep], o_[keep], 1, w=q_[keep])
    off = float(a_)                               # décalage exact à t=0 de la voix
    if abs(b_) * dur_b > .02:                     # plus de 20 ms de glissement sur la durée : corrigé
        ratio = 1 + float(b_)
        print(f"glissement d'horloge : {b_ * 3600:+.2f} s par heure -> corrigé")
    print(f"décalage affiné : {off:+.3f} s ({len(pts)} points de mesure)")
else:
    print("  ! affinage impossible (trop peu de parole commune) : décalage approximatif conservé")
# construire la voix calée : même durée que l'écran
filt = []
if abs(ratio - 1) > 1e-6: filt.append(f"atempo={1 / ratio:.8f}")
if off > 0: filt.append(f"adelay={int(round(off * 1000))}:all=1")
elif off < 0: filt.insert(0, f"atrim=start={-off:.3f},asetpts=PTS-STARTPTS")
filt.append(f"apad,atrim=duration={dur_a:.3f}")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voix, "-af", ",".join(filt), "-ac", "1", "-ar", "48000", out], check=True)
# ---------- 2e passe : synchro PAR MORCEAUX. Une note vocale (WhatsApp…) ou un PC qui ralentit peut sauter ou
# perdre un bout de son en cours de route : le décalage change alors d'un coup. On le mesure toutes les 15 s,
# on repère les zones stables, et on recale chaque zone ; chaque raccord est placé dans un silence de la voix.
y = pcm(out); ey = env(y, 40); ex = env(xa, 40)   # enveloppes à 200 Hz
meas = []   # mesure fine : fenêtre de 12 s tous les 2 s, écart cherché jusqu'à ±4 s
WS, STEP = 12 * 200, 2 * 200
for c in range(0, len(ey) - WS, STEP):
    A, B = ex[c:c + WS], ey[c:c + WS]
    if B.std() < .08: continue
    m = 800
    f = np.fft.irfft(np.fft.rfft(A, 2 * WS) * np.conj(np.fft.rfft(B, 2 * WS)))
    f = np.concatenate([f[-m:], f[: m + 1]]); k = int(np.argmax(f))
    q = f[k] / (np.sqrt((A ** 2).sum() * (B ** 2).sum()) + 1e-9)
    if q > .35: meas.append(((c + WS / 2) / 200.0, (k - m) / 200.0))
zones = []   # [premiere_mesure, derniere_mesure, decalage]
if len(meas) >= 5:
    vals = np.array([v for _, v in meas]); med = np.array([np.median(vals[max(0, i - 2): i + 3]) for i in range(len(vals))])
    for (tc, _), v in zip(meas, med):
        if zones and abs(zones[-1][2] - v) <= .04: zones[-1][1] = tc
        else: zones.append([tc, tc, float(v)])
    # une zone de moins de 8 s entre deux zones identiques = bruit de mesure ; sinon c'est un vrai saut, même court
    clean = []
    for z in zones:
        if z[1] - z[0] < 8 and clean: continue
        if clean and abs(clean[-1][2] - z[2]) <= .04: clean[-1][1] = z[1]
        else: clean.append(z)
    zones = clean
if len(zones) > 1:
    ydb = 20 * np.log10(np.sqrt((y[: len(y) // 80 * 80].reshape(-1, 80) ** 2).mean(axis=1)) + 1e-9)   # 100 Hz
    cuts = []
    for z0, z1 in zip(zones, zones[1:]):
        # le saut est entre la dernière mesure d'une zone et la première de la suivante (± la demi-fenêtre) :
        # raccord au point le plus silencieux de la voix dans cet intervalle
        lo, hi = int((z0[1] - 2) * 100), int((z1[0] + 2) * 100)
        cuts.append((lo + int(np.argmin(ydb[lo:hi]))) / 100.0 if hi > lo + 10 else (lo + hi) / 200.0)
    bounds = [0.0] + cuts + [dur_a]
    parts = []
    for (s, e), z in zip(zip(bounds, bounds[1:]), zones):
        sh = z[2]   # y doit avancer de « sh » : prendre y[t - sh] pour t dans [s, e]
        parts.append(f"[0:a]atrim=start={max(0, s - sh):.4f}:end={max(0, e - sh):.4f},asetpts=PTS-STARTPTS,"
                     f"afade=t=in:d=0.02,afade=t=out:st={max(0, e - s - .02):.4f}:d=0.02,apad=whole_dur={e - s:.4f}[p{len(parts)}]")
    graph = ";".join(parts) + ";" + "".join(f"[p{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1[o]"
    tmpo = out + ".tmp.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-filter_complex", graph, "-map", "[o]", "-ar", "48000", tmpo], check=True)
    os.replace(tmpo, out)
    def mmss(x): return f"{int(x // 60):02d}:{x % 60:04.1f}"
    print(f"synchro par morceaux : {len(zones)} zones")
    for (s, e), z in zip(zip(bounds, bounds[1:]), zones): print(f"   {mmss(s)} -> {mmss(e)} : recalée de {z[2] * 1000:+.0f} ms")
json.dump({"decalage_s": round(off, 3), "glissement_ratio": ratio, "confiance": round(conf, 3),
           "zones": [[round(a, 2), round(b, 2), round(c, 3)] for a, b, c in zones]},
          open(os.path.splitext(out)[0] + "_synchro.json", "w"), indent=1)
print(f"{out} : voix calée sur l'écran ({dur_a:.1f} s)")
