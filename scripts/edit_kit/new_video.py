# Start a new video: python <skill>/scripts/edit_kit/new_video.py videos/my_video
# Makes audio/ (put voice.mp3 here), assets/ (your screenshots, recordings, b-roll, GIFs, logos), renders/ and a starter shots.py.
import pathlib, shutil, sys
KIT = pathlib.Path(__file__).resolve().parent
V = pathlib.Path(sys.argv[1])
for d in ("audio", "assets/screens", "assets/broll", "assets/gifs", "assets/logos", "renders"): (V / d).mkdir(parents=True, exist_ok=True)
if not (V / "shots.py").exists(): shutil.copy(KIT / "shots_template.py", V / "shots.py")
S = KIT.parent
print(f"""prêt : {V}
ensuite :
  1. mets ta voix off dans {V / 'audio' / 'voice.mp3'}
  2. cd {V / 'audio'} && python {S / 'transcribe.py'} voice.mp3 ../script.txt && python {S / 'tighten.py'}
  3. remplis {V / 'shots.py'} (types de plans : references/types-de-plans.md)
  4. python {KIT / 'build.py'} {V}  puis  python {KIT / 'storyboard.py'} {V}""")
