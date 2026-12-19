# Design system (interrogatoire)

Le kit est livré **sans charte**. Chaque créateur construit la sienne ici. Ne jamais inventer un style à sa place ni copier le look d'un autre créateur : demander, montrer, le laisser choisir.
À utiliser au premier lancement, pour « crée mon design system », « à quoi doivent ressembler mes vidéos », « choisis mes couleurs / polices », ou quand le montage a besoin des valeurs de marque et que `brand/design.md` n'existe pas.

## D'abord : trouver une charte existante
Beaucoup de créateurs ont déjà une charte (autre skill, guide de style, kit de marque Canva, notes). **Ne jamais la lui faire refaire.** Avant toute question :
1. Si `brand/design.json` existe avec les clés ci-dessous, l'utiliser et s'arrêter là (sauf s'il veut changer quelque chose).
2. Sinon chercher dans tout le dossier de travail (sauf `.git`, `node_modules`, `videos/`, `renders/`) des fichiers dont le nom contient `design`, `brand`, `marque`, `charte`, `style`, `theme` ou `identite` (`.md`, `.json`, `.txt`, `.yaml`), ainsi que les sections couleurs/polices de `CLAUDE.md`, `GEMINI.md` ou `AGENTS.md`.
3. Si tu trouves, lire et résumer en un message, par exemple : *« J'ai trouvé ta charte dans `ma-marque/design.md` : fond anthracite, accent or, titres en Montserrat Black, pas de musique. Je l'utilise pour tes montages. OK ? »*
4. Si oui : écrire `brand/design.json` avec les clés du kit (copier ses valeurs exactement, ne jamais les « améliorer ») et copier l'original en `brand/design.md` (en laissant son fichier en place). Ensuite demander **seulement** ce qui manque (souvent les sons de `sfx/`, `max_hold`, les sous-titres), une question à la fois, meilleure hypothèse en premier.
5. Si deux fichiers se contredisent, montrer les deux valeurs et demander laquelle gagne.
6. Rien trouvé ? Faire l'interrogatoire complet ci-dessous.

## Avant les questions
1. Lire `brand/a_propos/` (faire `a-propos.md` d'abord s'il est vide : le style doit coller à la personne et à l'audience).
2. Si `brand/design.md` existe, le montrer et demander seulement ce qu'il veut changer.
3. Demander 2 à 5 références qu'il aime (vidéos, chaînes, miniatures, sites). S'il donne des liens, les regarder et dire ce que fait chacune. Les références sont des idées, jamais un modèle à cloner.

## Raccourci : partir d'un style prêt à l'emploi
Proposer d'abord : *« On part d'un style MontageFlow (halo, studio, ciel — les styles studio, rendu haut de gamme — ou nuit, creme, neon, editorial, pop, afro, minimal) et on l'ajuste, ou on construit le tien de zéro ? »*. Avec un style, écrire `"style": "<nom>"` dans `design.json` et ne poser que les questions qui changent quelque chose (accent, polices, sous-titres, logo). Ses valeurs : `scripts/edit_kit/theme.py` → `STYLES`.

## L'interrogatoire, une question à la fois
Une question à choix à la fois, 2 à 4 options concrètes, ta recommandation en premier. **Montrer plutôt que décrire** dès que c'est visuel : afficher un petit aperçu de chaque option sur un cadre 16:9 et un cadre format miniature.

Dans l'ordre, sans passer à la suite tant que la branche n'est pas réglée :
1. **Personnalité :** trois mots pour l'ambiance de la chaîne (calme, énergique, geek, luxe, joueur…). Tout le reste doit coller.
2. **Fond :** sombre, clair, texture ou couleur. Montrer 3 nuanciers avec du vrai texte dessus.
3. **Couleur d'accent :** un accent principal (4 options sur le fond choisi). Demander si une deuxième couleur est permise, et quand.
4. **Couleur du texte :** contraste vérifié sur le fond (viser au moins 4,5:1 et donner le chiffre).
5. **Polices :** 3 maximum : une grosse police de titre, une pour sous-titres/corps, une mono optionnelle pour le code, les URL et les noms d'outils. Polices gratuites (Google Fonts) sauf licence achetée. Montrer chacune avec le vrai nom de la chaîne, accents compris (é, è, à, ç).
6. **Style des gros textes :** aplat, dégradé, contour, lueur ou ombre. Montrer chacun.
7. **Miniatures :** avec ou sans visage, combien de mots (3-5 max), mêmes polices ou police dédiée.
8. **Sous-titres :** oui ou non, une ou deux lignes, mot surligné ou statique, position (au-dessus de ~70 % de la hauteur pour que la barre de progression YouTube ne les cache jamais).
9. **Son :** musique oui ou non, puis les bruitages. MontageFlow a déjà sa bibliothèque de ~500 sons CC0 (voir `references/sfx.md`), donc rien n'est obligatoire :
   - Proposer de choisir une **ambiance sonore** (`sfx_theme`) : `minimal` (discret, défaut conseillé pour les tutos), `soft` (doux, rond), `mechanical` (clics nets, tech), `cinematic` (plus ample), `glass` (cristallin). Ou aucune : le kit par défaut.
   - Lancer `python <skill>/scripts/sons.py page` et lui faire écouter `sons_apercu.html` s'il veut choisir lui-même ; chaque son retenu va dans `sfx/` avec `sons.py choisir <nom> <fichier>`.
   - S'il a ses propres sons (achetés, enregistrés, Pixabay, Mixkit), les déposer dans `sfx/` nommés d'après chaque son (`sfx/whoosh.wav`, `sfx/pop.mp3`…) : ils passent avant la bibliothèque. Jamais de pack « mèmes » ou « no copyright » sans licence vérifiable.
   - Règle de volume : la voix toujours au-dessus, un effet à la fois. Enregistrer les bruitages voulus dans `sfx` de design.json (les autres ne seront pas utilisés).
10. **Rythme :** à quelle fréquence quelque chose de nouveau apparaît (par exemple toutes les 2-3 s en tuto, plus lent en histoire). Enregistrer la tenue maximale en secondes dans `max_hold`.
11. **Liste « Jamais » :** ce qu'il ne veut jamais (flashs, transitions glitch, caméra tremblée, gens de banque d'images, plus d'une chose qui bouge à la fois…).
12. **Formats :** quels types de vidéos il fait (tuto, essai, liste, face caméra, reels) et si un type a son propre look.

Réponse floue → reposer la question avec des options plus nettes. Deux réponses qui se contredisent (une chaîne « calme » avec des transitions glitch) → le signaler et le faire choisir.

## Écrire le résultat
1. `brand/design.md` : court, lisible, daté : chaque décision avec une ligne de pourquoi. Finir par la liste « Jamais ».
2. `brand/design.json` (les scripts lisent ces clés, les garder telles quelles) :
```json
{
  "background": "#111111",
  "text": "#FFFFFF",
  "accent": "#FFCC00",
  "accent_2": null,
  "font_title": "Font Name",
  "font_body": "Font Name",
  "font_mono": "Font Name",
  "caption_size": 56,
  "caption_position": "bottom",
  "sfx": ["click", "whoosh", "pop", "ding"],
  "sfx_theme": "minimal",
  "music": false,
  "max_hold": 4.5,
  "style": "nuit",
  "fond": "blobs",
  "transition": "zoom",
  "sous_titres": "pop",
  "sous_titres_actifs": true,
  "barre_progression": true,
  "chaine": "NOM DE LA CHAÎNE",
  "slogan": "Merci d'avoir regardé !",
  "ecran_fin": 10,
  "musique": "fond.mp3",
  "musique_volume": 0.28
}
```
Les valeurs ci-dessus sont des exemples : écrire celles du créateur. `style` est optionnel ; s'il est là, les autres clés le personnalisent.
Styles studio (`halo`, `studio`, `ciel`) : deux clés en plus, `"font_accent"` (police du mot-clé, par exemple `"Instrument Serif"`) et `"mot_cle"` (`serif`, `couleur` ou `surligne`). Voir `references/scenes-studio.md`. Logo : `brand/logo.png` (fond transparent).
3. Dire d'où viendra chaque son de `design.json` → `sfx` : fichier du créateur dans `sfx/`, ambiance sonore ou kit par défaut.
4. Montrer un guide de style d'une page (page HTML) : nuanciers, polices, une miniature exemple, une image de sous-titre exemple et la liste « Jamais ».

## Changements ultérieurs
Quand le créateur valide une nouvelle règle, l'ajouter à `brand/design.md` avec la date, mettre `design.json` à jour si une valeur change, et garder l'ancienne valeur sur une ligne « Modifié » pour que l'historique reste lisible.
