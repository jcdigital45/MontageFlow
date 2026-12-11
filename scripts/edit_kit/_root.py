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

def sons_dir():
    """Dossier de la bibliothèque de sons. Version GitHub : <skill>/sons/. Version .skill (Claude) :
    les sons sont dans <skill>/sons/sons.zip et sont décompressés une fois dans <dossier de travail>/.montageflow-sons/."""
    import zipfile
    skill = pathlib.Path(__file__).resolve().parent.parent
    if skill.name == "scripts": skill = skill.parent
    base = skill / "sons"
    if (base / "bibliotheque").is_dir(): return base
    z = base / "sons.zip"
    if not z.exists(): return base
    cache = find_root() / ".montageflow-sons"
    if not (cache / "sons.json").exists() or (cache / "sons.json").stat().st_mtime < z.stat().st_mtime:
        print("  décompression de la bibliothèque de sons (une seule fois)…")
        with zipfile.ZipFile(z) as f: f.extractall(cache)
        (cache / "sons.json").touch()
    return cache
