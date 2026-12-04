# Leçons de création de logo

À relire AVANT tout logo. Chaque règle vient d'un refus ou d'une validation réelle.

## 1. Méthode qui marche
- Dessiner soi-même (modèle fort), rendre en PNG avec Chrome headless, REGARDER le PNG, corriger, 2 à 3 passes. Les sous-agents qui inventent des formes plafonnent (résultat « merdique », « amateur »).
- Toujours tester : couleur, inversé, mono, et 128 / 48 / 16 px sur la même planche.
- Ajouter un calque de contrôle quand une règle géométrique compte (ex. silhouette d'un vrai A en gris sous la variante → preuve qu'il n'y a pas de débordement).
- Commencer par le CHAMP LEXICAL (univers, mots, symboles compris au premier regard), puis seulement dessiner. Sans ça, on produit « des trucs bizarres ».
- Les références servent à comprendre la qualité attendue, pas à être recopiées ni régénérées.

## 2. Ce qui est refusé (verbatim)
- Traits fins façon gravure, main dessinée à main levée, feuille = ellipse : « merdique », « trop amateur ».
- Courbes faites d'arcs de cercle et de traits droits : « pas naturel », « monogrammes trop bêtes ».
- Feuille qui déborde de la lettre ; nervures détaillées : « pas de débordement, pas de détail sur veine de feuille ».
- Police basique (Poppins seule) : « police trop basique, pas de wow ».
- Formes inventées qui ne correspondent à rien (A-ogive, a « Desi » méconnaissable, continent-feuille avec nervure-fissure) : « ne me produis plus des trucs bizarres ».
- Bol de ndolé cuit comme symbole : hors sujet, il veut la plante, la nature.

## 3. Ce qui est validé ou demandé
- Une seule idée qui remplace une lettre (modèles Santo, Closify, une marque concurrente) : « commence à ressembler à quelque chose ».
- Double lecture qui se comprend du premier coup (Grow Naturals : pot + G + pousse ; greenfiber : G + feuille = icône).
- La lettre devient la plante dans un seul geste continu (pleins/déliés, terminaisons effilées) — pas une feuille posée à côté.
- Courbes naturelles : axe en Bézier, épaisseur variable, ventre de feuille vers 40-50 %, pointe étirée, pétiole.
- Plusieurs déclinaisons et monogrammes d'un même système.
- Lettres composées de feuilles réelles, sans forme parasite : K = deux feuilles (la tige et les bras), m avec feuilles en éventail sur l'épaule, Aura = feuilles logées dans les contre-formes (rien ne déborde).
- Couleurs vives possibles (jaune pâle, forêt, ambre, anis) — le symbole n'a pas à tout raconter ; mais le texte prend toujours une couleur qui contraste.
- Polices pro avec du caractère : Gloock, Fraunces (wonk), Gabarito, Montserrat, Plus Jakarta Sans, DM Serif Display.
- Symboles compris immédiatement : silhouette de l'Afrique + feuille posée sur le pays d'origine (Cameroun pour le ndolé).

- TOUJOURS montrer le glyphe seul (grand, sur grille) À CÔTÉ de son usage réel (logo, inversé, tailles 128/48/16) : « toujours montrer à quoi ressemble le glyphe ou ce qui sera utilisé ».
- Réf. Armena (A luxe) : un seul trait calligraphique plein/délié, la jambe droite devient feuille. → donné « A-feuille » (délié + feuille pleine), le plus élégant à ce jour.
- Réf. GQH Naturals (« disposition text ») : lettres serrées en bloc compact, la queue d'une lettre file en feuille, la sous-ligne se cale sous la fin du mot (alignée à droite), pas centrée au hasard. Toujours proposer plusieurs dispositions : horizontale, bloc justifié, étiquette avec séparateur, cachet.
- Verdict 30 nov : a-pousse ok, O-pousse ok, A-feuille okay, F-feuilles « l'idée est cool mais pas jolie à voir » (fût épais + feuilles collées = lourd) → redessiné en délié (plein en bas, fin en haut, courbe en feuille).
- Document client : les dispositions du texte se font pour TOUTES les propositions (horizontale, empilée, étiquette inversée, cachet), une page par proposition + palettes + page « pour choisir / avant d'imprimer ». (A4 paysage, PDF via chrome --print-to-pdf).
- « Améliorer, pas modifier » = garder la forme validée intacte, ajouter UNE couche discrète. Demandé pour A-feuille : quelques veines ou un bout d'Afrique « pas dominant, le plus discret possible » (réf. African Gold Business, Africa One Mining). Test 3a-3e dans `board-afeuille-plus` : une seule nervure centrale en négatif, effilée = le plus propre ; 6 nervures secondaires = brindille brouillonne ; Afrique en négatif = trou/autocollant, trop présent ; Afrique ton sur ton = discret mais fait tache sur fond clair inversé.
- Grille de construction : un quadrillage arbitraire (64 px) = « pas logique », « doit être pro ». Version pro = UNE couleur, seulement la géométrie qui a un sens (cercles avec leur rayon, base / hauteur d'x / sommet, axes droits + angles), traits fins `vector-effect="non-scaling-stroke"`, glyphe en fantôme à 14 %, étiquettes rares en marge gauche, PAS de poignées de Bézier ; 3 règles écrites sous la grille. Chercher une logique chiffrée (ex. A-feuille : jambe et feuille à 68°). Code : `livrables\glyphs.js` (consA/consO/consF).
- a-pousse amélioré : le haut du fût se resserre en tige (86 → 14) d'un seul geste, au lieu d'un rectangle + tige rapportée.
- 30 nov (suite) : a-pousse avec l'Afrique en contre-forme + feuille unique = REFUSÉ (« je préfère l'avant, le résultat ne me plaît pas »). Il garde le a d'origine (2 feuilles orange/anis, contre-forme ronde) ; seule la jonction est corrigée (feuilles partant du même point + pétiole). Leçon : ne pas remplacer une forme qu'il aime par un « concept » ; proposer l'idée en variante à côté, jamais en remplacement.
- « Ça doit parler » (idée testée, non retenue pour le a) : le jeune plant à 2 feuilles = LE cliché bio (ne dit rien). Faire porter le SENS par la contre-forme : a-pousse v3 = contre-forme du a = silhouette de l'Afrique (×0,47, centrée dans le bol) → a + Afrique + plante en un seul signe, lisible à 16 px.
- Jonction feuille/tige : jamais une feuille posée sur un tube. Un SEUL contour le long d'un axe multi-segments (ribbonPts, épaisseur fonction de l'abscisse curviligne) : fût 86 → pétiole 16 → feuille → pointe. En couleur, la couleur de feuille commence au pétiole (sinon effet « bouteille »).
- Jonction de 2 feuilles sur une tige (O-pousse) : NE PAS refaire les feuilles en un seul contour depuis la verticale (elles fusionnent en bloc, forme perdue). Garder la forme validée et faire partir les deux feuilles du MÊME point (sommet de tige) avec un pétiole = largeur du haut de tige (14), au lieu d'une pointe nulle à deux points décalés → Y net, plus d'encoche. Règle générale : quand il valide une forme, ne corriger que le défaut nommé.
- Une 2e feuille ajoutée = retour au cliché. Une seule feuille + nervure = famille cohérente avec A-feuille.
- Retour cliente (la cliente) : un glyphe élégant mais monochrome paraît « trop mono, pas vif » ; elle veut la diversité de couleurs du a-pousse. → répartir la palette sur les PARTIES du glyphe (jambe / barre / feuille / moitiés de feuille), sans toucher la forme.
- Palettes « wow » agroalimentaires = tirées des ingrédients (Bissap, Mangue, Huile de palme, Piment, Avocat) ; texte toujours contrasté.

- Une cliente peut aimer deux variantes de couleur différentes : en faire un SYSTÈME (une par fond : clair / foncé) plutôt que forcer un choix.
- Pipeline fichiers finaux (réutilisable) : géométrie JS → JSON (node + vm) → Python fontTools (texte en tracés, Montserrat variable instanciée 600/800) → SVG (nervure en masque = vrai trou) → PNG transparents via Chrome `--default-background-color=00000000` → .ico via  (PIL absent). Ne jamais inventer de valeurs CMJN ou de contacts sur une planche.

- Glyphe multicolore : chaque jonction devient visible (jambe qui ne touche pas la pointe, barre qui flotte). Faire passer les pièces SOUS la feuille (ordre de dessin) et les prolonger. Toujours tester le glyphe en couleurs séparées, pas seulement en mono.
- Cohérence couleur = UNE règle valable sur tous les fonds (ex. « la lettre est l'encre, la feuille porte les couleurs ») + une règle de substitution quand une couleur = le fond. Mélanger deux variantes aimées en extrayant leurs couleurs dans une règle unique.

- Livraison client = UN dossier propre (`LIVRAISON-<marque>`) : 01-Logo (SVG/PNG/PDF), 02-Reseaux-sociaux (profil 1080 cercle-sûr sur chaque fond, couvertures FB 1640x624 / YouTube 2560x1440 / X 1500x500 / LinkedIn 1584x396, stories 1080x1920, posts 1080x1080 et 1080x1350), 03-Site-web (favicons + partage 1200x630), 04-Signature-email, LISEZMOI avec HEX + RVB. Non retenu → `_archives`, jamais supprimé. Généré par `formats.py` (Chrome headless, logo centré dans la zone sûre).

- Étiquette produit alimentaire (Ndolé lavé, 1er déc) : rameau vectoriel dessiné + aplats = « ne ressemble à rien, trop laid ». Il veut une VRAIE photo du produit en fond (« un bon fond »), l'illustration seulement en tout petit accent. Photos du web (kelianfood, Photoshopian Benasay) = droits d'auteur → interdites ; source libre : Wikimedia Commons filtré CC0 (API generator=search + extmetadata LicenseShortName). Meilleure option : photo prise par la cliente (lumière du jour, vue de dessus). Photo de plat cuisiné sur un produit cru → mention « Suggestion de présentation ».

- Étiquette alimentaire qui « commence à venir » (réf. Oúnje Ìbílè Mart) : structure de gamme claire = onglet logo en haut, nom du produit très gros, 2 cadres d'info fins (producteur / conservation), photo du produit en dôme posée sur une vague de couleur avec filets (orange + anis), badge rond poids, pilule origine, bas foncé avec DLC/lot. Réutilisable pour toute la gamme (egusi, crevettes…).

## 3b. Étiquettes / packaging alimentaire — éléments qui marchent (demandés par le créateur, 1er déc 2026)
Réfs : Garden Fresh, Oúnje Ìbílè Mart, Chicken Change Rice. Il veut du « flex » : produit appétissant + infos claires.
- PHOTO RÉELLE du produit en héros (jamais une illustration dessinée seule) ; plat rond détouré avec ombre portée, qui chevauche la bande de couleur.
- Bande verticale de couleur au centre (colonne) derrière logo + nom : structure immédiate.
- Ruban incliné (orange) au-dessus du nom pour le qualificatif (« LAVÉ · PRÊT À CUISINER »).
- Nom du produit ÉNORME, contraste fort : lettre claire + contour foncé + ombre (lisible sur bande ET sur fond).
- Pastilles d'atouts empilées avec coche, couleurs alternées (vert / orange) : 3 maximum, uniquement des faits vrais.
- Gros badge rond pour le poids net, posé sur la vague du bas.
- Fond texturé photo (flou + voile clair) au lieu d'un aplat vide.
- Vague / swoosh en bas avec filets de couleur (orange + anis) ; bas foncé = producteur, téléphone, DLC/lot.
- Onglet logo en haut + 2 cadres fins d'info (producteur / conservation) = gamme réutilisable.
À NE PAS reprendre : « 100 % Organic / Bio » sans certification, drapeaux-slogans, pictos recyclage sans objet, lettres 3D dégradées kitsch (trop bas de gamme pour une épicerie fine), infos inventées (téléphone, poids).

- Mode AFFICHE (« pousse l'euphorie au max », réfs El Rhema, Gesundes Kitchen, 1er déc) — méthodes de conception :
  1. Produit héros : plat ENTIER détouré en rond (clip cercle), fond blanc sous le plat, liseré lumineux + ombre portée floue.
  2. Lumière : dégradé radial clair derrière le plat, rayons fins (opacité 5 %), halo, étincelles à 4 branches avec lueur (feGaussianBlur + feMerge).
  3. Titre 3D courbé : textPath sur un arc + extrusion (copies décalées 1 px en vert très foncé) + remplissage dégradé crème→doré + ombre portée.
  4. Profondeur : éléments flottants (feuilles de la marque) — floutés derrière (b7), nets devant ; tailles variées.
  5. Texture : motif ton sur ton à 5 % (feuille du logo), jamais un aplat vide.
  6. Hiérarchie : logo petit en haut, nom énorme, ruban qualificatif qui chevauche le plat, badge rond en coin (rotation 12°), textes réglementaires en VERTICAL sur les bords, bande basse sombre + bouton « COMMANDEZ » + WhatsApp.
  7. Pas de date de péremption quand il ne la veut pas ; chaque badge dit une chose différente (pas de doublon ruban/badge).


- MODÈLE IDÉAL d'étiquette (le créateur : « modèle idéal, propre, bien pro ») = El Rhema Foods (Beans Flour) : fond BLANC/clair, logo GRAND centré en haut, forme verte organique irrégulière en DÉGRADÉ + reflet + liseré décalé de couleur, nom énorme en sans-serif extra-gras italique blanc avec ombre, qualificatif en capitales espacées au-dessus, rangée de 3 photos dans des cadres arrondis inclinés (liseré couleur + blanc), vague verte en bas avec les infos, texte réglementaire en vertical sur le bord.
- REFUSÉ (v7 affiche) : fond très sombre, trop différent du modèle. Étiquette de 5–8 cm → tester à taille réelle (planche 8/6/5 cm) ; texte ≥ 26–30 unités sur 1000 ; 2 infos max en gros ; laisser du blanc.

## 4. Points juridiques à toujours vérifier
- « Bio » sur un emballage UE = produits certifiés seulement (règlement UE 2018/848). Produits naturels non certifiés → retirer le mot.
- Pas d'imitation d'un label officiel (AOP/IGP) dans un sceau.
- Nom de marque : vérifier la disponibilité (INPI / OAPI) avant impression.
- Ressemblance avec une autre marque du même secteur (ex. une marque concurrente, ndolé aussi) : le signaler.

## 5. Outils
- Moteur de courbes : `tools/vecto.py` (voir SKILL.md).
- Rendu : `chrome.exe --headless=new --screenshot=... --window-size=W,H --virtual-time-budget=7000 file:///...`.

## 6. Goûts de la cliente la cliente — reçus le 1er déc 2026
- « Une seule couleur, c'est mort pour elle » : JAMAIS de version monochrome dans ce qu'on lui montre ou lui remet. Toujours multicolore (feuille anis | orange), sur tous les fonds (crème, forêt, orange, anis) avec substitution quand une couleur = le fond.
- Le mono existe seulement pour l'imprimeur (gravure, tampon) dans `final\technique-une-couleur\`, jamais présenté.
- Elle aime : le A-feuille (élégant) + les couleurs vives et variées de la palette Huile de palme (#0F3D2E, #F8F1E5, #F28C28, #A7C957).
