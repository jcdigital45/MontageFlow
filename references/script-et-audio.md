# Script et audio

Un bon montage commence par un script montable et une voix off propre et resserrée. Une voix off qui divague oblige à deviner les visuels ; des temps forts clairs et un audio serré font tomber chaque plan sur son mot.
À utiliser avant le montage, en partant d'un sujet, d'un brouillon ou d'une voix off brute.

## Partie 1 · Écrire pour le montage
Lire `brand/a_propos/` d'abord pour que la voix, l'audience et les exemples collent au créateur.

### Forme et rétention
- **Accroche (~15 premières s) :** commencer par le résultat final, la surprise ou le problème, jamais « salut tout le monde, bienvenue sur ma chaîne ». Montrer le premier vrai résultat vers 0:15 et glisser 2-3 aperçus rapides de la suite dans les 10 premières secondes.
- **Une raison de rester :** l'élément le plus fort en premier, en garder un fort pour la fin et l'annoncer tôt.
- **Casser le rythme :** pas le même gabarit de 30 s pour chaque section. Alterner coups rapides (10 s), petites histoires (« ça m'a sauvé quand… ») et avant/après.
- **Un seul fil du début à la fin :** chaque section mène à la suivante. Si on ouvre sur un problème, le retourner avec une histoire personnelle (« avant, je pensais que… ») vers une réponse concrète.
- **Conclusion :** revenir à l'accroche et finir proprement sur l'appel à l'action du créateur.

### Écrire en temps forts visuels
- **Phrases courtes, une idée par souffle**, avec de temps en temps une phrase plus longue « à voix haute » pour le naturel.
- **Retournements et raisons explicites :** « mais » pour retourner une idée (→ plans `strike2` ou `pick2`), « parce que » juste après une affirmation, « … » avant une révélation.
- **Exemples concrets et vrais chiffres :** remplacer l'abstrait par du quotidien (« demande-lui de créer une boutique en ligne ») et de vrais chiffres (« d'un an, à 8 mois, à 3 mois » → `bars2` ou `words`).
- **Supprimer les clichés d'IA :** « personne n'en parle », « soyons honnêtes », « dans le monde d'aujourd'hui », « révolutionnaire », « débloquer », « plongeons dans », les rafales de mots seuls et les incises à tiret.
- **Marquer les repères visuels et les liens :** l'URL à côté de chaque nom d'outil, et un petit tableau `phrase → visuel` (indispensable pour un tuto à l'écran : le script doit suivre l'ordre exact des actions).

## Partie 2 · Montage audio
Lancer depuis `videos/<nom>/audio/` avec `voice.mp3` en place.
Face caméra : `python <skill>/scripts/facecam.py extraire ../source.mp4` crée d'abord `voice.mp3` à partir du son de la vidéo ; après `tighten.py`, `python <skill>/scripts/facecam.py couper ../source.mp4` coupe la vidéo pareil.

### 1. Transcrire et repérer les passages sautés
```bash
python <skill>/scripts/transcribe.py voice.mp3 ../script.txt
```
- Passer `../script.txt` pour que Whisper orthographie bien les noms d'outils et les termes.
- Langue : français par défaut. Autre langue : `MF_LANG=en` (Windows PowerShell : `$env:MF_LANG="en"`).
- **Sans Whisper** (PC trop faible, modèle qui ne se télécharge pas, pas d'internet) : `python <skill>/scripts/aligner.py voice.mp3 ../script.txt` cale le texte exact du script sur les pauses de la voix et écrit `words.json` (précision ~0,1 s, suffisante pour le montage). Le texte doit correspondre mot pour mot à la voix off (cas d'une voix ElevenLabs ou d'un script lu).
- **Passages sautés :** `transcribe.py` avertit s'il y a un trou de plus de 4 s entre deux segments ou si la transcription s'arrête plus de 5 s avant la fin de l'audio. Whisper saute parfois 20 à 30 s de parole.
- **Si un passage a sauté :** découper cette plage, la transcrire, décaler ses temps et la fusionner dans `words.json` avant de resserrer :
  ```bash
  ffmpeg -ss <DEBUT> -to <FIN> -i voice.mp3 slice.wav
  python <skill>/scripts/transcribe.py slice.wav ../script.txt
  ```
  (attention : la commande réécrit `words.json` ; renommer l'original d'abord).

### 2. Couper les pauses et normaliser (`tighten.py`)
```bash
python <skill>/scripts/tighten.py
```
Ce que fait `tighten.py` :
- Détecte les silences de plus de 0,30 s (-34 dB) et les réduit à 0,22 s (fondus de 12 ms à chaque coupe, pas de clics).
- Si `voiceover_cadence.txt` existe avec des balises `<break time="0.5s"/>`, garde ces pauses voulues et resserre tout le reste.
- Normalise à la cible YouTube (-14 LUFS, -1,5 dBTP) en 48 kHz et écrit `voice_tight.wav` + `words_tight.json` + `cuts.json`.
- **Rythme (optionnel) :** en français, viser environ 150–175 mots/min après resserrage. Le débit doit rester posé et naturel, jamais pressé : n'accélérer légèrement (`atempo`, 1,05x maximum) que si la voix est nettement traînante, et refaire `transcribe.py` après tout changement de vitesse.

### 3. Vérifier le mix final
Après `build.py` et le rendu HyperFrames :
```bash
python <skill>/scripts/edit_kit/final_check.py videos/<nom> videos/<nom>/renders/<nom>_v01.mp4
```
Confirmer que chaque mot s'entend (aucun bruitage ne couvre un mot) et que la loudness tourne autour de -14 LUFS. Whisper se trompe parfois tout seul : vérifier chaque endroit signalé à l'oreille avant de changer le montage.
