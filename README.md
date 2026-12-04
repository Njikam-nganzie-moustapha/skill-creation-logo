# creation-logo — skill Claude Code

Méthode de création de logo (leçons apprises sur de vrais retours) + moteur de dessin vectoriel `vecto.py`.

## Installation
Copier le dossier `skill/` vers `~/.claude/skills/creation-logo/` (Windows : `C:\Users\<toi>\.claude\skills\creation-logo\`).
Puis : `pip install numpy fonttools skia-pathops`. Chrome requis pour les rendus PNG.

## Contenu
- `skill/SKILL.md` : déclencheur + étapes
- `skill/lecons-logo.md` : règles (refusé / validé / juridique)
- `skill/banque-effets.md` : effets graphiques aimés / refusés
- `skill/tools/vecto.py` : moteur de dessin
- `skill/fonts/` : Montserrat, Gloock (SIL OFL)

## Prérequis pour que ça marche vraiment
- Python + `pip install numpy fonttools skia-pathops`, Chrome installé.
- **Télécharge tes références** dans `skill/references/1-VALIDE/` (10-20 logos/designs qui te plaisent) et note-les dans `INDEX.md`. Sans ça le skill produit du générique.
- Le skill s'enrichit tout seul : après chaque retour, il ajoute la leçon dans `lecons-logo.md`, l'effet dans `banque-effets.md` et la référence dans `INDEX.md`. Commit ces fichiers pour les garder.
