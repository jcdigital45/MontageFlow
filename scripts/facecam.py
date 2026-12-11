# Face caméra (ou toute vidéo où l'on parle) comme base du montage.
# À lancer dans videos/<nom>/audio/ :
#   1. python <skill>/scripts/facecam.py extraire ../source.mp4      -> voice.mp3 (le son de la vidéo)
#   2. python <skill>/scripts/transcribe.py voice.mp3 ../script.txt && python <skill>/scripts/tighten.py
#   3. python <skill>/scripts/facecam.py couper ../source.mp4        -> ../assets/facecam.mp4, coupée EXACTEMENT comme la voix
#      (sans tighten.py : facecam.py copier ../source.mp4  -> la vidéo telle quelle, la voix reste voice.mp3)
# Puis dans shots.py : FACECAM = "facecam.mp4"
import json, os, subprocess, sys

if len(sys.argv) < 3 or sys.argv[1] not in ("extraire", "couper", "copier"):
    sys.exit("usage : python facecam.py extraire|couper|copier <video source>")
cmd, src = sys.argv[1], sys.argv[2]
out = os.path.join("..", "assets", "facecam.mp4")

def probe_fps(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate",
                        "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip()
    try:
        n, d = r.split("/"); f = float(n) / float(d)
    except Exception:
        f = 30.0
    return 60 if f > 45 else 30          # fréquence fixe : 30 ou 60 images/s

if cmd == "extraire":
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", "1", "-ar", "48000", "-b:a", "192k", "voice.mp3"], check=True)
    print("voice.mp3 prêt : lance transcribe.py puis tighten.py, puis 'facecam.py couper'")
    sys.exit()

os.makedirs(os.path.dirname(out), exist_ok=True)
if cmd == "copier":
    fps = probe_fps(src)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", f"fps={fps}", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "18", "-pix_fmt", "yuv420p", out], check=True)
    print(f"{out} prêt (non coupée) : garde voice.mp3 comme voix, sans voice_tight.wav")
    sys.exit()

# couper : mêmes segments que tighten.py, calés image par image sans dérive (aucune erreur qui s'accumule)
if not os.path.exists("cuts.json"): sys.exit("cuts.json introuvable : lance d'abord tighten.py")
cuts = json.load(open("cuts.json", encoding="utf8"))
if cuts.get("holds"): print("  ! des pauses ajoutées (HOLDS) existent : la vidéo ne les a pas, la synchro peut glisser")
segs = cuts["segments_kept"]; fps = probe_fps(src)
parts, T = [], 0.0
for a, b in segs:
    o0, o1 = round(T * fps), round((T + b - a) * fps); T += b - a
    n = o1 - o0
    if n <= 0: continue
    s0 = round(a * fps)
    parts.append(f"between(n\\,{s0}\\,{s0 + n - 1})")
filt = f"[0:v]fps={fps},select='{'+'.join(parts)}',setpts=N/({fps}*TB)[v]"
open("facecam_filter.txt", "w").write(filt)
_args = ["-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out]
# FFmpeg 7+ : -/filter_complex ; versions plus anciennes : -filter_complex_script
if subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-/filter_complex", "facecam_filter.txt"] + _args, capture_output=True).returncode:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex_script", "facecam_filter.txt"] + _args, check=True)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
print(f"{out} prêt : {dur:.1f} s (voix resserrée : {T:.1f} s, {len(parts)} morceaux)")
if abs(dur - T) > 0.1: print("  ! la durée vidéo et la durée voix diffèrent de plus de 0,1 s : vérifie la synchro")
