# EXEMPLE DE RÉFÉRENCE MontageFlow : le niveau minimum attendu. Ne pas le copier tel quel :
# chaque vidéo a ses propres plans, mais avec cette densité, cette variété et des mots-repères exacts.
# Résultat de build.py : « Direction artistique : 100/100 (18 plans, 16 types, 19 plans/min) », aucun mot-repère manquant.
# Fichiers d'assets utilisés : screens/github.png (capture), logos/*.png (logos des outils).
#
# Voix off (script.txt) :
#   Tu passes encore trois heures sur un seul montage ? Regarde ça. Cette vidéo a été montée en dix minutes, 
#   sans logiciel de montage. Avant, je faisais tout à la main dans CapCut. Aujourd'hui, j'utilise un skill 
#   gratuit qui s'appelle MontageFlow. Le principe est simple. Tu donnes ta voix off, l'IA cale chaque mot, et tu 
#   récupères une vidéo finie. Sur un montage classique, tu perds environ trois heures. Avec MontageFlow, 
#   c'est dix minutes. Ça marche avec Claude, Gemini et Antigravity. Étape un, tu crées ton style. Étape 
#   deux, tu donnes ta voix. Étape trois, tu valides le storyboard. Et le résultat coûte zéro franc. Si ça 
#   t'aide, abonne-toi à la chaîne.

ROAD = ["ton style", "ta voix", "le storyboard"]   # feuille de route partagée par les plans path

SHOTS = [
    # ACCROCHE : le problème, tout de suite
    dict(at="Tu passes encore", kind="words", lines=[["3", "HEURES"], ["SUR UN MONTAGE ?"]], gold={"3", "HEURES"}),
    dict(at="Regarde ça", kind="screen", still=True, src="screens/github.png", label="github.com/jcdigital45/montageflow"),
    dict(at="Cette vidéo a été", kind="gauge", label="10 minutes", accent_word="minutes", at_word="minutes"),
    dict(at="sans logiciel de montage", kind="strike2", old="logiciel de montage", new="10 minutes de code", strike_at="logiciel", new_at="montage"),
    # AVANT / APRÈS
    dict(at="Avant, je faisais", kind="pick2", left=("AVANT", "tout à la main", "main"), right=("AUJOURD'HUI", "un skill gratuit", "CapCut")),
    dict(at="Aujourd'hui, j'utilise", kind="chips", items=[("un skill gratuit", "gold", "gratuit")]),
    dict(at="qui s'appelle MontageFlow", kind="chapter", no="01", name="MONTAGEFLOW", sub="le skill gratuit"),
    # LE PRINCIPE
    dict(at="Le principe est simple", kind="webvideo", top="le principe", bottom="est simple", play_at="simple"),
    dict(at="Tu donnes ta voix", kind="flow", items=[("file", "ta voix off", "voix"), ("claude", "l'IA cale", "cale"), ("check", "chaque mot", "mot")]),
    dict(at="et tu récupères", kind="filmstrip", label="MP4", sub="vidéo finie", out_at="vidéo", sub_at="finie"),
    # CHIFFRES
    dict(at="Sur un montage classique", kind="bars2", title="temps par vidéo", a=("MontageFlow", 10), b=("montage classique", 180), b_at="heures"),
    dict(at="Avec MontageFlow, c'est", kind="receipt", head="ton temps", total="10 min", total_at="minutes", lines=[("Avec", "Calage des mots", "auto"), ("MontageFlow", "Animations", "auto")]),
    # COMPATIBILITÉ
    dict(at="Ça marche avec Claude", kind="cards", title="COMPATIBLE", arrows=True, items=[("Claude", "img:logos/claude.png", "Claude", "app + Claude Code", "g"), ("Gemini", "img:logos/gemini.png", "Gemini", "Gemini CLI", "g"), ("Antigravity", "img:logos/capcut.png", "Antigravity", "skills", "g")]),
    # FEUILLE DE ROUTE
    dict(at="Étape un", kind="path", mode="intro", ats=["un", "crées", "style"]),
    dict(at="Étape deux", kind="path", act=1),
    dict(at="Étape trois", kind="path", act=2),
    # PRIX
    dict(at="Et le résultat coûte", kind="meter", mode="vanish", label="ce que tu paies"),
    # APPEL À L'ACTION
    dict(at="Si ça t'aide", kind="subscribe", hint="si ça t'aide…", sub_at="abonne-toi"),
]
