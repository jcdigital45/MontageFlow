# MontageFlow

**Donne ta voix off ou ta vidéo face caméra. Récupère un montage terminé, pour YouTube ou en reel, dans ton propre style.**

MontageFlow est un skill pour agents IA (Google Antigravity, Claude, Claude Code, Codex…) qui monte tes vidéos en code : écrans de mots, vrais écrans de sites et d'applis, b-roll, GIF, comparatifs, graphiques, schémas, chats et terminaux recréés, bruitages. Chaque visuel tombe pile sur le mot que tu prononces.

## Comment ça marche
| | Étape | Ce qui se passe |
|:-:|---|---|
| **1** | **Ton style** | Dis *« crée mon design system »*. Il te pose quelques questions (couleurs, polices, sous-titres, sons, rythme) et enregistre tes réponses. Toutes tes vidéos suivantes les respectent. |
| **2** | **Ta voix off ou ta vidéo** | Dépose ta voix off ou ta vidéo face caméra, tes captures et tes clips, puis dis *« monte cette vidéo »* (ou *« fais-en un reel »*). Il cale chaque mot. |
| **3** | **Storyboard d'abord** | Tu reçois une image par plan avant tout rendu. Tu changes ce qui ne te plaît pas. |
| **4** | **Rendu + vérification** | Il fait le rendu avec HyperFrames, regarde ses propres images et réécoute le résultat avant de te le livrer. |
| **5** | **Il apprend** | Chaque remarque (*« pas de texte sur le b-roll »*) devient une règle datée : le montage suivant l'applique déjà. |

## Un rendu motion design pro, automatiquement
- **Styles studio (nouveau)** : `halo` (nuit + halo lumineux, par défaut), `studio` (crème + serif italique), `ciel` (blanc + bleu). Une idée à la fois en très grand, le texte qui s'écrit **mot par mot au rythme de ta voix** avec son mot-clé dans une autre police, des captures posées en 3D, des miniatures en arc, des blocs et des cubes 3D, des chiffres à rouleaux, des enchaînements continus sans coupe franche et ta signature de fin « On commence ».
- **10 styles prêts à l'emploi** : halo, studio, ciel, nuit, creme, neon, editorial, pop, afro, minimal, avec fonds animés (lumières, grille néon, papier, formes, motif africain), grain et vignette.
- **Sous-titres animés incrustés** mot à mot, le mot prononcé s'allume (3 styles : pop, boîte, souligné).
- **Transitions** entre chaque plan (zoom, flou, glissé), léger mouvement de caméra, barre de progression, ton logo en filigrane.
- **Plus de 35 types de plans animés** : jauges, barres, tickets, comparatifs, cartes, feuilles de route, schémas, chats, terminaux, faux écrans…
- **Direction artistique contrôlée** : chaque montage reçoit une note sur 100 (rythme, variété, synchro des animations, règles du face caméra) et l'agent corrige tout seul avant de te montrer le storyboard.
- **Des vidéos qui racontent une histoire** : objets « fil rouge » qui reviennent et évoluent (terminal, cartes d'étapes), titres de scène, badges massifs, et scènes codées sur mesure quand aucun plan tout fait ne colle.
- **Rendu 4K** en option.
- **Dérushage des longs tutoriels** : ta voix du téléphone calée sur l'enregistrement d'écran (au centième, glissement d'horloge corrigé), silences, « euh », bégaiements et prises ratées coupés (la dernière prise est gardée), temps morts accélérés, avec un rapport à relire avant d'appliquer. Puis zooms sur une zone, cadres lumineux et chapitres sur ton écran.
- **Graphiques animés** : compteurs, donuts, courbes, classements ; la valeur finale tombe pile sur le mot prononcé.
- **Face caméra pro** : visage seul, infos à côté du visage (mot-clé, chiffre, liste, logo) ou plein écran graphique, avec les règles de rythme des monteurs.
- **Musique** : tempo détecté, coupes calées sur le rythme, musique baissée automatiquement sous ta voix.
- **Écran de fin YouTube** : ton logo animé, le nom de ta chaîne et les zones pour les vidéos suggérées.
- **Polices pro intégrées** (Montserrat, Inter, Space Grotesk, Archivo, Poppins, Bricolage Grotesque, Instrument Serif, Figtree, JetBrains Mono) : rendu identique chez tout le monde, même hors connexion.
- **Marche même sans Whisper** : ton script peut être calé directement sur ta voix off.
- **Le savoir-faire d'un animateur** intégré : durées, courbes, chorégraphie, raccords, contrôle qualité (inspiré de LottieFiles et iart-ai).

## Trois types de montage
- **Voix off** : les visuels se suivent sur ta voix.
- **Face caméra** : ta vidéo est coupée exactement comme ta voix (silences retirés, synchro image par image), puis ton visage alterne avec les écrans, textes et schémas : bandeau nom, gros texte, zoom sur le mot, bulle ronde sur les écrans.
- **Reels 9:16** (TikTok, Shorts, Reels) : même chose en vertical ; avec face caméra, les écrans se posent en haut et ton visage reste en bas.

## Bibliothèque de sons intégrée
Près de **500 effets sonores CC0** (domaine public, gratuits même pour des vidéos monétisées) : whoosh, transitions, pops, clics, clavier, dings, impacts, risers, glitchs, ambiances, et **5 ambiances sonores** d'interface au choix (minimal, soft, mechanical, cinematic, glass). Chaque montage écrit un fichier `CREDITS_SONS.txt` avec la source de chaque son, utile contre les réclamations Content ID. Tu peux aussi utiliser tes propres sons : ils passent toujours en premier.

## Prérequis
- **Python 3.10+** et **FFmpeg** (Windows : `winget install Gyan.FFmpeg` · Mac : `brew install ffmpeg`)
- **Node.js**
- **HyperFrames**, le moteur de rendu gratuit : [github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- Les bibliothèques Python du skill : `pip install -r requirements.txt`

## Installation

### Google Antigravity
**Pour un seul projet** : dans le dossier de ton projet de montage :
```bash
git clone https://github.com/jcdigital45/montageflow .agents/skills/montageflow
```
**Pour tous tes projets** : clone-le dans le dossier des skills globaux d'Antigravity (`~/.gemini/config/skills/` ou, selon ta version, `~/.gemini/antigravity/skills/`) :
```bash
git clone https://github.com/jcdigital45/montageflow ~/.gemini/config/skills/montageflow
```
Puis installe les bibliothèques Python : `pip install -r requirements.txt` depuis le dossier du skill.

### Gemini CLI
Une seule commande :
```bash
gemini skills install https://github.com/jcdigital45/montageflow
```
Pour un seul projet, ajoute `--scope workspace`. Vérifie avec `gemini skills list`.

### Claude Code
```bash
git clone https://github.com/jcdigital45/montageflow .claude/skills/montageflow
```

### Claude (application)
1. Télécharge le fichier : **[montageflow.skill](https://github.com/jcdigital45/montageflow/raw/main/telecharger/montageflow.skill)**
2. Dans Claude, ajoute-le à tes skills.

## Ton premier montage
1. Ouvre ton dossier de travail dans l'agent et dis : **« crée mon design system »**.
2. (Optionnel) Choisis tes sons : `python scripts/sons.py page` pour tous les écouter. Sans rien faire, MontageFlow utilise sa bibliothèque intégrée.
3. Dis **« monte cette vidéo »** et donne ta voix off et tes fichiers.
4. Valide le storyboard, donne tes remarques, récupère ton MP4.

## Langue
La transcription est en français par défaut. Pour une autre langue, définis `MF_LANG` (par exemple `MF_LANG=en`). Sur un PC puissant, `MF_WHISPER=medium` donne une transcription plus précise.

## Règles qu'il suit
- **Tes mots restent les tiens** : le texte à l'écran reprend exactement ton script.
- **Il demande au lieu de deviner** quand une phrase, un fichier ou un plan n'est pas clair.
- **Uniquement des médias dont tu as les droits** : tes enregistrements, tes captures, du stock libre, tes propres bruitages.

---
Code : licence MIT, voir [LICENSE](LICENSE). Travaux tiers intégrés : [LICENCES-TIERS.md](LICENCES-TIERS.md). Sons : CC0, voir [sons/LICENCES.md](sons/LICENCES.md).

## Auteur
Créé par **Jean-Claude, JC DIGITAL**. Retrouve les tutos sur la chaîne YouTube : **[youtube.com/@JCTECH2](https://www.youtube.com/@JCTECH2)**
