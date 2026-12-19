# Direction artistique

Un montage MontageFlow doit ressembler à un vrai montage motion design de créateur pro, jamais à un diaporama. La différence ne vient pas du moteur : elle vient de **la façon dont `shots.py` est écrit**. Ce fichier est obligatoire avant d'écrire le premier plan.

## Le niveau attendu
Lire `references/exemple-shots.py` : 55 s de voix, 18 plans, 16 types différents, tous les mots-repères exacts. C'est le **minimum**, pas un plafond.

`build.py` note chaque montage (« Direction artistique : X/100 ») et liste les problèmes. Règles :
- **Ne jamais montrer le storyboard sous 90/100.** Corriger `shots.py` et reconstruire jusqu'à 90 ou plus.
- **Zéro mot-repère introuvable.** Si `build.py` affiche « mot-repère introuvable », l'animation part au mauvais moment : choisir un mot réellement prononcé **pendant ce plan** (vérifier dans `audio/words_tight.json`).

## Raconter une histoire (ce qui sépare un montage sur mesure d'un montage « template »)
Avant d'écrire les plans, choisir **2 ou 3 objets fil rouge** qui vont revenir et changer d'état au fil de la vidéo :
- un **terminal** ou une **fenêtre** qui travaille, se bloque (`teinte="rouge"`), puis repart (`progression=`) ;
- des **cartes d'étapes** (`etapes`) présentées, puis une qui casse (« attention »), puis toutes cochées (« restez jusqu'à la fin ») ;
- un **chiffre** qui revient (le prix barré, puis le « 0 € »).
Mettre un **titre de scène** (`titre_scene`) à chaque nouveau moment de l'histoire (« En plein projet… », « Pour continuer… », « Attention ! »).
Quand une phrase demande une image qui n'existe dans aucun plan, écrire une **scène sur mesure** (`kind="scene"`) plutôt que de forcer un plan qui ne colle pas.
Exemple complet : `references/exemple-fil-rouge.py` (intro « Claude Code gratuit », style crème).

## Les 7 règles d'or
1. **Densité :** 18 à 30 plans par minute en 16:9, 25 à 40 en reel. Un changement visible toutes les 2-3 s (un plan, ou une animation à l'intérieur du plan sur un mot-repère).
2. **Variété :** au moins 4 types de plans graphiques sous 30 s, 6 sous 90 s, 9 au-delà. Aucun type au-delà de 30 % des plans. Jamais deux fois le même type de suite (sauf `face`, `screen`, `full`, `film`, `path`).
3. **Accroche :** premier visuel dès la 1re seconde ; le problème ou le résultat d'abord, jamais un carton de chapitre ni un « salut ». Les 10 premières secondes ont 4 à 5 plans.
4. **Chaque phrase a son visuel littéral :** un chiffre devient une jauge, des barres ou un ticket ; un outil devient sa vraie capture ou son logo ; une étape devient une feuille de route. Voir le tableau ci-dessous.
5. **Les animations tombent sur les mots :** chaque élément d'un plan (carte, barre, coche, flèche) a son mot-repère `..._at` ou un 3e champ de tuple, pris dans la phrase de ce plan. Un plan à 3 éléments = 3 apparitions sur 3 mots.
6. **Rareté des effets forts :** 3-4 écrans de gros mots (`words`) par vidéo, 1-2 `boom`/`riser`, un seul `chapter` par grande partie.
7. **Un look cohérent :** un seul style (`design.json` → `style`) pour toute la vidéo ; la transition du style partout (ne la changer qu'exceptionnellement avec `trans=`).

## Quelle phrase → quel plan
| Ce que dit la phrase | Plans à utiliser |
|---|---|
| Une accroche, une question choc | `words` (2 lignes, mot-clé en `gold`), `strike2` |
| Un chiffre, une durée, un prix | `compteur`, `gauge`, `bars2`, `receipt`, `meter` |
| Un pourcentage, une part | `donut`, `classement` |
| Une évolution dans le temps | `courbe` |
| Un classement, une répartition | `classement` |
| Avant / après, ceci ou cela | `pick2`, `split`, `compare`, `strike2` |
| Un outil, un site, une appli | `screen` (vraie capture), `cards` avec logos `img:`, `card`, `webvideo` |
| Une méthode, un processus | `flow`, `workflow`, `hfskill`, `filmstrip`, `tracks` |
| Des étapes, un plan de vidéo | `path` (intro puis rappels `act=`), `hub` + `card`, `chapter` |
| Une liste d'avantages | `cards` (coches `g`), `chips` (rarement), `nodes` |
| Un essai, un échec puis une réussite | `tries`, `term` (erreur puis ok), `chat` |
| Un prompt, une commande, du code | `chat`, `term`, `file`, `filecard`, `prompts` |
| Une émotion, une blague, une réaction | `gif` (mème), `full` (b-roll) |
| Une idée abstraite | `nodes`, `sketch`, `flow` |
| L'appel à l'action | `subscribe` |
| Le créateur parle face caméra | `face` avec `titre` (1re apparition), `texte` (phrase clé), `infos` (mot-clé, chiffre, liste, logo à côté du visage), `zoom_at` (mot fort) ; ouvrir et finir sur le visage, au plus ~8 s de visage seul, blocs graphiques de 3 à 8 s |

## Ce que le skill ajoute tout seul (ne pas le refaire à la main)
- **Fond animé** du style (taches de lumière, grille néon, papier, formes, motif) avec grain et vignette.
- **Raccords pro** : coupe franche entre graphiques, transition du style quand l'image change de famille ; **léger mouvement de caméra** sur chaque plan graphique.
- **Musique** (si `MUSIQUE`) calée sur le rythme et baissée sous la voix ; **écran de fin** (si `ECRAN_FIN`).
- **Sous-titres animés** mot à mot (le mot prononcé s'allume). Ils se masquent tout seuls pendant les plans qui affichent déjà la phrase en grand (`words`, `strike2`, `chapter`, `face` avec `texte`…).
- **Barre de progression** en haut (16:9) et **logo** si `brand/logo.png` existe.
- **Sons** sur chaque apparition, depuis la bibliothèque CC0.

Pour la finesse du mouvement (durées, courbes, cascades, dépannage) : `references/principes-animation.md`. Pour le rythme, les raccords, la musique et le face caméra : `references/rythme-et-montage.md`.

## Liste de contrôle avant le storyboard
- [ ] `build.py` affiche 90/100 ou plus, et aucun mot-repère introuvable.
- [ ] Les 10 premières secondes ont 4 plans ou plus et montrent le sujet.
- [ ] Chaque outil cité a sa capture ou son logo (demander les fichiers au créateur s'ils manquent).
- [ ] Chaque chiffre cité est à l'écran, avec la vraie valeur.
- [ ] Pas deux plans du même type de suite, pas de plan au-delà de la tenue maximale.
- [ ] Le texte à l'écran reprend les mots exacts du script.

## En style studio (halo, studio, ciel)
Les règles ci-dessus restent vraies. Le style studio ajoute les siennes : une idée à la fois, le texte suit la voix mot par mot, un mot-clé par phrase, jamais trois phrases de suite, de la profondeur 3D, les vraies preuves encadrées, toujours la même signature de fin. Le détail et tous les types de plans sont dans `references/scenes-studio.md`.
