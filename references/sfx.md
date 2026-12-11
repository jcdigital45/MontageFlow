# Effets sonores

MontageFlow est livré avec **sa propre bibliothèque de ~500 sons, tous CC0** (domaine public : gratuits, même dans des vidéos monétisées, sans obligation de créditer). Un montage a donc toujours du son, même si le créateur n'a encore rien fourni.

## D'où vient chaque son (ordre de priorité)
1. **Les sons du créateur** : `sfx/<nom>.wav|mp3|ogg|m4a` dans son dossier de travail. Ils passent toujours en premier.
2. **Un son précis choisi dans la bibliothèque** : `brand/design.json` → `"sons": {"whoosh": "bibliotheque/transition/fs-786514-swoosh-v2.ogg"}`.
3. **L'ambiance sonore** : `brand/design.json` → `"sfx_theme"` parmi `minimal`, `soft`, `mechanical`, `cinematic`, `glass`. Elle remplace les sons d'interface (click, pop, ding, error, typing, success) par une famille cohérente de 78 sons.
4. **Le kit par défaut** : un son choisi pour chaque nom.

## Les noms de sons
| Nom | Quand | Kit par défaut |
|---|---|---|
| `whoosh` | un plan qui entre, une transition | whoosh (qubodup) |
| `swoosh` | transition courte et légère | swoosh v2 |
| `pop` | un élément qui apparaît (chips, cartes, texte) | pop neutre (ethernel0) |
| `click` | un clic, un bouton, une coche | click classique (adh.dreaming) |
| `ding` | un repère qui s'allume, une révélation | cloche douce |
| `typing` | un prompt ou une commande qui se tape | clavier réel |
| `success` | une réussite, un « ça marche » | uisfx success |
| `error` | une erreur, un échec | uisfx error |
| `hit` | un chiffre ou un mot qui frappe | impact doux (peoplearehappy) |
| `boom` | un gros moment, rare | impact cinématique |
| `riser` | une montée avant une révélation | riser subtil (BeaconStudio) |
| `scratch` | arrêt net (disque rayé) | aucun : seulement si le créateur fournit le sien |

Dans `shots.py`, n'importe quel plan peut prendre `sfx="whoosh"` (ou un autre nom) sur sa première image. Les types de plans ajoutent déjà leurs propres sons aux bons moments.

## Choisir à l'oreille
Claude ne peut pas écouter : c'est le créateur qui choisit.
```bash
python <skill>/scripts/sons.py liste                 # les catégories
python <skill>/scripts/sons.py liste transition      # les sons d'une catégorie
python <skill>/scripts/sons.py page                  # sons_apercu.html : écouter et comparer tous les sons
python <skill>/scripts/sons.py choisir whoosh bibliotheque/transition/fs-786514-swoosh-v2.ogg
```
`choisir` copie le son dans `sfx/whoosh.ogg` : il devient le whoosh de toutes les vidéos suivantes.

## Règles
- Un son seulement quand quelque chose change visiblement, sous la voix, un à la fois (au moins 0,35 s d'écart, géré par le kit).
- Peu de `boom` et de `riser` : 1 ou 2 par vidéo au maximum.
- Après le rendu, `final_check.py` vérifie qu'aucun son ne couvre un mot.

## Crédits et droits
- Chaque montage écrit `videos/<nom>/CREDITS_SONS.txt` avec les sons utilisés et leur source. Ce n'est pas obligatoire pour du CC0, mais c'est pratique pour la description et **c'est la preuve d'origine si YouTube réclame un son par erreur (Content ID)** : contester en donnant le lien de la source.
- Sources de la bibliothèque : `sons/LICENCES.md` et `sons/sons.json` (chaque son avec son lien d'origine).
- Pour ajouter des sons : uniquement des sources dont la licence est claire. **Freesound** (filtre CC0), **Kenney.nl** (CC0), **Pixabay**, **Mixkit**. Les sons Mixkit sont autorisés dans les vidéos, mais il est interdit de les redistribuer : les mettre dans le dossier `sfx/` du créateur, jamais dans le skill ni sur GitHub.
- **Jamais** de packs « mèmes », « no copyright » ou « free » sans licence ni source vérifiable : ils déclenchent des réclamations et peuvent bloquer la monétisation.
