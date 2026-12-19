---
name: montageflow
description: Monte en code une vidéo YouTube 16:9 ou un reel 9:16 (TikTok, Shorts) à partir d'une voix off ou d'une vidéo face caméra, dans le style du créateur, rendue avec HyperFrames. Couvre aussi le design system, le profil du créateur et la préparation du script et de l'audio. À utiliser pour « monte cette vidéo », « fais le montage », « crée mon design system », « prépare mon script / ma voix off ».
---

# MontageFlow

Le créateur donne sa voix off **ou sa vidéo face caméra** et ses fichiers, et récupère un montage terminé, en **16:9** pour YouTube ou en **9:16** pour les reels : écrans de mots, vrais écrans de sites et d'applis avec repères, b-roll, GIF, cartes « versus », barres, jauges, schémas, cartes, chats et terminaux recréés, bruitages calés sur chaque mot.

## Quatre volets, un seul skill
| Demande | Lire |
|---|---|
| « Qui je suis », mes objectifs, ma façon de parler | `references/a-propos.md` |
| Mes couleurs, polices, sous-titres, mon style | `references/design-system.md` |
| Écrire ou resserrer un script, couper la voix off | `references/script-et-audio.md` |
| Monter une vidéo | ce fichier (section « Monter une vidéo ») + `references/direction-artistique.md` + `references/types-de-plans.md` ; en style studio (`halo`, `studio`, `ciel`, le défaut) : **`references/scenes-studio.md` + `references/exemple-studio.py`** ; sinon `references/exemple-shots.py` + `references/exemple-fil-rouge.py` |
| Rythme, raccords, musique, face caméra | `references/rythme-et-montage.md` |
| Long enregistrement brut (tutoriel d'écran, voix enregistrée à part, erreurs et silences à couper) | `references/tutoriel-long.md` |
| Un plan qui « fait cheap », robotique, trop lent ; écrire un nouveau type de plan | `references/principes-animation.md` |

## Dossier de travail
Tout se passe dans un **dossier de travail** choisi par le créateur (par exemple `Mes montages/`). Les scripts du skill le retrouvent tout seuls : ils remontent depuis le dossier courant jusqu'au premier dossier qui contient `brand/` ou `sfx/` (on peut aussi le forcer avec la variable `MF_ROOT`).
```
brand/        a_propos/, design.md, design.json   (remplis par ce skill)
sfx/          (optionnel) les bruitages perso du créateur ; sinon la bibliothèque CC0 intégrée (voir references/sfx.md)
videos/       un dossier par vidéo
```
Dans les commandes ci-dessous, `<skill>` est le dossier de ce skill (celui qui contient ce fichier).

## Prérequis (à vérifier au premier usage)
- **Python 3.10+** et **FFmpeg** ; puis `pip install -r <skill>/requirements.txt` (faster-whisper, numpy, Pillow).
- **Node.js** et **HyperFrames**, le moteur de rendu gratuit : [github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes). Ce skill ne l'installe jamais : si `npx hyperframes` manque, arrête-toi et envoie le créateur vers ce lien.
- Sous Windows, lancer les scripts avec `python` (pas `python3`).
- **Polices** : les polices de tous les styles sont livrées dans `polices/` (licence OFL) : rendu identique chez tout le monde, même hors ligne. Une autre police est téléchargée depuis Google Fonts.
- **Sans Whisper** : si `transcribe.py` échoue (modèle introuvable, PC trop faible), utiliser `scripts/aligner.py voice.mp3 ../script.txt` avec le texte exact du script.
- **Langue** : la transcription est en français par défaut (modèle Whisper multilingue `small`). Pour une voix off dans une autre langue : `MF_LANG=en` (ou `es`, `de`…). Pour plus de précision sur un PC puissant : `MF_WHISPER=medium`.

## Toujours
- Lire `brand/design.md` avant tout visuel ou montage.
- Le texte à l'écran reprend **les mots exacts du script**, jamais une reformulation.
- Ne jamais deviner : si quelque chose n'est pas clair, poser une question à choix (meilleure hypothèse en premier).
- Chaque nouvelle règle validée par le créateur va dans `brand/design.md`, datée.
- Uniquement des médias dont le créateur a les droits : ses enregistrements, ses captures, du stock libre, ses propres bruitages. Jamais d'extraits coupés dans la vidéo d'un autre créateur.

## Premier lancement
Si `brand/design.md` n'existe pas : chercher d'abord une charte que le créateur a déjà faite ailleurs dans le dossier et l'importer (voir `references/design-system.md`). Rien trouvé ? Proposer de construire le design system avant le premier montage (et `a-propos` d'abord si `brand/a_propos/` est vide). Si le créateur refuse, le montage utilise le style pro « nuit » (ou un autre style prêt à l'emploi, voir « Styles »).

---

## Monter une vidéo

### Avant tout
1. **Design system.** Si `brand/design.json` n'existe pas, chercher une charte existante dans le dossier (étapes « Trouver une charte existante » de `references/design-system.md`) et l'importer sans refaire l'interrogatoire. Sinon proposer :
   *« Tu n'as pas encore de design system. Je peux partir d'un style prêt à l'emploi (halo, studio, ciel, nuit, creme, neon, editorial, pop, afro, minimal) ou construire le tien en 10 minutes. »* (question à choix : « halo » en premier, puis « studio » et « ciel » ; ce sont les styles studio, le rendu le plus pro)
   - **Un style** → écrire `brand/design.json` avec `{"style": "<nom>"}` (plus le logo s'il en a un : `brand/logo.png`), puis monter.
   - **Le sien** → suivre `references/design-system.md`, puis revenir au montage.
   - **Pas de réponse** → style « halo » (`build.py` le fait tout seul).
   Sons : la bibliothèque CC0 intégrée sert par défaut (`references/sfx.md`) ; les fichiers du créateur dans `sfx/` passent avant.
2. Lire le script et demander ce qui n'est pas clair (quel écran une phrase désigne, quel fichier, quel texte). Toujours avec des options.
3. **GIF et b-roll :** demander explicitement si le créateur veut des GIF ou du b-roll sur les chutes et les ambiances. Soit il dépose ses fichiers dans `assets/`, soit tu proposes de chercher des clips libres de droits (seulement avec son accord). Rassembler le reste : captures, enregistrements d'écran, logos.

### Quatre types de vidéos
Un **enregistrement d'écran brut et long** (tutoriel) passe d'abord par le dérushage (`references/tutoriel-long.md`) : synchro de la bonne voix, coupe des silences, hésitations et prises ratées, accélération des temps morts ; puis montage avec `BASE = "ecran_derushe.mp4"` et `MODE = "tutoriel"`.

| Le créateur a… | Base du montage | Format |
|---|---|---|
| une **voix off** seule | les visuels se suivent sur sa voix | `FORMAT = "16:9"` ou `"9:16"` |
| une **vidéo face caméra** (ou toute vidéo où il parle) | son visage, coupé comme la voix, alterne avec les visuels (et peut rester en bulle sur les écrans) | `FACECAM = "facecam.mp4"` |
| un **reel** | même chose en vertical ; avec face caméra, les écrans se posent en haut et le visage reste en bas | `FORMAT = "9:16"` |
Demander lequel avant de commencer si ce n'est pas évident (une vidéo fournie avec quelqu'un qui parle = face caméra).

### Étapes
1. `python <skill>/scripts/edit_kit/new_video.py videos/<nom>` → voix off dans `videos/<nom>/audio/voice.mp3`, fichiers dans `assets/`, script dans `videos/<nom>/script.txt`.
2. Timings mot à mot (voir `references/script-et-audio.md`) :
   `cd videos/<nom>/audio && python <skill>/scripts/transcribe.py voice.mp3 ../script.txt && python <skill>/scripts/tighten.py`
   **Face caméra :** mettre la vidéo dans `videos/<nom>/source.mp4`, puis dans `audio/` :
   ```
   python <skill>/scripts/facecam.py extraire ../source.mp4
   python <skill>/scripts/transcribe.py voice.mp3 ../script.txt
   python <skill>/scripts/tighten.py
   python <skill>/scripts/facecam.py couper ../source.mp4
   ```
   `couper` applique à l'image exactement les mêmes coupes que `tighten.py` a faites sur le son (calé image par image, sans dérive) et écrit `assets/facecam.mp4`. Puis `FACECAM = "facecam.mp4"` en haut de `shots.py`. Pas de transcription fournie (pas de `script.txt`) ? Lancer `transcribe.py voice.mp3` seul.
3. **Lire `references/direction-artistique.md` et `references/exemple-shots.py`**, puis écrire `videos/<nom>/shots.py` : un plan par changement visuel, au niveau de l'exemple (18-30 plans/min, beaucoup de types différents, un mot-repère réel pour chaque apparition). En face caméra, alterner plans `face` (le visage, avec bandeau nom, gros texte ou zoom sur le mot) et plans visuels : jamais plus de ~6 s de visage sans changement (un zoom ou un texte compte), et chaque écran, chiffre ou outil cité reçoit son visuel. Types et options : `references/types-de-plans.md`. Le champ `at` reprend les premiers mots du plan **tels qu'ils sont dans `audio/words_tight.json`** (les accents et la casse ne comptent pas, « trois » et « 3 » sont équivalents).
4. `python <skill>/scripts/edit_kit/build.py videos/<nom>` (depuis le dossier de travail). Il affiche une note **« Direction artistique : X/100 »** et les mots-repères introuvables. **Corriger `shots.py` et reconstruire jusqu'à 90/100 ou plus et zéro mot-repère introuvable**, avant toute autre étape. C'est ce qui sépare un montage pro d'un montage basique.
5. **Storyboard d'abord :** `python <skill>/scripts/edit_kit/storyboard.py videos/<nom>`, puis montrer `storyboard/storyboard.jpg` (une image par plan avec ses mots). Attendre le feu vert. Modifier les plans signalés, reconstruire, remontrer.
6. Rendu : `cd videos/<nom>/project && npx hyperframes check && npx hyperframes render . -o ../renders/<nom>_v01.mp4`. Ne jamais écraser un rendu : v02, v03…
   Pour ne rendre qu'une section : variable `ONLY=<nom_de_section>` au moment du `build.py`.
7. **Vérifier le rendu soi-même avant de le montrer :**
   - Détection de scènes (`ffmpeg -i <rendu.mp4> -vf "select='gt(scene,0.25)',showinfo" -f null -`) comparée aux coupes prévues : aucune coupe non prévue.
   - Extraire des images à ±0,06 s de **chaque** coupe et de chaque bord de clip source pour repérer pop-ups OBS, barres des tâches, interface du navigateur ou images blanches.
   - Extraire une image sur **chaque** texte encadré, schéma légendé et repère : rien ne se chevauche, le texte tient centré dans sa boîte, chaque repère tombe pile sur sa cible.
   - `python <skill>/scripts/edit_kit/final_check.py videos/<nom> videos/<nom>/renders/<nom>_v01.mp4` (retranscrit le rendu : aucun son ne doit masquer un mot ; affiche la loudness). Corriger, refaire le rendu, puis livrer en disant ce qui a changé.

### Styles, sous-titres, transitions (automatiques)
- **Styles studio** (`halo` par défaut, `studio`, `ciel`) : le rendu haut de gamme. Une idée à la fois, en très grand ; le texte s'écrit **mot par mot au rythme de la voix** et son mot-clé (`*mot*`) change de police ou de couleur ; scènes en vraie 3D (`capture3d`, `arc`, `blocs`, `cubes`) ; chiffres à rouleaux ; enchaînements continus sans coupe franche ; signature de fin `fin`. Tout est dans `references/scenes-studio.md` : **le lire avant d'écrire shots.py** dans ces styles.
- **Styles prêts à l'emploi** (`design.json` → `"style"`) : `halo`, `studio`, `ciel` (styles studio, voir ci-dessus ; `halo` = défaut), `nuit` (sombre premium, or), `creme` (clair chaleureux, orange, fleurs en relief, fenêtres arrondies à étiquette), `neon` (tech, grille néon cyan/violet), `editorial` (clair, magazine, rouge), `pop` (créateur coloré, formes), `afro` (chaud, motif géométrique, or/vert), `minimal` (clair, épuré, bleu). Chaque valeur écrite dans design.json (couleurs, polices, `fond`, `transition`, `sous_titres`) remplace celle du style.
- **Fond animé** : `fond` = `halo`, `studio`, `ciel`, `blobs`, `aurore`, `particules`, `grille`, `papier`, `formes`, `motif` ou `aucun`.
- **Transitions** : `transition` = `continu` (styles studio : le plan sortant monte et s'efface pendant que le suivant arrive), `auto` (défaut : coupe franche entre graphiques, transition du style — `transition_forte` = zoom, flou ou glisse — quand on change de famille d'image, sur un chapitre ou au début d'une partie, comme en montage pro), ou `zoom`, `flou`, `glisse`, `coupe` partout. Un plan peut forcer `trans="..."`. Léger mouvement de caméra sur chaque plan graphique (`camera=False` pour l'enlever).
- **Sous-titres animés incrustés**, mot à mot : `sous_titres` = `pop` (le mot grossit et prend l'accent), `boite` (le mot dans une boîte d'accent) ou `souligne`. Désactiver : `"sous_titres_actifs": false` dans design.json ou `SOUS_TITRES = False` dans shots.py. Réglages : `SOUS_TITRES_MAX` (caractères par ligne), `SOUS_TITRES_TAILLE` (px).
- **Barre de progression** en haut en 16:9 (`"barre_progression": false` pour l'enlever) et **logo** en haut à droite si `brand/logo.png` (ou .svg, .webp) existe.
- **Musique de fond** : `MUSIQUE = "fichier.mp3"` dans shots.py (ou `"musique"` dans design.json) : tempo détecté, coupes calées sur les temps, musique baissée automatiquement sous la voix. Voir `references/rythme-et-montage.md`. Uniquement une musique dont le créateur a les droits.
- **Écran de fin YouTube** (16:9) : `ECRAN_FIN = 10` (5 à 20 s) ou `"ecran_fin": 10` dans design.json : logo animé, nom de la chaîne (`"chaine"`), slogan (`"slogan"`), deux zones pour les vidéos suggérées. Le dire au créateur : il place ensuite les éléments d'écran de fin dans YouTube Studio sur ces zones.
- **Fil rouge, titres de scène, scènes sur mesure** : faire revenir les mêmes objets d'un plan à l'autre (`etapes`, `term` avec `progression`/`teinte`), mettre un `titre_scene`, et coder une `scene` unique quand aucun plan ne colle (voir `references/direction-artistique.md`, section « Raconter une histoire »).
- **Rendu 4K** : `RENDU = "4k"` dans shots.py ou `"rendu": "4k"` dans design.json (plus long à rendre).
- **Graphiques animés** : `compteur`, `donut`, `courbe`, `classement` (valeur finale posée sur le mot). **Face caméra** : `infos=[…]` affiche mot-clé, chiffre, liste ou logo à côté du visage.

### Règles par défaut (le créateur peut toutes les changer dans `brand/design.md`)
**Rythme et structure**
- Quelque chose de nouveau à l'écran toutes les 2-3 s. Pas de temps mort, aucun plan au-delà de ~4,5 s (voir `max_hold`), sauf un enregistrement d'écran qui montre une action.
- Le premier vrai résultat apparaît vers 0:15. Les scènes d'explication dessinées restent courtes (moins de ~3 s) et passent la main à du vrai visuel.
- Ne pas répéter le même bloc ou la même animation (chips, même graphique, même schéma). Varier à chaque temps fort ; ne répéter que pour suivre une progression (feuille de route). Pas d'écran composé uniquement de chips sur fond vide.
- Nouveau temps fort dans la voix = nouveau visuel. Les apparitions attendent la voix : chaque graphique tombe sur son mot (le kit cale sur le début des mots).
- Visuels littéraux : montrer exactement ce que dit la phrase (la vraie page, la vraie appli, le vrai chiffre). Uniquement de vrais noms, dates et chiffres.
- Écrans de gros mots rares (3-4 par vidéo).
- L'accroche montre le résultat ou le problème dès les premières secondes. Pas de carton d'intro.

**Reels (9:16)**
- Garder le texte hors des 250 px du bas et des 120 px de droite (boutons TikTok, Reels, Shorts) et sous les 140 px du haut.
- Accroche visuelle dans la toute première seconde. Plans plus courts qu'en 16:9 (1,5 à 2,5 s).
- Pour les sous-titres mot à mot à ajouter dans CapCut : `captions.py … --size 1080x1920 --max 24`.

**Mise en page**
- Rien ne se chevauche : aucun texte, label ou icône sur ou sous un autre élément. De l'espace autour de chaque label.
- Le texte tient toujours dans sa boîte, centré, avec un padding régulier. Les boîtes se dimensionnent d'après le texte.
- Garder le texte au-dessus des 30 % du bas (`y <= 760` en 1920×1080) pour que la barre du lecteur YouTube ne le cache jamais.
- Jamais de barre des tâches, de pop-up OBS ou Outil Capture, de sélecteur de compte, d'e-mails ou de barre de favoris. Rogner l'interface du navigateur.

**Écrans**
- Montrer les fenêtres entières, pas des recadrages serrés. Un seul zoom fluide (avant, tenue, arrière) par plan, jamais de lente dérive.
- Pas de zoom sauf s'il atterrit sur le prompt, le bouton ou le texte exact qu'on prononce (cible entière dans le cadre).
- Les captures restent fixes sauf mouvement prévu. Un seul repère par écran, uniquement sur la chose nommée.
- Alterner fenêtre encadrée (quand une action doit se lire) et plein écran (pour l'ambiance).

**B-roll, GIF, mèmes**
- Pas de texte sur le b-roll : le plein écran reste propre. Si une phrase a besoin de mots à l'écran, elle a son propre plan.
- B-roll en plein écran sauf si la qualité en souffre. Le même clip deux fois maximum par vidéo.
- Les GIF restent droits (pas d'inclinaison 3D). Ne jamais étirer un GIF court : enchaîner un autre.
- Les légendes sous les mèmes reprennent les mots du créateur.

**Explications**
- Jamais le même type de graphique deux plans de suite. Barres et jauges : vrais chiffres uniquement.
- Un schéma montre seulement ce que dit la phrase ; une idée par schéma.

**Son**
- Suivre la règle de musique de `brand/design.md`.
- Un bruitage seulement quand quelque chose change visiblement, sous la voix, un à la fois (le kit impose 0,35 s d'écart). Sons du créateur (`sfx/`) ou de la bibliothèque CC0 du skill, jamais de son à la licence douteuse. Joindre `CREDITS_SONS.txt` à la livraison.

**Jamais**
- Transitions tape-à-l'œil en plus de celle du style (rotations, glitchs, volets en étoile), caméra tremblée, flashs, plus d'un élément animé qui entre en même temps.

### Après les remarques du créateur
Écrire chaque remarque comme une règle datée dans `brand/design.md` (le prochain montage la suivra), puis ne reconstruire que ce qui a changé.

## Sous-titres seuls (CapCut, Premiere, DaVinci)
`python <skill>/scripts/captions.py words_tight.json sous-titres [--max 32] [--size 1080x1920]` → `.srt` + `.ass` stylé aux couleurs et à la police du créateur. `--max 32` pour les reels 9:16, `--max 44` pour le 16:9.

## GIF → clip
`python <skill>/scripts/gif2mp4.py entree.gif sortie.mp4 3 [once]` (durée en secondes ; `once` = joue une fois puis tient la dernière image).

## Optionnel : lui donner des oreilles
Claude n'entend pas l'audio tout seul. [earshot](https://github.com/Leonxlnx/earshot) (MIT) peut choisir les bruitages, vérifier le mix et caler les sons sur les coupes. S'il est installé, l'utiliser.

---

## Auteur
MontageFlow est créé par **Jean-Claude, JC DIGITAL**.
Chaîne YouTube : [youtube.com/@JCTECH2](https://www.youtube.com/@JCTECH2)
