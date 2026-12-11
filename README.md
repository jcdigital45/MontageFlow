# MontageFlow

**Donne ta voix off. Récupère un montage YouTube terminé, dans ton propre style.**

MontageFlow est un skill pour agents IA (Google Antigravity, Claude, Claude Code, Codex…) qui monte tes vidéos en code : écrans de mots, vrais écrans de sites et d'applis, b-roll, GIF, comparatifs, graphiques, schémas, chats et terminaux recréés, bruitages. Chaque visuel tombe pile sur le mot que tu prononces.

## Comment ça marche
| | Étape | Ce qui se passe |
|:-:|---|---|
| **1** | **Ton style** | Dis *« crée mon design system »*. Il te pose quelques questions (couleurs, polices, sous-titres, sons, rythme) et enregistre tes réponses. Toutes tes vidéos suivantes les respectent. |
| **2** | **Ta voix off** | Dépose ta voix off, tes captures et tes clips, puis dis *« monte cette vidéo »*. Il cale chaque mot. |
| **3** | **Storyboard d'abord** | Tu reçois une image par plan avant tout rendu. Tu changes ce qui ne te plaît pas. |
| **4** | **Rendu + vérification** | Il fait le rendu avec HyperFrames, regarde ses propres images et réécoute le résultat avant de te le livrer. |
| **5** | **Il apprend** | Chaque remarque (*« pas de texte sur le b-roll »*) devient une règle datée : le montage suivant l'applique déjà. |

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
2. Dans Claude, ajoute-le dans tes skills (Paramètres → Capacités → Skills).

## Ton premier montage
1. Ouvre ton dossier de travail dans l'agent et dis : **« crée mon design system »**.
2. Mets tes propres bruitages dans `sfx/` (`click`, `whoosh`, `pop`, `ding`, `typing`…).
3. Dis **« monte cette vidéo »** et donne ta voix off et tes fichiers.
4. Valide le storyboard, donne tes remarques, récupère ton MP4.

## Langue
La transcription est en français par défaut. Pour une autre langue, définis `MF_LANG` (par exemple `MF_LANG=en`). Sur un PC puissant, `MF_WHISPER=medium` donne une transcription plus précise.

## Règles qu'il suit
- **Tes mots restent les tiens** : le texte à l'écran reprend exactement ton script.
- **Il demande au lieu de deviner** quand une phrase, un fichier ou un plan n'est pas clair.
- **Uniquement des médias dont tu as les droits** : tes enregistrements, tes captures, du stock libre, tes propres bruitages.

---
Licence MIT, voir [LICENSE](LICENSE).
