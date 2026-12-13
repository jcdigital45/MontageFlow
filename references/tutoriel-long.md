# Tutoriel long (enregistrement d'écran de 10 min à plusieurs heures)

Pour un enregistrement brut : silences, bruits, phrases ratées puis reprises, temps d'attente, et souvent une meilleure voix enregistrée à part (téléphone, micro). Objectif : une vidéo propre et rythmée, avec la bonne voix, puis l'habillage MontageFlow par-dessus. On ne refait pas 50 minutes de motion design : on garde l'écran comme base et on ajoute zooms, cadres, infos, chapitres et sous-titres aux bons moments.

## Dossier
```
videos/<nom>/
  ecran.mp4          l'enregistrement d'écran (avec son son d'origine, même médiocre : il sert à caler la bonne voix)
  voix_tel.m4a       (optionnel) la voix enregistrée en même temps sur un autre appareil
  script.txt         (optionnel) les noms d'outils, de sites, de commandes : aide Whisper à bien les écrire
```

## Étapes
1. **Caler la bonne voix** (si elle existe) — dans `videos/<nom>/` :
   `python <skill>/scripts/derush/synchro_voix.py ecran.mp4 voix_tel.m4a`
   → `audio/voice.wav` : la voix calée sur l'écran, décalage de départ et glissement d'horloge entre appareils corrigés (précision < 1 image). Si la confiance affichée est faible, les deux fichiers ne viennent pas de la même prise : demander au créateur.
   Sans voix séparée : `ffmpeg -i ecran.mp4 -vn -ac 1 -ar 48000 audio/voice.wav`.
2. **Transcrire** : `cd audio && python <skill>/scripts/transcribe.py voice.wav ../script.txt` (Whisper ; sur une longue vidéo, prévoir du temps : environ le temps réel avec le modèle `small`). Lire les avertissements de passages sautés et les corriger.
3. **Plan de coupes** — dans `videos/<nom>/` : `python <skill>/scripts/derush/derush.py plan ecran.mp4`
   → `derush/rapport.txt` : chaque coupe avec son heure, son type et le texte retiré :
   - REPRISE : phrase recommencée, on garde la **dernière** prise ;
   - BÉGAIEMENT : mots répétés (« je vais je vais ») ;
   - HÉSITATION : « euh », « heu », « bah »… ;
   - SILENCE : pause > 0,6 s réduite à 0,3 s ;
   - TEMPS MORT : pause > 3 s, **accélérée x4** si l'écran bouge (chargement, installation), coupée sinon.
   **Montrer les REPRISES au créateur** avant d'appliquer (c'est là qu'une erreur de détection coûterait une phrase utile). Réglages dans `derush/reglages.json` : `{"silence_min": 0.6, "silence_garde": 0.3, "temps_mort": 3.0, "acceleration": 4.0}`. **Pour garder un passage** que l'outil voulait couper : ajouter `"garder": [[312.5, 330.0]]` (début et fin en secondes de l'enregistrement d'origine, lus dans le rapport), puis relancer `plan`.
4. **Appliquer** : `python <skill>/scripts/derush/derush.py appliquer ecran.mp4`
   → `assets/ecran_derushe.mp4`, `audio/voice_tight.wav` (-14 LUFS), `audio/words_tight.json` : synchro image/son exacte, sans dérive même sur des centaines de coupes. Regarder 2-3 passages avant de continuer.
5. **Habillage** : `shots.py` en mode tutoriel :
   ```python
   BASE = "ecran_derushe.mp4"
   MODE = "tutoriel"
   ETAPES = [("Installer", "installer"), ("Configurer", "configurer"), ("Tester", "lancer")]
   SHOTS = [
       dict(at="bonjour à tous", kind="base", titre=("Jean-Claude", "JC DIGITAL"), titre_at="bonjour"),
       dict(at="dans cette vidéo", kind="etapes", titre_scene="Au programme"),
       dict(at="première étape", kind="chapter", no="01", name="INSTALLER", sub="le serveur"),
       dict(at="on clique sur", kind="base", zone=(1100, 60, 700, 380), zone_at="clique", dezoom_at="voilà"),
       dict(at="la commande", kind="base", cadre=(80, 500, 560, 300), cadre_at="commande"),
       dict(at="ça coûte", kind="base", infos=[("chiffre", 0, " €", "par mois", "rien")]),
   ]
   ```
   - **base** : l'écran plein cadre (même moteur que `face`) ; options :
     - `zone=(x, y, largeur, hauteur)` + `zone_at="mot"` : zoom fluide sur cette zone de l'écran (coordonnées en 1920×1080), `dezoom_at="mot"` pour revenir ;
     - `cadre=(x, y, l, h)` + `cadre_at="mot"` : cadre lumineux autour d'un bouton, le reste s'assombrit, avec un clic ;
     - `infos=[…]`, `texte=`, `titre=` comme en face caméra.
   - Repérer les coordonnées : extraire une image (`ffmpeg -ss <s> -i assets/ecran_derushe.mp4 -frames:v 1 cadre.png`) et la regarder.
   - Entre les passages d'écran : `chapter` à chaque grande étape, `etapes` en fil rouge (cocher au fil de la vidéo), `compteur`, `badge`, `term`… pour les moments clés.
   - Règles (note « Direction artistique (tutoriel) ») : rien de nouveau à l'écran pendant plus de 45 s → un zoom, un cadre ou une info ; au moins un chapitre toutes les ~10 min.
6. **Vérifier et rendre** : storyboard, puis rendu par parties si besoin (`ONLY=<section>`), puis le rendu complet. Sur une vidéo de 50 min, le rendu prend du temps : le lancer quand le PC est libre.

## Intro enregistrée à part
L'intro (voix off ou face caméra) se monte comme une vidéo à part (`videos/<nom>-intro/`), puis les deux MP4 se mettent bout à bout :
`ffmpeg -f concat -safe 0 -i liste.txt -c copy final.mp4` (même format et même fréquence d'images pour les deux).
