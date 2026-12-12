# MontageFlow : musique de fond. Détection du tempo (numpy, sans dépendance lourde), calage des coupes
# sur les temps, et piste « baissée sous la voix » (ducking) préparée avec FFmpeg.
# Principes : beat-sync-editing (iart-ai, MIT) — couper sur la grille rythmique, par phrases, jamais au détriment du sens.
import subprocess, numpy as np

SR = 22050

def _pcm(path, sr=SR):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)

def temps(path, duree_max=None):
    """renvoie (bpm, [instants des temps en s])"""
    x = _pcm(path)
    if duree_max: x = x[: int((duree_max + 5) * SR)]
    if len(x) < SR * 4: return None, []
    hop, n = 256, 1024
    frames = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * np.hanning(n)
    mag = np.abs(np.fft.rfft(frames, axis=1))
    flux = np.maximum(np.diff(np.log1p(mag), axis=0), 0).sum(axis=1)
    flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    fps = SR / hop
    k = np.hanning(7); flux = np.convolve(flux, k / k.sum(), "same")
    f = np.fft.rfft(flux - flux.mean(), 2 * len(flux)); ac = np.fft.irfft(f * np.conj(f))[: len(flux)]
    best, lag = -1e18, 1
    for L in range(int(60 * fps / 190), int(60 * fps / 65) + 1):   # 65-190 BPM
        if 3 * L >= len(ac): break
        sc = ac[L] + ac[2 * L] / 2 + ac[3 * L] / 3 + ac[4 * L] / 4 if 4 * L < len(ac) else ac[L]
        b_ = 60 * fps / L; prior = np.exp(-.5 * (np.log2(b_ / 115) / .8) ** 2)   # tempos de musique de fond courants
        if sc * prior > best: best, lag = sc * prior, L
    # précision sous l'image : affiner la période sur l'ensemble du morceau
    def score(Lf):
        idx = np.arange(0, len(flux), Lf)
        return max(flux[np.clip((idx + ph).astype(int), 0, len(flux) - 1)].sum() for ph in np.arange(0, Lf, .5))
    cands = np.arange(lag - 1.5, lag + 1.5, .05)
    Lf = float(cands[np.argmax([score(c) for c in cands])])
    phs = np.arange(0, Lf, .25)
    ph = float(phs[np.argmax([flux[np.clip((np.arange(0, len(flux) - Lf, Lf) + q).astype(int), 0, len(flux) - 1)].sum() for q in phs])])
    beats, pos, w = [], ph, max(1, int(Lf * .08))
    while pos < len(flux) - 1:   # suivi : chaque temps se recale sur le pic d'attaque le plus proche (± 8 %)
        a_, b_ = max(0, int(pos) - w), min(len(flux), int(pos) + w + 1)
        pk = a_ + int(np.argmax(flux[a_:b_])); beats.append(pk / fps + n / 2 / SR); pos = pk + Lf
    return round(60 * fps / Lf, 1), beats

def caler(shots, beats, tol=.12, ecart=.25):
    """déplace le début d'un plan sur le temps le plus proche (± tol s) ; les mots-repères ne bougent pas"""
    if not beats: return 0
    b = np.array(beats); n = 0
    for k in range(1, len(shots)):
        s, p = shots[k], shots[k - 1]
        j = int(np.argmin(np.abs(b - s["t"]))); bt = float(b[j])
        if abs(bt - s["t"]) <= tol and bt - p["t"] > ecart and (k + 1 >= len(shots) or shots[k + 1]["t"] - bt > ecart):
            s["t"] = p["e"] = round(bt, 3); n += 1
    return n

def lit(musique, voix, sortie, duree, volume=.28, debut=0.0):
    """musique bouclée sur la durée, baissée automatiquement quand la voix parle, fondus d'entrée et de sortie"""
    fade_out = max(0.0, duree - 2.5)
    filt = (f"[0:a]aloop=loop=-1:size=2e9,atrim=start={debut:.3f}:duration={duree:.3f},asetpts=N/SR/TB,"
            f"aformat=sample_rates=48000:channel_layouts=stereo,volume={volume}[m];"
            f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,apad[v];"
            f"[m][v]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=450:makeup=1[d];"
            f"[d]afade=t=in:d=1.2,afade=t=out:st={fade_out:.3f}:d=2.5,atrim=duration={duree:.3f}[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(musique), "-i", str(voix), "-filter_complex", filt,
                    "-map", "[o]", "-c:a", "aac", "-b:a", "192k", str(sortie)], check=True)
