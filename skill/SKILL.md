---
name: creation-logo
description: Méthode éprouvée de création de logo et d'identité visuelle (champ lexical, dessin en code avec courbes de Bézier, rendu Chrome, tests couleur/inversé/mono/16 px). À charger AVANT toute demande de logo, monogramme, étiquette produit ou affiche, pour éviter les refus récurrents (« amateur », « bizarre »).
---

# Création de logo : méthode validée

**Trap** : repartir de zéro, faire inventer des formes par un sous-agent, mettre en page « en boîtes », ignorer les refus passés.
**Fix** : lire `lecons-logo.md` (règles issues de vrais refus/validations), puis `banque-effets.md` (effets ✅/🟡/❌), puis dessiner soi-même.

## Prérequis (sinon le skill est peu efficace)
1. `pip install numpy fonttools skia-pathops` et Google Chrome installé.
2. Polices : déjà dans `fonts/` ; en ajouter 3-5 autres à caractère (Fraunces, DM Serif Display, Plus Jakarta Sans…).
3. **Références** : télécharger 10-20 logos/designs qui TE plaisent (marques de ton secteur, Pinterest, Behance, Dribbble) dans `references/1-VALIDE/`, + quelques refusés dans `3-ECARTE/`, et les lister dans `references/INDEX.md` (1 ligne : pourquoi). Sans références, l'agent retombe sur le style générique.
4. Si `references/1-VALIDE/` est vide : DEMANDER à l'utilisateur ses références avant de dessiner.

## Enrichissement continu (obligatoire)
Après CHAQUE retour de l'utilisateur (refus, validation, « cool mais… ») :
- ajouter la règle dans `lecons-logo.md` (verbatim du retour + ce qu'il veut dire) ;
- ajouter l'effet dans `banque-effets.md` (✅ / 🟡 / ❌) ;
- ranger toute nouvelle image dans `references/` + une ligne dans `INDEX.md`.
Lire ces 3 fichiers avant chaque nouveau logo.

## Étapes
1. **Champ lexical d'abord** : univers, mots, symboles compris au premier regard. Pas de dessin avant.
2. **Une seule idée** : une lettre qui devient le symbole (ou double lecture claire). Pas de formes inventées, pas de traits fins, pas d'arcs raides, pas de nervures, pas de débordement.
3. **Dessiner en code** avec `tools/vecto.py` (Bézier cubiques, épaisseur variable, feuilles, rubans, texte en tracés, booléens, planche de test).
   Dépendances : `pip install numpy fonttools skia-pathops` ; Chrome installé (headless pour le rendu).
   Polices fournies dans `fonts/` (Montserrat, Gloock — licence OFL).
4. **Rendre en PNG, REGARDER, corriger** : 2 à 3 passes minimum.
5. **Toujours tester** : couleur, inversé, mono, et 128 / 48 / 16 px sur la même planche (`sheet(...)`).
6. Montrer le glyphe seul (grand) À CÔTÉ de son usage réel.
7. Quand une forme est validée : ne corriger que le défaut nommé ; une idée neuve se propose en variante, jamais en remplacement.
8. Vérifier le légal avant livraison : pas de « Bio » sans certification, disponibilité du nom, ressemblance avec une marque du secteur.

## Exemple minimal
```python
from vecto import *
a = leaf(300, 120, belly=.42, petiole=20).rotate(-22)
m = union(text("Marque", MONT, 120, wght=800), a.translate(400, 0))
d = Doc(1000, 1000, bg="#F8F1E5"); d.add(m, fill=lin("#2E8B57", "#0F3D2E")); d.save("x.svg"); d.png("x.png")
sheet(lambda: m, "planche.png")
```
(Lancer depuis `tools/`, SANS `python -I`.)
