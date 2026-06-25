# Ondes gravitationnelles

**Parcours :** relativité générale
**Niveau :** Master 2 / recherche
**Position :** 28/30

> Perturbations de la métrique, propagation, polarisation, détection par interférométrie.

## Objectifs

- Comprendre la notion **Ondes gravitationnelles** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$
- $\Box h_{\mu\nu}=0$
- $h_+,h_\times$

$g_{\mu\nu}$ est la métrique totale, $\eta_{\mu\nu}$ la métrique plate et $h_{\mu\nu}$ une petite perturbation représentant l’onde. $\Box$ est l’opérateur d’onde, ou d’Alembertien. $h_+$ et $h_\times$ sont les amplitudes des deux polarisations, nommées « plus » et « croix ».

## Sens de la notion

**Idée centrale — Ondes gravitationnelles.** Perturbations de la métrique, propagation, polarisation, détection par interférométrie.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Ondes gravitationnelles** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}
$$
$$
\Box h_{\mu\nu}=0
$$
$$
h_+,h_\times
$$

Ces relations doivent être lues avec leurs hypothèses : linéarité éventuelle, régularité des fonctions, référentiel choisi, approximation non relativiste, espace de Hilbert fixé, topologie donnée ou catégorie sous-jacente.

### 3. Méthode de calcul

Une méthode fiable consiste à procéder ainsi :

1. Nommer les objets et leurs domaines.
2. Écrire les hypothèses avant les calculs.
3. Choisir une notation cohérente avec le niveau du problème.
4. Appliquer les définitions avant les formules mémorisées.
5. Vérifier la dimension, le type de l’objet obtenu ou l’invariance attendue.

Cette méthode évite les erreurs fréquentes : confondre une grandeur et sa valeur numérique, oublier une condition aux limites, appliquer une formule hors de son approximation, ou identifier deux objets seulement parce qu’ils ont une notation proche.

### 4. Interprétation

Dans le parcours **relativité générale**, cette notion sert de marche intermédiaire. Elle doit être comprise à deux niveaux : le niveau opératoire, où l’on calcule correctement, et le niveau conceptuel, où l’on sait ce que le calcul affirme sur l’objet étudié. Les deux niveaux sont indispensables pour lire les cours avancés.

## Exemple guidé

<!-- schema:experiences/ligo.png -->
![Interféromètre LIGO](../assets/schemas/experiences/ligo.png)

*Les deux bras perpendiculaires comparent des distances optiques. Une onde gravitationnelle allonge très légèrement un bras pendant qu’elle contracte l’autre.*

<!-- schema:physique/polarisations_gravitationnelles.png -->
![Effet des polarisations gravitationnelles](../assets/schemas/physique/polarisations_gravitationnelles.png)

*Une onde gravitationnelle déforme alternativement un anneau de particules. Les polarisations plus et croix diffèrent par une rotation de 45°.*

<!-- graphique:relativite_generale/onde_gravitationnelle.png -->
![Deux polarisations d’une onde gravitationnelle](../assets/cours/relativite_generale/onde_gravitationnelle.png)

*Les deux polarisations sont déphasées. Courbes : bleu — h+; rouge — h×.*

Une polarisation $h_+$ étire alternativement un anneau de particules horizontalement puis verticalement ; $h_\times$ produit le même effet après une rotation de $45^\circ$. Le nombre $h$ est une déformation relative, typiquement extrêmement petite.

<!-- experience:ligo-gw150914 -->
## Expérience clé — Première détection directe d’une onde gravitationnelle

![Schéma — Première détection directe d’une onde gravitationnelle](../assets/schemas/experiences/ligo.png)

| Élément | Description |
|---|---|
| **Expérimentateurs** | collaborations LIGO Scientific et Virgo |
| **Date et lieu** | 14 septembre 2015, détecteurs de Livingston en Louisiane et Hanford dans l’État de Washington |
| **Question testée** | Les ondulations de l’espace-temps prédites par Einstein peuvent-elles être détectées directement et utilisées pour observer des objets invisibles ? |
| **Dispositif** | Deux interféromètres en L de 4 km mesurent une variation relative de longueur extrêmement faible et recherchent un même signal avec le décalage temporel attendu. |
| **Résultat obtenu** | Le signal GW150914, un « chirp » d’environ 0,2 s, correspond à la fusion de deux trous noirs d’environ 36 et 29 masses solaires. |
| **Portée scientifique** | La première observation directe confirme les ondes gravitationnelles et ouvre l’astronomie gravitationnelle. |

### Questions et problèmes soulevés

- Quelle population de trous noirs et d’étoiles à neutrons existe dans l’Univers ?
- Les signaux observés révèlent-ils des écarts à la relativité générale en champ fort ?

**Sources :** [Article de découverte GW150914](https://doi.org/10.1103/PhysRevLett.116.061102)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$ et $\Box h_{\mu\nu}=0$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Ondes gravitationnelles**.
2. Application avancée : utiliser $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$ et $\Box h_{\mu\nu}=0$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Ondes gravitationnelles**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Ondes gravitationnelles**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Ondes gravitationnelles** réutilise les notions antérieures du parcours **relativité générale** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}$ et $\Box h_{\mu\nu}=0$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Ondes gravitationnelles** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Ondes gravitationnelles**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Ondes gravitationnelles**.
5. La notion **Ondes gravitationnelles** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [IAP — Introduction à la relativité générale](https://www2.iap.fr/users/blanchet/images/coursRG.pdf)
- Vidéo explicative : [CNRS / LIGO / Virgo — Ondes gravitationnelles](https://www.youtube.com/results?search_query=ondes+gravitationnelles+LIGO+Virgo+cours)

[Retour au sommaire](README.md)
