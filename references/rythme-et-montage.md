# Rythme et montage

Comment couper, quand changer d'image et comment poser la musique. Synthèse en français d'iart-ai *beat-sync-editing*, *talking-head-b-roll* et *motion-art-direction* (licence MIT, voir `LICENCES-TIERS.md`).

## 1. Les raccords
| Raccord | Ce qui se passe | Quand l'utiliser |
|---|---|---|
| **Coupe franche** | instantanée | 90 % des cas (entre deux graphiques) |
| **Raccord sur la forme** | même forme, même place ou même mouvement des deux côtés | deux images qui « riment » (un cercle devient un logo) : le plus fort du motion design |
| **J-cut** | le son du plan suivant arrive avant son image | révélations, dialogues |
| **L-cut** | le son du plan précédent continue sous le nouveau | changements de scène |
| **Fouetté / flou de mouvement** | balayage rapide qui mélange les deux | énergie, saut de partie |
| **Fondu, volet** | le temps passe, ambiance douce | rarement : en abuser fait amateur |

**MontageFlow applique ça tout seul** (`transition: "auto"`, défaut des styles) : coupe franche entre deux graphiques, et la transition du style (zoom, flou, glissé) seulement quand on change de famille d'image (visage ↔ graphique ↔ capture ou vidéo), sur un chapitre ou une feuille de route, ou au début d'une partie. Forcer sur un plan : `trans="coupe"` ou `trans="zoom"`.

**Couper pendant le mouvement** : un raccord est invisible quand l'œil suit une action à travers la coupe. En motion design, on coupe au milieu d'un déplacement, pas à l'arrêt.

## 2. L'arc de la vidéo
Installer → développer → sommet → résoudre. Les plans raccourcissent en approchant du sommet (le moment le plus fort : le résultat, le chiffre choc), on laisse respirer juste après, puis on conclut.
- Accroche : 4 à 5 plans dans les 10 premières secondes.
- Corps : 18 à 30 plans par minute, en alternant des plans rapides (1,5 s) et des plans qui posent une idée (3-4 s).
- Sommet : le plus gros visuel (compteur, donut, `words` en or) tombe sur la phrase la plus forte.
- Fin : on ralentit, l'appel à l'action, l'écran de fin.

## 3. Personnalité → rythme des coupes (avec musique)
| Personnalité | Couper tous les | Raccords | Styles |
|---|---|---|---|
| Joueuse | 4 temps, avec des accents | raccords sur la forme, fouettés | pop |
| Premium | 8 à 16 temps, longues tenues | coupe franche + fondu rare | nuit, editorial |
| Pro / sobre | 8 temps, régulier | coupe franche | minimal |
| Énergique | 1 à 2 temps au sommet | coupes sèches, fouettés | neon, afro |

## 4. Musique de fond
- `MUSIQUE = "mon_son.mp3"` en haut de `shots.py` (ou `"musique"` dans `design.json`). Le fichier va dans `musique/` du dossier de travail ou dans `assets/` de la vidéo.
- MontageFlow **détecte le tempo**, **cale les débuts de plans sur les temps** quand un temps tombe à moins de 0,12 s (les animations restent calées sur les mots), et **baisse automatiquement la musique quand la voix parle** (ducking), avec fondu d'entrée et de sortie.
- Réglages : `MUSIQUE_VOLUME = 0.28` (0 à 1), `MUSIQUE_SYNC = False` pour ne pas caler les coupes.
- **Droits** : uniquement une musique dont le créateur a les droits (bibliothèque audio YouTube, musique achetée avec licence, ou composée par lui). Jamais un son « no copyright » sans licence vérifiable.

## 5. Face caméra : les trois traitements
La voix ne s'arrête jamais ; seule l'image change. Chaque phrase reçoit un traitement :
| Traitement | Plan MontageFlow | Quand |
|---|---|---|
| **A. Visage seul** | `face` (éventuellement `titre`, `zoom_at`) | la première phrase, un avis, une histoire perso, une émotion, l'appel à l'action, la dernière phrase |
| **B. Infos par-dessus** | `face` + `infos=[…]` ou `texte=` | une seule chose concrète à voir pendant que la personne parle : un mot-clé, un chiffre qui compte, une petite liste, un logo |
| **C. Plein écran** | n'importe quel plan graphique, `screen`, `full` (ou `split`/bulle en reel) | ce qui se montre mieux qu'il ne se dit : chiffres, comparaisons, étapes, fonctionnement, interface, tout ce qui a 3 parties ou plus |

Règles (vérifiées par la note de direction artistique) :
- **Ouvrir sur A et finir sur A** (ou sur l'appel à l'action).
- **Pas plus de ~8 s de visage seul** : casser avec B ou C.
- **Un bloc C dure 3 à 8 s**, puis on revient au visage : sinon ça devient un diaporama avec une voix.
- Les infos B restent sur le côté (jamais sur le visage) ; une idée à la fois.

## 6. Avant de livrer
- [ ] Les coupes tombent sur des fins de phrase ou de proposition, pas au milieu d'un mot.
- [ ] Le plus gros visuel est sur le sommet de la vidéo.
- [ ] Avec musique : coupes calées (voir le message « coupe(s) calée(s) sur le rythme »), voix toujours au-dessus.
- [ ] En face caméra : on voit la personne au début, à la fin, et régulièrement entre les blocs.
