# Dossier de travail du créateur (celui qui contient brand/, sfx/ et videos/).
# Ordre : variable MF_ROOT, sinon le premier dossier parent (depuis le dossier courant) qui contient brand/ ou sfx/, sinon le dossier courant.
import os, pathlib
def find_root():
    env = os.environ.get("MF_ROOT")
    if env: return pathlib.Path(env).resolve()
    here = pathlib.Path.cwd().resolve()
    for p in [here, *here.parents]:
        if (p / "brand").is_dir() or (p / "sfx").is_dir(): return p
    return here
# Langue de la voix off (Whisper) : MF_LANG (défaut fr) ; modèle : MF_WHISPER (défaut small, multilingue)
LANG = os.environ.get("MF_LANG", "fr")
MODEL = os.environ.get("MF_WHISPER", "small" if LANG != "en" else "small.en")
