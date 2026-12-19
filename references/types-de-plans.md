# Types de plans (`shots.py`)

Un `dict(...)` par plan dans le `shots.py` de la vidéo. Chaque plan a besoin de :
- `at` : les premiers mots sur lesquels il démarre, tels qu'ils sont dans la transcription (`audio/words_tight.json`) ;
- `kind` : un des types ci-dessous.

Tout plan peut aussi prendre `sfx="whoosh"` (ou `pop`) pour un son sur sa première image. Et aussi `trans="zoom"|"flou"|"glisse"|"coupe"` (transition d'entrée, sinon celle du style) et `camera=False` (pas de léger mouvement de caméra). Couleurs et polices viennent de `brand/design.json`. Dans les exemples, **gold** veut dire la couleur d'accent du créateur. Les fichiers sont des chemins dans le dossier `assets/` de la vidéo.

Les options en `..._at`, et le dernier élément d'un tuple, sont des mots-repères dans le plan : l'animation tombe sur ce mot.

Les noms des options (`kind`, `lines`, `gold`, `items`…) restent en anglais : c'est le moteur qui les lit. Seuls les textes et les mots-repères sont en français.

## Réglages en haut de shots.py
```python
FORMAT = "16:9"          # ou "9:16" pour un reel (TikTok, Shorts, Reels)
FACECAM = "facecam.mp4"  # vidéo face caméra préparée par scripts/facecam.py (sinon : ne pas mettre la ligne)
PIP = True               # 16:9 : bulle ronde du visage en bas à droite sur les plans graphiques
SPLIT = True             # 9:16 : écran en haut, visage en bas (défaut) ; False = écran seul au centre
CADRAGE = "50% 35%"      # position du visage dans la vidéo (horizontal vertical), pour bien le cadrer
SOUS_TITRES = True       # sous-titres animés incrustés (défaut : design.json "sous_titres_actifs", sinon oui)
SOUS_TITRES_MAX = 30     # caractères max par ligne de sous-titres (défaut 28 en 16:9, 20 en 9:16)
MUSIQUE = "fond.mp3"     # musique de fond (dans musique/ ou assets/) : tempo, coupes calées, ducking sous la voix
MUSIQUE_VOLUME = 0.28    # volume de la musique (0 à 1) ; MUSIQUE_SYNC = False pour ne pas caler les coupes
RENDU = "4k"            # rendu 3840x2160 (défaut 1080p) ; aussi "rendu": "4k" dans design.json
ECRAN_FIN = 10           # écran de fin YouTube de 10 s (5 à 20, 16:9 seulement) ; CHAINE = "JC DIGITAL" ; ECRAN_FIN_TEXTE = "..."
```
En 9:16, les plans graphiques (écrans, schémas, cartes…) sont posés en 16:9 réduit ; `full` et `face` remplissent tout l'écran, `words` s'affiche en natif. Un plan précis peut prendre `pip=False` (pas de bulle) ou `seul=True` (reel : pas de visage en bas).

## Face caméra
Trois traitements (voir `references/rythme-et-montage.md`) : visage seul, infos par-dessus, plein écran graphique.
- **face** : le visage du créateur, parfaitement synchronisé avec sa voix. Options :
  - `titre=("Jean-Claude", "JC DIGITAL")`, `titre_at="Jean-Claude"` : bandeau nom en bas à gauche, qui glisse sur le mot ;
  - `texte="monter une vidéo face caméra"`, `gold={"face"}`, `texte_at="monter"` : gros texte en haut, avec les mots exacts du script ;
  - `zoom_at="incroyable"` : zoom rapide (punch-in) sur le mot ; `zoom=1.1` : léger zoom fixe ;
  - `cadrage="50% 30%"` : recadrage pour ce plan seulement.
  `dict(at="bonjour je suis", kind="face", titre=("Jean-Claude", "JC DIGITAL"), titre_at="Jean-Claude")`
  `dict(at="et aujourd'hui", kind="face", texte="monter une vidéo face caméra", gold={"face", "caméra"}, zoom_at="monter")`
  - `infos=[...]` : infos sur le côté du visage (`cote="droite"` ou `"gauche"`), une à la fois, chacune sur son mot :
    `("mot", "GRATUIT", "gratuit")`, `("chiffre", 12500, " abonnés", "en 30 jours", "abonnés")` (valeur, suffixe, légende, mot où la valeur se pose),
    `("liste", [("ton style", "style"), ("ta voix", "voix")])`, `("logo", "logos/claude.png", "Claude")`.
  `dict(at="j'ai gagné", kind="face", infos=[("chiffre", 12500, "", "abonnés en 30 jours", "abonnés")])`

## Titre de scène (sur n'importe quel plan sauf `face` et `full`)
`titre_scene="Pour continuer…"` : un titre en haut de l'écran, le contenu du plan descend et se réduit un peu pour lui laisser la place. Deux plans de suite avec le même titre : le titre reste en place (continuité) et le contrôle de variété les accepte.

## Fil rouge (des objets qui reviennent et évoluent : la vidéo raconte une histoire)
- **etapes** : les mêmes cartes d'étapes reviennent d'un plan à l'autre avec leur état. Définir une fois dans shots.py :
  `ETAPES = [("Installer", "installer"), ("Connecter", "connecter"), ("Configurer", "configurer"), ("Lancer", "lancer")]`
  - présentation : `dict(at="dans cette vidéo", kind="etapes", titre_scene="La méthode complète")`
  - une étape qui casse : `cassee=2, cassee_at="sautez", alerte="ça ne marchera pas", alerte_at="marchera"`
  - cocher sur les mots : `coche=[("Alors", 0), ("restez", 1), ("bien", 2), ("fin", 3)]` ; `faites=2` (déjà cochées) ; `actuelle=1` (mise en avant)
  - icônes : installer, connecter, configurer, lancer, reglage, cle, terminal, nuage, cadenas, eclair, code, dossier, lecture, etoile, argent, check, croix.
- **term** qui évolue : refaire le même terminal (mêmes premières lignes) d'un plan à l'autre en changeant son état :
  `progression=("Construction", 82, "projet")` (barre qui se remplit jusqu'au mot), `teinte="rouge"` (erreur) ou `"vert"` (succès).

## Badge massif
- **badge** : gros chiffre ou mot dans un bloc sombre avec poignées aux coins (façon logiciel de design), pastille au-dessus, sous-titre espacé.
  `dict(at="Et pour continuer", kind="badge", etiquette="Plan Pro · Plan Max", texte="100 $", sous="par mois", at_word="100")` (option `taille` en px, défaut 220).

## Scène sur mesure (quand aucun plan tout fait ne colle)
- **scene** : l'agent écrit lui-même le HTML, le CSS et l'animation GSAP de ce plan, en gardant la synchro, les sous-titres, les sons et le contrôle qualité.
  - `html=` et `css=` : en coordonnées 1920×1080 ; mettre `{id}` devant chaque id (`id="{id}boite"`) pour qu'ils restent uniques ;
  - `js=` : instructions `tl.fromTo(...)` / `tl.to(...)` ; `@mot` = l'instant où ce mot est prononcé dans le plan, `@debut` / `@fin` = début et fin du plan (`@mot+.2` marche) ;
  - `sons=[("whoosh", "mot"), ("ding", "mot")]` ;
  - préférer les couleurs de la palette de référence (encre #1F1E1D, accent #F2C200, cartes #FFFFFF, filets #E3DFD4) pour suivre le style, et les durées/courbes de `references/principes-animation.md` ;
  - aucune ressource en ligne : images et vidéos dans `assets/`.
  Exemples complets (câble qui branche deux fenêtres, abonnement barré) : `references/exemple-fil-rouge.py`.

## Graphiques animés (la valeur finale se pose pile sur `at_word`)
- **compteur** : gros chiffre qui compte. `dict(at="j'ai gagné", kind="compteur", valeur=12500, suffixe=" abonnés", label="en 30 jours", at_word="abonnés")` (options : `prefixe`, `decimales`, `depart`, `taille` en px pour un nombre long).
- **donut** : anneau de pourcentage. `dict(at="la plupart des vues", kind="donut", pourcent=73, label="des vues viennent des Shorts", at_word="Shorts")`
- **courbe** : courbe qui se trace, dernier point mis en avant. `dict(at="mes abonnés sont passés", kind="courbe", titre="abonnés", points=[("jan", 120), ("fév", 340), ("mars", 900)], at_word="900")`
- **classement** : barres horizontales classées, le gagnant s'allume. `dict(at="mes vues viennent", kind="classement", titre="d'où viennent mes vues", items=[("YouTube", 62), ("TikTok", 25), ("Facebook", 13)], suffixe=" %", at_word="YouTube")` (options : `gagnant=0`, `trier=False`).
Uniquement de vrais chiffres, dits dans la voix ou donnés par le créateur.

## Texte et punch
- **words** : gros mots qui montent sur la voix. Les mots listés dans `gold` prennent l'accent.
  `dict(at="voici 10 outils", kind="words", lines=[["10", "OUTILS"]], gold={"10"}, size=230)`
- **chips** : petits labels qui apparaissent sur leurs mots. Couleurs : `"gold"`, `"red"` ou `"green"`.
  `dict(at="pas de blabla", kind="chips", items=[("pas de blabla", "gold", "blabla"), ("pas d'installation compliquée", "gold", "installation")])`
- **strike2** : l'ancienne idée est barrée, la nouvelle monte en dessous.
  `dict(at="ce n'est pas la vitesse", kind="strike2", old="la vitesse de frappe", new="les outils qu'on connaît", strike_at="vitesse", new_at="outils")`
- **chapter** : carton de chapitre numéroté. `dict(at="première étape", kind="chapter", no="01", name="PLAN", sub="avant le code")`

## Comparer et mesurer
- **pick2** : deux cartes côte à côte, chacune apparaît sur son mot (versus).
  `dict(at="alors utilise", kind="pick2", left=("DÉBUTANT", "tape vite", "débutant"), right=("EXPÉRIMENTÉ", "connaît les outils", "expérimenté"))`
- **bars2** : deux barres comparées, la seconde pousse sur `b_at`. Vrais chiffres uniquement.
  `dict(at="un prompt coûte", kind="bars2", title="tokens", a=("un skill", 1), b=("dix prompts collés", 9), b_at="prompts")`
- **gauge** : une aiguille qui bascule dans l'accent sur `at_word`.
  `dict(at="ce qui fait la différence", kind="gauge", label="fait la différence", accent_word="différence", at_word="différence")`
- **meter** : une rangée de blocs qui disparaissent (`mode="vanish"`) ou se remplissent jusqu'à la limite (`mode="fill"`).
  `dict(at="mes tokens ont fondu", kind="meter", mode="vanish", label="mes tokens")`
- **tries** : cinq essais ratent un par un jusqu'au dernier qui marche sur `ok_at`. Optionnel : `win_label` + `win_at`.
  `dict(at="alors j'ai testé", kind="tries", ok_at="marché")`

## Schémas et cartes
- **flow** : icônes reliées par des flèches, chacune sur son mot. Icônes : `folder`, `file`, `terminal`, `browser`, `map`, `github`, `cube`, `image`, `check`, `lock`, `eye`, `claude`.
  `dict(at="un skill c'est un dossier", kind="flow", items=[("folder", "un petit dossier", "dossier"), ("file", "des instructions", "instructions"), ("check", "utilisé au besoin", "besoin")])`
- **nodes** : une idée centrale avec des points autour, reliés par des lignes qui se tracent sur leurs mots. Chaque élément : `(label, x, y, mot)`.
  `dict(at="quand ça n'a pas marché", kind="nodes", items=[("comment ça marche", 960, 190, "marche"), ("les limites", 1480, 830, "limites"), ("pourquoi ça coûte", 440, 830, "coûte")])`
- **hub** : une carte floutée de toute la vidéo, avec l'élément en cours net. **card** : une carte de sujet pour l'élément `n`. Les deux lisent `REPOS` dans shots.py :
  ```python
  REPOS = [("01", "EXCALIDRAW", "esquisser avant de construire"), ("02", "DEVDOCS", "toute la doc au même endroit")]
  HUBLABEL = "outils"
  ```
  - `dict(at="voici les outils", kind="hub", mode="intro")`
  - `dict(at="le premier c'est", kind="card", n=0)`

## Écrans et images
- **screen** : une fenêtre avec un enregistrement ou une capture (`still=True`).
  `dict(at="alors j'ai ouvert", kind="screen", src="screens/site.mp4", label="site.com", mstart=2.0)`
  - `mark=(x, y, w, h), mark_at="tarifs"` encadre la chose exacte que tu nommes, un seul par écran.
  - Dans la fenêtre, x et y se mesurent sur une zone de 1728×884.
- **full** : b-roll plein écran, toujours propre : aucun texte par-dessus.
  `dict(at="chaque matin", kind="full", src="broll/bureau.mp4", mstart=1.5)`
- **split** : avant / après côte à côte.
  `dict(at="ton appli instantanément", kind="split", fit=True, left=dict(src="rec/avant.mp4", tag="avant"), right=dict(src="rec/apres.mp4", tag="après"))`
- **gif** : un GIF ou mème encadré, jamais étiré au-delà de sa durée. Le définir une fois dans shots.py, puis l'utiliser :
  - `GIFS = {"react": ("gifs/react.mp4", 966, 726, 3.0)}` (fichier, largeur, hauteur, secondes). Créer le fichier avec `python <skill>/scripts/gif2mp4.py in.gif out.mp4 3`.
  - `dict(at="perdre une heure", kind="gif", g="react", cap="perdre une heure", gold={"heure"})`
- **film** : quelques clips à la suite. `dict(at="voici ce que ça a donné", kind="film", items=[...])` (copier la forme d'un élément dans `scripts/edit_kit/build.py`).
- **rec** : un emplacement pour un enregistrement pas encore fait. `dict(at="regarde ça", kind="rec", no="03", label="le test de connexion", what="à enregistrer : clic sur connexion, montrer l'erreur")`

## Vraies applis recréées
- **chat** : une fenêtre de chat. Chaque ligne : `(type, texte, mot)` : `you` tape le prompt ; `claude`, `tool`, `out`, `err` et `ok` répondent.
  `dict(at="je lui ai demandé", kind="chat", title="suivi-habitudes", lines=[("you", "Crée un suivi d'habitudes avec des séries", None), ("claude", "C'est parti. Voici le plan…", "plan")])`
- **term** : un terminal. Types de ligne : `cmd` (tapée), `out`, `err`, `ok`, `rl`.
  `dict(at="ou une seule ligne", kind="term", title="Terminal", lines=[("cmd", "npm run build", None), ("err", "Error: module not found", "erreur")])`
- **file** : un vrai fichier texte dans une fenêtre, avec la ligne prononcée surlignée. Définir le fichier dans shots.py :
  - `FILES = {"plan": ("plan.md", ["# Plan", "1. connexion", "2. tableau de bord"])}`
  - `dict(at="le plan dit", kind="file", file="plan", marks=[(1, "connexion")])`
- **prompts** : une pile de cartes de prompts sauvegardés. `dict(at="j'ai sauvegardé plein de prompts", kind="prompts", label="prompt sauvegardé", n=22)`
- **sketch** : une maquette grise d'appli. `ui` parmi `landing`, `form`, `wall`, `prompt`, `spec`, `code`, `reader` ; `prompt` utilise `text`.
  `dict(at="les résultats étaient nuls", kind="sketch", ui="landing", chips=[("les résultats étaient nuls", "red", "nuls")])`
- **ytwall** : un mur de vraies vidéos YouTube. Les lister dans shots.py, puis afficher la série :
  - `YT_HYPE = [("thumbs/a.jpg", "Titre", "Chaîne", "1,2 M de vues"), ...]`
  - `dict(at="tout le monde publie", kind="ytwall", set="hype")`

## Feuille de route, cartes et motion design
- **path** : feuille de route en pointillés ondulés avec nœuds numérotés, coches au rappel et vignettes de récap optionnelles. Définir `ROAD = ["étape 1", "étape 2", ...]` dans shots.py (ou `items=[...]`).
  - Intro : `dict(at="voici le plan", kind="path", mode="intro", ats=["marque", "recherche", "montage"])` (optionnel : `blur_last=True, unblur_at="perso"`).
  - Rappel à l'étape `n` : `dict(at="ensuite", kind="path", act=1)`.
  - Récap : `dict(at="récapitulons", kind="path", mode="recap", stills=["still1.jpg", "still2.jpg"])`.
- **cards** : cartes inclinées avec icône, badge coche (`"g"`) ou croix (`"x"`) et flèches dessinées (`arrows=True`).
  - `dict(at="trois choses comptent", kind="cards", title="LA BASE", arrows=True, items=[("accroche", "wand", "Accroche", "15 premières s", "g"), ("rythme", "clock", "Rythme", "toutes les 2-3 s", "g")])`
- **compare** : comparaison en deux colonnes avec coches animées et gagnant en surbrillance (`hl="L"` ou `"R"`).
  - `dict(at="voici la comparaison", kind="compare", hl="L", left=("Outil A", "logos/a.png", [("rapide", "tourne en local"), ("gratuit", "open source")]), right=("Outil B", "logos/b.png", [("cloud", "abonnement requis")]))`
- **receipt** : ticket de caisse dont les lignes apparaissent sur leurs mots + gros total tamponné.
  - `dict(at="combien ça coûte", kind="receipt", head="ce que ça coûte", total="0 FCFA", total_at="gratuit", lines=[("montage", "Montage", "0"), ("musique", "Musique", "0")])`
- **workflow** : deux outils qui se combinent par des flèches dessinées en un seul workflow + horloge + jauge.
  - `dict(at="mon workflow combine les deux", kind="workflow", left=("Outil A", "logos/a.png"), right=("Outil B", "logos/b.png"), result="mon workflow", start_at="combine", merge_at="deux", fast_at="rapide", meter_at="limite")`
- **hfskill** (ou **skillconnect**) : relie une appli à un moteur via un dossier de skill qui glisse.
  - `dict(at="comment ça se connecte", kind="hfskill", app=("Mon appli", "logos/app.png"), target="moteur de rendu", skill="skill de montage", target_at="moteur", q_at="sait", skill_at="skill")`
- **tracks** : timeline multipiste avec images clés (`(mot, x_px, label, en_or)`) et tête de lecture.
  - `dict(at="chaque couche est calée", kind="tracks", rows=[("image", [("image", 220, "0:01", True)]), ("son", [("son", 480, "0:03", False)])])`
- **filmstrip** : images empilées qui deviennent, par une flèche dessinée, une icône lecture MP4.
  - `dict(at="rendu image par image", kind="filmstrip", label="MP4", sub="sur ton ordinateur", out_at="MP4", sub_at="ordinateur")`
- **webvideo** : maquette de navigateur dessinée avec bouton lecture et barre de progression.
  - `dict(at="vois ça comme une page web", kind="webvideo", top="une page web", bottom="qui se lit comme une vidéo", play_at="lit")`
- **filecard** : aperçu propre d'un fichier dont les nouvelles lignes s'allument à leur apparition : `(mot, texte_ligne, nouvelle)`.
  - `dict(at="il enregistre la règle", kind="filecard", title="brand/design.md", lines=[(None, "## Règles", False), ("boucle", "2026-12-11 : les GIF jouent une fois", True)])`
- **subscribe** : boutons « J'aime » et « S'abonner » avec un curseur animé qui clique sur les deux.
  - `dict(at="si ça t'aide", kind="subscribe", hint="si ça t'aide…", sub_at="abonne")`

## Vertical (reels)
Avec `FORMAT = "9:16"`, le kit construit en 1080×1920 (voir « Réglages » en haut). Toujours vérifier le storyboard : un plan graphique très chargé peut être trop petit en vertical ; dans ce cas, le découper en deux plans plus simples.

## Scènes studio
`phrase`, `chiffre`, `capture3d`, `arc`, `blocs`, `horloge`, `cartes`, `cubes`, `calendrier`, `comparatif`, `fin`, et l'option `suite=` (le plan se pose par-dessus le précédent, qui reste) : voir `references/scenes-studio.md`. Elles marchent dans tous les styles, mais elles sont faites pour `halo`, `studio` et `ciel`.
