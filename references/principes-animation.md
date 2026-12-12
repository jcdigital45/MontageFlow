# Principes d'animation (le métier d'animateur, appliqué à MontageFlow)

À lire quand un plan « fait cheap », robotique, trop lent ou trop chargé, ou avant d'écrire un nouveau type de plan dans `scripts/edit_kit/kinds_pro.py`. Synthèse en français de LottieFiles *motion-design* et iart-ai *animation-principles* (licence MIT, voir `LICENCES-TIERS.md`).

## 1. Durées
| Élément | Durée |
|---|---|
| Petit retour visuel (coche, surbrillance) | 0,08 à 0,12 s |
| Bouton, icône | 0,12 à 0,25 s |
| Carte qui entre ou sort | 0,2 à 0,35 s |
| Grand panneau, fenêtre | 0,3 à 0,4 s |
| Changement de plan (transition) | 0,3 à 0,6 s |
| Révélation forte (chiffre clé, logo) | 0,6 à 1,2 s |
| Mouvement d'ambiance (fond) | 2 à 20 s |

- **Plus ça voyage loin, plus c'est long** : 100 px = durée de base, 300 px = 1,5 fois, tout l'écran = 1,8 à 2 fois.
- **La sortie dure 65 à 75 % de l'entrée**, jamais plus. C'est pour ça que MontageFlow efface le plan sortant en 0,16 s et fait entrer le suivant en 0,3 s.

## 2. Courbes d'accélération (easing)
- **Entrée = ralentit à l'arrivée** (`power3.out`, `expo.out`). **Sortie = accélère en partant** (`power2.in`). **Ce qui bouge à l'écran = doux des deux côtés** (`sine.inOut`). **Boucle d'ambiance = sinus**. **Rotation, progression = linéaire**.
- **Jamais de mouvement linéaire dans l'espace** (position, taille) : c'est la marque n°1 d'une animation « amateur ».
- Rebond (`back.out`) : 5 à 10 % de dépassement pour une réussite, 2 à 5 % pour un retour visuel, 15 à 25 % pour une célébration, **0 % pour une erreur ou un style premium**.

## 3. Personnalité (une par vidéo, pour 90 % des mouvements)
| Personnalité | Rapide | Standard | Lent | Styles MontageFlow |
|---|---|---|---|---|
| Joueuse | 0,15 s | 0,25 s | 0,4 s | pop |
| Premium | 0,35 s | 0,5 s | 0,8 s | nuit, editorial |
| Pro / sobre | 0,2 s | 0,3 s | 0,45 s | minimal |
| Énergique | 0,1 s | 0,18 s | 0,3 s | neon, afro |

Erreurs typiques : en « joueur », tout rebondit (rien ne ressort) ; en « premium », trop discret (invisible) ou trop lent (on attend) ; en « énergique », tout au maximum (le chaos).

## 4. Chorégraphie
- **Cascade (stagger)** : 50 à 100 ms entre éléments d'une liste, **total sous 0,5 s** (au-delà, on attend). Sens : de haut en bas pour une liste, de gauche à droite pour une suite, du centre vers l'extérieur pour un élément vedette.
- **Suivi (follow-through)** : les éléments enfants (label, icône, ombre) arrivent 50 à 150 ms après leur parent.
- **Règle du tiers** : pas plus d'un tiers des éléments en mouvement en même temps ; pas de déplacement continu sur plus d'un tiers de l'écran.
- **Un seul héros par instant** : le reste est atténué ou immobile.
- **Trois couches** : principale (ce qu'on doit lire), secondaire (réaction : ombre, coche, label), ambiance (fond qui respire). Sans couche secondaire, ça fait « plat ».
- **Respiration** : 0,1 à 0,2 s de pause entre deux temps forts.

## 5. Émotion → mouvement
| Émotion | Mouvement | Courbe | Durée |
|---|---|---|---|
| Joie | arcs, petit rebond, vers le haut | `back.out` | 0,2-0,4 s |
| Calme | fluide, courbes douces | `sine.inOut` | 0,5-1 s |
| Urgence | rapide, direct, en ligne droite | `power3.out` | 0,1-0,2 s |
| Impact, surprise | expansion depuis le centre | `expo.out` | 0,15-0,3 s |
| Élégance | lent, maîtrisé, longs arcs | `power2.inOut` | 0,4-0,7 s |
| Confiance | direct, horizontal | `power3.out` | 0,2-0,4 s |

Trajectoires : vers le haut = progrès, réussite ; vers le bas = poids, retombée ; horizontale = parcours, étapes ; depuis le centre = explosion, révélation ; vers le centre = concentration.

## 6. Synchro avec la voix (montage)
| Ce qui s'affiche | Quand |
|---|---|
| La structure (axes, cartes vides, cadre d'un schéma) | un peu **avant** le mot (≈ 0,2 s) |
| Un fait nouveau (montant, pourcentage, rang, valeur finale) | **pile sur** le mot qui le dit, déjà lisible |
| Une chute, une négation, une réponse attendue | **après** le mot qui la révèle, jamais avant |

Les plans `compteur`, `donut`, `courbe`, `classement` et les `infos` en face caméra appliquent déjà cette règle : leur valeur finale se pose sur `at_word`.

## 7. Dépannage
| Symptôme | Correction |
|---|---|
| Robotique | ease-out au lieu de linéaire ; cascade de 50-100 ms ; départs décalés de 50-150 ms ; ajouter une couche secondaire |
| Trop lent | revenir aux durées du tableau ; ease-out (paraît plus rapide) ; cascade sous 0,5 s |
| Trop brusque | entrées d'au moins 0,25 s ; un temps d'arrêt de 50-100 ms à l'arrivée |
| Fait « cheap » / plat | position ou échelle en plus de l'opacité ; 3-10 % de dépassement ; suivi des éléments enfants |
| Trop distrayant | règle du tiers ; amplitude minimale ; un seul héros ; fond à 10-20 % d'intensité |
| Incohérent | même type d'élément = même entrée, même durée, même direction partout |

## 8. Contrôle qualité d'un plan
- [ ] Lisible à vitesse normale (texte ≥ 40 px, détails ≥ 100 px en 1920×1080).
- [ ] Aucun mouvement linéaire dans l'espace ; entrées en ease-out, sorties en ease-in, sortie ≤ entrée.
- [ ] Une info importante ne repose jamais sur l'opacité seule (ajouter position ou échelle).
- [ ] Cascade sous 0,5 s ; un seul héros ; un tiers des éléments en mouvement au maximum.
- [ ] La valeur finale d'un chiffre tombe sur son mot.
- [ ] Le mouvement a un but (comprendre, guider l'œil, ponctuer) ; il passe encore à la 100e vision.

Grille de notation (0 à 3 par critère, d'après *awesome-motion-design-agent-skills*, CC0) : **but** (le mouvement aide-t-il à comprendre ?), **timing**, **hiérarchie** (guide-t-il l'œil ?), **identité** (reconnaissable ?), **lisibilité**, **fluidité**. Viser 15/18 au minimum pour une vidéo publiée.
