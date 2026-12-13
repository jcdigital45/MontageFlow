# Dérushage d'un long enregistrement (tutoriel, face caméra) : on enlève ce qui ne sert pas, on garde la bonne prise.
#
# Dans videos/<nom>/ (avec ecran.mp4, audio/voice.wav ou le son de l'écran, et audio/words.json de transcribe.py) :
#   1. python <skill>/scripts/derush/derush.py plan ecran.mp4        -> derush/plan.json + derush/rapport.txt (à relire)
#   2. (le créateur relit rapport.txt ; on peut garder un passage en mettant "garder": true dans plan.json)
#   3. python <skill>/scripts/derush/derush.py appliquer ecran.mp4   -> assets/ecran_derushe.mp4 (vidéo seule),
#      audio/voice_tight.wav (voix nettoyée, -14 LUFS) et audio/words_tight.json (mots recalés) : prêts pour build.py
#
# Ce qui est retiré :
#   - REPRISE   : une phrase recommencée (mêmes premiers mots repris peu après) -> on garde la DERNIÈRE prise ;
#   - BÉGAIEMENT : « je vais je vais cliquer » -> le premier « je vais » ;
#   - HÉSITATION : « euh », « heu », « bah »… isolés ;
#   - SILENCE    : pause de plus de 0,6 s réduite à 0,3 s ;
#   - TEMPS MORT : pause de plus de 3 s : si l'écran bouge (chargement, texte qui s'écrit), il est ACCÉLÉRÉ (x4 ou plus,
#                  3 s à l'écran au plus, sans voix), s'il est figé il est coupé. Rien n'est inventé : seules des coupes et des accélérations.
import difflib, json, os, re, subprocess, sys, unicodedata
import numpy as np

if len(sys.argv) < 3 or sys.argv[1] not in ("plan", "appliquer"): sys.exit("usage : python derush.py plan|appliquer ecran.mp4")
CMD, SRC = sys.argv[1], sys.argv[2]
os.makedirs("derush", exist_ok=True)
FILLERS = {"euh", "heu", "hum", "hmm", "bah", "ben", "euhh", "euuh", "eh", "hein", "mmh", "uh", "um"}
P = dict(silence_min=.6, silence_garde=.3, temps_mort=3.0, acceleration=4.0, duree_max_acceleree=3.0, mouvement_min=.3,
         reprise_fenetre=25.0, reprise_mots=3, garder=[])
if os.path.exists("derush/reglages.json"): P.update(json.load(open("derush/reglages.json", encoding="utf8")))

def plain(w):
    w = unicodedata.normalize("NFD", w.lower()); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9']", "", w)

def probe(path, entry):
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", entry, "-of", "csv=p=0", path],
                          capture_output=True, text=True).stdout.strip()

def screen_activity(path, fps=2):
    """mouvement à l'écran (0-255) échantillonné 2 fois par seconde, en petite taille"""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={fps},scale=160:90,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160).astype(np.int16)
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2)) if len(fr) > 1 else np.zeros(1)
    return np.concatenate([[0], d]), fps

# ----------------------------------------------------------------------------------------------------------- plan
def voix_en_morceaux(path):
    """sans transcription : chaque bouffée de parole devient un pseudo-mot (silences et temps morts seulement)"""
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    db = 20 * np.log10(np.sqrt((x[: len(x) // 160 * 160].reshape(-1, 160) ** 2).mean(axis=1)) + 1e-9)
    thr = np.percentile(db, 10) + max(12.0, (np.percentile(db, 95) - np.percentile(db, 10)) * .5)   # bruits de clavier/souris sous le seuil
    on = np.convolve((db > thr).astype(float), np.ones(7) / 7, "same") > .3
    ws, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]: j += 1
            if j - i >= 12: ws.append({"w": "…", "s": round(i / 100, 2), "e": round(j / 100, 2)})
            i = j
        else: i += 1
    return [{"start": w["s"], "end": w["e"], "text": "…", "words": [w]} for w in ws]

if CMD == "plan":
    if os.path.exists("audio/words.json"):
        segs = json.load(open("audio/words.json", encoding="utf8"))
    else:
        print("  pas de audio/words.json : dérushage SANS transcription (silences et temps morts seulement, pas de détection des reprises)")
        segs = voix_en_morceaux("audio/voice.wav" if os.path.exists("audio/voice.wav") else SRC)
        json.dump(segs, open("audio/words.json", "w", encoding="utf8"))
    words = [dict(w, seg=i) for i, s in enumerate(segs) for w in s["words"] if w["w"].strip()]
    for w in words: w["n"] = plain(w["w"]); w["drop"] = None
    removed = []
    # 1) REPRISES : un segment dont le début est repris peu après par un autre segment -> on retire le premier
    for i, s in enumerate(segs):
        a = [plain(x["w"]) for x in s["words"] if plain(x["w"]) and plain(x["w"]) not in FILLERS]
        if len(a) < P["reprise_mots"]: continue
        for j in range(i + 1, min(len(segs), i + 4)):
            if segs[j]["start"] - s["end"] > P["reprise_fenetre"]: break
            b = [plain(x["w"]) for x in segs[j]["words"] if plain(x["w"]) and plain(x["w"]) not in FILLERS]
            k = min(len(a), len(b), 6)
            if k >= P["reprise_mots"] and difflib.SequenceMatcher(None, a[:k], b[:k]).ratio() >= .8:
                for w in words:
                    if w["seg"] == i: w["drop"] = "REPRISE"
                removed.append({"type": "REPRISE", "debut": s["start"], "fin": segs[j]["start"], "texte": s["text"].strip(),
                                "remplacee_par": segs[j]["text"].strip()})
                break
    # 2) BÉGAIEMENTS : n-gramme (1 à 4 mots) répété immédiatement -> on retire la première copie
    live = [w for w in words if not w["drop"] and w["n"]]
    i = 0
    while i < len(live):
        for n in (4, 3, 2, 1):
            if i + 2 * n <= len(live) and [w["n"] for w in live[i:i + n]] == [w["n"] for w in live[i + n:i + 2 * n]] \
                    and live[i + n]["s"] - live[i + n - 1]["e"] < 1.5 and not (n == 1 and live[i]["n"] in ("tres", "non", "oui", "si", "vraiment")):
                for w in live[i:i + n]: w["drop"] = "BÉGAIEMENT"
                removed.append({"type": "BÉGAIEMENT", "debut": live[i]["s"], "fin": live[i + n]["s"], "texte": " ".join(w["w"] for w in live[i:i + n])})
                i += n; break
        else: i += 1
    # 3) HÉSITATIONS
    for w in words:
        if not w["drop"] and w["n"] in FILLERS:
            w["drop"] = "HÉSITATION"; removed.append({"type": "HÉSITATION", "debut": w["s"], "fin": w["e"], "texte": w["w"]})
    # passages à ne jamais toucher : "garder": [[debut, fin], ...] en secondes de l'enregistrement d'origine
    def protege(x): return any(a <= x <= b for a, b in P["garder"])
    for w in words:
        if w["drop"] and protege(w["s"]): w["drop"] = None
    removed = [r for r in removed if not protege(r["debut"])]
    keep = [w for w in words if not w["drop"]]
    # 4) SILENCES et TEMPS MORTS entre les mots gardés -> morceaux à garder (vitesse 1) ou à accélérer
    act, afps = screen_activity(SRC)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout)
    g = P["silence_garde"] / 2
    pieces = []   # [debut, fin, vitesse]
    if keep:
        cur = [max(0, keep[0]["s"] - g), keep[0]["e"]]
        for a, b in zip(keep, keep[1:]):
            gap = b["s"] - a["e"]
            if gap <= P["silence_min"] or (protege(a["e"]) and protege(b["s"])):
                cur[1] = b["e"]; continue
            cur[1] = a["e"] + g; pieces.append([cur[0], cur[1], 1.0])
            erreur = any(w["drop"] and a["e"] - .01 <= w["s"] <= b["s"] + .01 for w in words)   # trou laissé par une prise retirée
            if gap >= P["temps_mort"] and not erreur:
                i0, i1 = int((a["e"] + g) * afps), int((b["s"] - g) * afps)
                moving = act[i0:i1].mean() if i1 > i0 else 0
                if moving > P["mouvement_min"]:   # l'écran bouge (chargement, texte qui s'écrit) : accéléré, au plus « duree_max_acceleree » s
                    span = (b["s"] - g) - (a["e"] + g)
                    sp = min(30.0, max(P["acceleration"], span / P["duree_max_acceleree"]))
                    pieces.append([a["e"] + g, b["s"] - g, round(sp, 2)])
                    removed.append({"type": "TEMPS MORT (accéléré x%.0f, %.1f s à l'écran)" % (sp, span / sp), "debut": a["e"], "fin": b["s"], "texte": ""})
                else:
                    seg = act[i0:i1]; hits = np.nonzero(seg > 1.0)[0] if i1 > i0 else []
                    if len(hits):   # écran figé, mais quelque chose apparaît (réponse, page chargée) : on garde ce moment, resserré
                        t0 = max(a["e"] + g, (i0 + hits[0]) / afps - 1.0); t1 = min(b["s"] - g, (i0 + hits[-1]) / afps + 1.5)
                        sp = max(1.0, (t1 - t0) / P["duree_max_acceleree"])
                        pieces.append([t0, t1, round(sp, 2)])
                        removed.append({"type": "TEMPS MORT (coupé, on garde l'apparition à %.0f:%04.1f, %.1f s)" % (t0 // 60, t0 % 60, (t1 - t0) / sp),
                                        "debut": a["e"], "fin": b["s"], "texte": ""})
                    else:
                        removed.append({"type": "TEMPS MORT (coupé)", "debut": a["e"], "fin": b["s"], "texte": ""})
            elif not erreur:
                removed.append({"type": "SILENCE", "debut": a["e"] + g, "fin": b["s"] - g, "texte": ""})
            cur = [b["s"] - g, b["e"]]
        cur[1] = min(dur, cur[1] + g); pieces.append(cur + [1.0])
    pieces = [p for p in pieces if p[1] - p[0] > .04]
    out_dur = sum((b - a) / v for a, b, v in pieces)
    json.dump({"source": SRC, "duree_source": round(dur, 2), "duree_finale": round(out_dur, 2), "morceaux": [[round(a, 3), round(b, 3), v] for a, b, v in pieces],
               "retraits": removed}, open("derush/plan.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    cnt = {}
    for r in removed: cnt[r["type"].split(" (")[0]] = cnt.get(r["type"].split(" (")[0], 0) + 1
    def mmss(x): return f"{int(x // 60):02d}:{x % 60:05.2f}"
    with open("derush/rapport.txt", "w", encoding="utf8") as f:
        f.write(f"Dérushage de {SRC} : {mmss(dur)} -> {mmss(out_dur)} ({100 * (1 - out_dur / dur):.0f} % retiré)\n")
        f.write("Résumé : " + ", ".join(f"{v} {k.lower()}(s)" for k, v in cnt.items()) + "\n\n")
        f.write("À RELIRE en priorité : les REPRISES (le texte retiré, puis la prise gardée).\n\n")
        for r in sorted(removed, key=lambda r: r["debut"]):
            if r["type"] == "SILENCE": continue
            f.write(f"[{mmss(r['debut'])} -> {mmss(r['fin'])}] {r['type']}" + (f" : « {r['texte']} »" if r["texte"] else "")
                    + (f"\n      gardée : « {r['remplacee_par']} »" if r.get("remplacee_par") else "") + "\n")
    print(f"plan : {mmss(dur)} -> {mmss(out_dur)} ; " + ", ".join(f"{v} {k.lower()}(s)" for k, v in cnt.items()))
    print("relire derush/rapport.txt, puis : derush.py appliquer " + SRC)
    sys.exit()

# ------------------------------------------------------------------------------------------------------- appliquer
plan = json.load(open("derush/plan.json", encoding="utf8"))
pieces = plan["morceaux"]
voice = "audio/voice.wav" if os.path.exists("audio/voice.wav") else SRC
fr = probe(SRC, "stream=avg_frame_rate")
try: n_, d_ = fr.split("/"); fps = round(float(n_) / float(d_))
except Exception: fps = 30
fps = 60 if fps > 45 else 30
tmp = "derush/morceaux"; os.makedirs(tmp, exist_ok=True)
lst, T, words_out = [], 0.0, []
segs = json.load(open("audio/words.json", encoding="utf8"))
allw = [w for s in segs for w in s["words"] if w["w"].strip()]
for q, (a, b, v) in enumerate(pieces):
    # durée de sortie arrondie à l'image en CUMULÉ : aucune dérive son/image, même sur 400 morceaux
    o0, o1 = round(T * fps), round((T + (b - a) / v) * fps); nfr = o1 - o0
    if nfr <= 0: continue
    outd = nfr / fps
    # horodatage refait image par image depuis 0 : sinon chaque morceau démarre une image en retard et le décalage
    # s'additionne à l'assemblage (+1 image par morceau, soit des secondes sur une vidéo de 50 min)
    vf = (f"setpts=PTS/{v}," if v != 1 else "") + f"fps={fps},setpts=N/{fps}/TB"
    af = (f"atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={max(0, b - a - .008):.4f}:d=0.008,apad,atrim=duration={outd:.4f}"
          if v == 1 else f"anullsrc=r=48000:cl=mono,atrim=duration={outd:.4f}")
    f_ = f"{tmp}/m{q:05d}.mkv"
    # la voix est relue depuis le début avec atrim (précis à l'échantillon) ; l'image part de « a » (-ss précis au réencodage)
    enc = ["-frames:v", str(nfr), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
           "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "1", f_]
    if v == 1:
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a - .5 / fps):.4f}", "-i", SRC, "-i", voice,
               "-filter_complex", f"[0:v]{vf}[vv];[1:a]{af}[aa]", "-map", "[vv]", "-map", "[aa]"] + enc
    else:   # temps mort accéléré : image en accéléré, sans voix
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a - .5 / fps):.4f}", "-t", f"{b - a:.4f}", "-i", SRC, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono",
               "-filter_complex", f"[0:v]{vf}[vv];[1:a]atrim=duration={outd:.4f}[aa]", "-map", "[vv]", "-map", "[aa]"] + enc
    subprocess.run(cmd, check=True)
    lst.append(f"file 'm{q:05d}.mkv'")
    if v == 1:
        for w in allw:
            if w["s"] >= a - .01 and w["e"] <= b + .01:
                words_out.append({"w": w["w"], "s": round(T + (w["s"] - a), 3), "e": round(T + (w["e"] - a), 3)})
    T = o1 / fps
    if q % 25 == 0: print(f"  morceau {q + 1}/{len(pieces)}")
open(f"{tmp}/liste.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/liste.txt", "-c", "copy", "-avoid_negative_ts", "make_zero", "derush/assemble.mkv"], check=True)
os.makedirs("assets", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "derush/assemble.mkv", "-map", "0:v", "-c:v", "copy", "assets/ecran_derushe.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "derush/assemble.mkv", "-map", "0:a", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                "audio/voice_tight.wav"], check=True)
# mots recalés, regroupés en phrases (pour les sous-titres et le montage)
out, cur = [], []
for w in words_out:
    cur.append(w)
    if w["w"].rstrip()[-1:] in ".!?": out.append(cur); cur = []
if cur: out.append(cur)
json.dump([{"start": g[0]["s"], "end": g[-1]["e"], "text": " ".join(x["w"] for x in g), "words": g} for g in out],
          open("audio/words_tight.json", "w", encoding="utf8"), ensure_ascii=False, indent=0)
print(f"assets/ecran_derushe.mp4 + audio/voice_tight.wav + audio/words_tight.json prêts ({T / 60:.1f} min)")
print("ensuite : dans shots.py, BASE = \"ecran_derushe.mp4\" et MODE = \"tutoriel\" (voir references/tutoriel-long.md)")
