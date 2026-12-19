# Styles studio et scènes pro

Les trois styles **studio** (`halo`, `studio`, `ciel`) donnent le rendu des intros haut de gamme : une seule idée à l'écran, en très grand, qui s'écrit **mot par mot au rythme de la voix**, des scènes en **vraie 3D**, et des enchaînements **continus** (presque aucune coupe franche). C'est le choix par défaut de MontageFlow (`halo`).

## Les 3 styles

| Style | Ambiance | Mot-clé |
|---|---|---|
| `halo` (défaut) | nuit profonde, grand halo lumineux qui monte du bas de l'écran, Poppins | en couleur d'accent (orange doré) |
| `studio` | papier crème, lumière douce, Inter très gras serré | en **serif italique** orange (Instrument Serif) |
| `ciel` | blanc lumineux, voile bleu dans le coin, Figtree | en bleu, avec une icône possible devant le mot |

`brand/design.json` : `{"style": "halo"}`. Réglages en plus :
- `"accent"` : la couleur du mot-clé, des chiffres et des blocs mis en avant.
- `"font_accent"` : la police du mot-clé.
- `"mot_cle"` : `serif` (italique d'accent), `couleur` ou `surligne` (trait d'accent sous le mot).
- Pas de sous-titres incrustés : le texte à l'écran **est** la voix. En face caméra, les sous-titres reviennent tout seuls ; `"sous_titres_actifs": true/false` force le choix.
- Transition `continu` : le plan sortant monte et s'efface pendant que le suivant arrive, sur le même fond. Aucun flash.

## Les 7 règles du style studio

1. **Une idée à la fois.** Une phrase courte (10 mots maximum) ; le reste en `sous=` ou au plan suivant.
2. **Le texte suit la voix.** Chaque mot apparaît quand il est prononcé, d'abord gris clair, puis se pose à l'encre.
3. **Un mot-clé par phrase**, écrit `*mot*` : il change de police ou de couleur. C'est lui qui donne le style.
4. **Jamais trois phrases de suite.** Entre deux phrases, une scène : chiffre, cartes, capture, blocs, cubes, horloge, calendrier, comparatif.
5. **De la profondeur.** Les captures sont posées en 3D (`capture3d`), les miniatures en arc (`arc`), les étapes en blocs ou en cubes.
6. **Les vraies preuves.** Vraies captures, vrais chiffres, avec un encadré rouge (`cadres=`) sur le chiffre dont on parle.
7. **Même signature de fin** à chaque vidéo : `fin` (« On *commence* », la marque, le décor de la vidéo qui revient autour).

`build.py` vérifie les règles 1, 3 et 4 dans la note de direction artistique.

## Écriture du texte (pour tous les plans qui ont un texte)
- `/` force un retour à la ligne : `"Et si une seule IA / pouvait créer tes *vidéos*"`.
- `*mot*` = mot-clé ; `~mot~` = mot barré au moment où il est dit (« Sans ~Blender~ »).
- `icones={"IA": "robot"}` : icône devant le mot.
- Le texte reprend **les mots exacts du script** : chaque mot est retrouvé dans la voix pour tomber pile. Un mot introuvable apparaît juste après le précédent.

Icônes disponibles : recherche, micro, idee, onde, cube, image, script, video, horloge, calendrier, robot, montage, carte, musique, telephone, personnage, livre, check, croix, fusee, eclair, cadenas, etoile, argent, code, terminal, globe, coeur, cadeau, lecture.

## Les scènes

### `phrase` : la phrase qui s'écrit avec la voix
```python
dict(at="Et ses revenus", kind="phrase", texte="Et ses *revenus*")
dict(at="C'est une estimation", kind="phrase", texte="C'est une *estimation*", sous="pas un chiffre officiel", sous_at="officiel")
dict(at="Et si une", kind="phrase", texte="Et si une seule IA / pouvait créer tes *vidéos*", icones={"IA": "robot"}, place="gauche")
dict(at="Sans Roblox", kind="phrase", texte="Sans ~Roblox Studio~ / Sans *Blender*")
```
Autres réglages : `taille=` (sinon calculée d'après la longueur), `place=` (`centre` par défaut, `gauche` ou `haut`), `etiquette=` (pastille au-dessus).

### `chiffre` : compteur à rouleaux
Les chiffres défilent avec un flou de mouvement et se posent sur le mot.
```python
dict(at="Ses vidéos", kind="chiffre", valeur="1 171 333 358", at_word="vues", couleur="encre")
dict(at="Et ses revenus", kind="chiffre", etiquette="Estimation Social Blade",
     parties=[("12 000 $", "12000"), ("– 197 000 $", "197")], sous="par mois", sous_at="mois")
```
`parties=` : la 2e partie se glisse à droite au 2e mot, et l'ensemble se recentre.

### `capture3d` : vraie capture posée en 3D
```python
dict(at="Créée en", kind="capture3d", image="socialblade.png", incline="gauche", titre="Créée en / *février 2025*",
     cadres=[(52, 18, 30, 12, "février")])                    # encadré rouge (x %, y %, largeur %, hauteur %, mot)
dict(at="Et ses revenus", kind="capture3d", image="socialblade.png", incline="table",
     titre_parties=[("12 000 $", "12000"), ("– 197 000 $", "197")], etiquette="Estimation Social Blade")
```
`incline=` : `table` (posée à plat en bas, titre en haut), `gauche`, `droite` ou `face`.

### `arc` : miniatures en arc 3D ou en mur
```python
dict(at="Cette chaîne", kind="arc", images=[("mini1.jpg", "36 M de vues"), ("mini2.jpg", "40 M de vues"), ...],
     titre_chiffre="1 171 333 358", titre_at="vues")             # chiffre à rouleaux en haut
dict(at="Le documentaire", kind="arc", disposition="mur", images=[...], format="paysage",
     titre="LE *DOCUMENTAIRE*", titre_place="centre", titre_taille=130)
```
`format=` : `portrait` (miniatures de Shorts) ou `paysage`. `sombre=True` assombrit les images sous le titre. `ecart=` et `rayon=` règlent la courbure.

### `blocs` : blocs 3D qui tombent et s'empilent
```python
dict(at="Il faut trouver", kind="blocs", horloge=True, titre="LE *TEMPS*",
     items=[("Trouver le sujet", "recherche", "turquoise", "trouver"), ("Vérifier les faits", "check", "jaune", "vérifier"),
            ("Écrire le script", "script", "orange", "écrire"), ("Tout monter", "montage", "rouge", "monter")])
```
Couleurs : turquoise, jaune, orange, bleu, rouge, violet, vert, rose, accent ou un code `#RRGGBB`.

### `horloge` : le temps qui file
Les aiguilles s'emballent et laissent une traînée.
```python
dict(at="Le problème", kind="horloge", titre="LE PROBLÈME", mot="LE *TEMPS*", mot_at="temps")
```

### `cartes` : cartes à icône qui arrivent une à une
```python
dict(at="Une idée", kind="cartes", items=[("idee", "Une *idée*", "idée"), ("onde", "Une *voix off*", "voix"),
                                         ("cube", "Un *skill*", "skill", "Gratuit")])
```
La 4e valeur met la carte en avant (couleur d'accent et badge). Les cartes sont déjà là en filigrane et s'allument quand elles sont dites (`fantomes=False` pour les faire entrer depuis le vide).

### `cubes` : étapes numérotées en cubes 3D
Les cubes sont reliés par un trait qui se dessine.
```python
dict(at="Trois étapes", kind="cubes", titre="*3* étapes, c'est tout",
     items=[("recherche", "Un *sujet*", "sujet"), ("micro", "Ma *voix*", "voix"), ("image", "L'*IA*", "IA")])
```

### `calendrier` : chaque jour, tout seul
```python
dict(at="Chaque jour", kind="calendrier", titre="Chaque jour. *Toute seule.*", numeros=[8, 9, 10, 11, 12, 13, 14], fin_at="seule")
```

### `comparatif` : deux cartes face à face
```python
dict(at="Je suis honnête", kind="comparatif", titre="Je suis *honnête* avec toi",
     gauche=("Cette chaîne", "871,14 $", "revenus estimés sur 28 jours", "video", "chaîne"),
     droite=("DocumentaireFlow", "Nouvel outil", "décembre 2026", "idee", "outil"), signe="croix", signe_at="mais")
```
`signe=` : `croix`, `fleche` ou `vs`.

### `fin` : la signature de fin
```python
dict(at="On commence", kind="fin", texte="On *commence*", sous="tout de suite", sous_at="suite",
     images=["mini1.jpg", "capture.png", "mini2.jpg", "mini3.jpg"])    # le décor de la vidéo revient autour
```
La marque vient de `"chaine"` dans design.json (sinon `marque=`).

## Scène continue : `suite`
Un plan avec `suite=True` se pose **par-dessus** le précédent, qui reste à l'écran et se range (réduit, descendu, estompé) au lieu de disparaître. Exemple : la capture reste en bas pendant que le chiffre change au-dessus.

On peut aussi donner le rangement : `suite={"scale": .5, "y": 320, "opacity": .4}`.

## En reel (9:16)
`phrase`, `chiffre` et `fin` se posent directement dans l'image verticale. Le texte s'adapte à la largeur : un mot ne déborde jamais.

Les autres scènes sont posées en 16:9 dans le cadre vertical. En face caméra, elles vont en haut de l'écran, au-dessus du visage.

## Exemple complet
`references/exemple-studio.py` : une intro de 40 s, 13 plans, note 100/100.
