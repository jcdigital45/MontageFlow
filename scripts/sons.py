# Bibliothèque de sons de MontageFlow (tous CC0 : gratuits, même pour des vidéos monétisées).
#   python <skill>/scripts/sons.py liste [catégorie]     -> les catégories, ou les sons d'une catégorie
#   python <skill>/scripts/sons.py page                  -> sons_apercu.html dans le dossier de travail : écouter et comparer
#   python <skill>/scripts/sons.py choisir <nom> <fichier>  -> copie ce son dans sfx/<nom>.<ext> (il remplace celui du kit)
#        <nom> : whoosh, pop, click, ding, typing, error, hit, boom, riser, swoosh, success
#        <fichier> : chemin donné par « liste » ou « page », ex. bibliotheque/transition/fs-786514-swoosh-v2.ogg
import collections, html, json, os, pathlib, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _root import find_root

SONS = pathlib.Path(__file__).resolve().parent.parent / "sons"
MAN = json.loads((SONS / "sons.json").read_text(encoding="utf8"))["sons"]
NOMS = ["whoosh", "pop", "click", "ding", "typing", "error", "hit", "boom", "riser", "swoosh", "success", "scratch"]
cmd = sys.argv[1] if len(sys.argv) > 1 else "liste"

if cmd == "liste":
    cats = collections.Counter(x["categorie"] for x in MAN)
    if len(sys.argv) > 2:
        for x in MAN:
            if x["categorie"] == sys.argv[2]: print(f'{x["fichier"]:72} {x["duree"] or "?":>5} s')
    else:
        for c, n in sorted(cats.items()): print(f"{c:16} {n} sons")
        print("\nAmbiances sonores (design.json \"sfx_theme\") : " + ", ".join(sorted(p.name for p in (SONS / "ui").iterdir() if p.is_dir())))
elif cmd == "page":
    root = find_root(); out = root / "sons_apercu.html"
    by = collections.defaultdict(list)
    for x in MAN: by[x["categorie"]].append(x)
    rows = []
    for c in sorted(by):
        rows.append(f'<h2>{html.escape(c)} <small>({len(by[c])})</small></h2><div class="g">')
        for x in by[c]:
            src = (SONS / x["fichier"]).resolve().as_uri()
            rows.append(f'<div class="s"><code>{html.escape(x["fichier"])}</code><span>{x["duree"] or "?"} s</span>'
                        f'<audio controls preload="none" src="{src}"></audio></div>')
        rows.append("</div>")
    out.write_text(f'''<!doctype html><html lang="fr"><meta charset="utf-8"><title>Sons MontageFlow</title>
<style>body{{font:15px system-ui;margin:30px;background:#111;color:#eee}}h1{{margin:0 0 6px}}h2{{margin:28px 0 8px;color:#F2C200}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:10px}}.s{{background:#1d1d22;padding:10px;border-radius:10px}}
code{{display:block;font-size:12px;color:#aaa;word-break:break-all}}span{{font-size:12px;color:#777}}audio{{width:100%;margin-top:6px}}</style>
<h1>Bibliothèque de sons MontageFlow</h1><p>{len(MAN)} sons, tous CC0. Pour en garder un :
<code>python &lt;skill&gt;/scripts/sons.py choisir whoosh bibliotheque/transition/...</code></p>{"".join(rows)}</html>''', encoding="utf8")
    print(f"ouvre dans ton navigateur : {out}")
elif cmd == "choisir":
    if len(sys.argv) < 4 or sys.argv[2] not in NOMS: sys.exit("usage : sons.py choisir <" + "|".join(NOMS) + "> <fichier>")
    nom, rel = sys.argv[2], sys.argv[3]; src = SONS / rel
    if not src.exists(): sys.exit(f"introuvable : {rel} (voir sons.py liste)")
    dst_dir = find_root() / "sfx"; dst_dir.mkdir(exist_ok=True)
    for old in dst_dir.glob(nom + ".*"): old.unlink()
    shutil.copy2(src, dst_dir / (nom + src.suffix)); print(f"sfx/{nom}{src.suffix} <- {rel}")
else:
    sys.exit("commandes : liste | page | choisir")
