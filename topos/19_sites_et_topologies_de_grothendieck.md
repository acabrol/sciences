# Sites et topologies de Grothendieck

**Parcours :** topos de Grothendieck
**Niveau :** Master 2
**Position :** 19/22

> Généraliser les ouverts d’un espace topologique à une catégorie munie de recouvrements.

## Objectifs

- Comprendre la notion **Sites et topologies de Grothendieck** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\mathcal C$ désigne une catégorie et $J$ une topologie de Grothendieck sur cette catégorie. Le couple $(\mathcal C,J)$ est appelé un **site**.
- $U$ et les $U_i$ sont des objets de $\mathcal C$ ; $I$ est un ensemble d’indices servant à numéroter la famille.
- $\{U_i\to U\}_{i\in I}$ désigne une famille de morphismes ayant tous pour cible $U$.
- $J(U)$ désigne les familles couvrantes ou, selon la définition choisie, les cribles couvrants de l’objet $U$.
- L’écriture $\{U_i\to U\}_{i\in I}\in J(U)$ signifie que cette famille est reconnue comme un recouvrement de $U$ par la topologie $J$.
- $\mathbf{Sh}(\mathcal C,J)$ est la catégorie des faisceaux sur le site $(\mathcal C,J)$. $\mathbf{Sh}$ abrège le mot anglais *sheaves*, « faisceaux ».

## Sens de la notion

**Idée centrale — Sites et topologies de Grothendieck.** Généraliser les ouverts d’un espace topologique à une catégorie munie de recouvrements.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Schéma conceptuel

<!-- mermaid:site-vers-faisceaux -->
```mermaid
flowchart LR
    C["Categorie C"] --> J["Topologie J"]
    J --> R["Familles couvrantes"]
    R --> S["Condition de recollement"]
    S --> SH["Categorie des faisceaux Sh(C,J)"]
```

*Une topologie de Grothendieck choisit les familles couvrantes utilisées pour définir les faisceaux.*

## Cours détaillé

La notion **Sites et topologies de Grothendieck** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
(\mathcal C,J)
$$
$$
\{U_i\to U\}_{i\in I}\in J(U)
$$
$$
\mathbf{Sh}(\mathcal C,J)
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

Dans le parcours **topos de Grothendieck**, cette notion sert de marche intermédiaire. Elle doit être comprise à deux niveaux : le niveau opératoire, où l’on calcule correctement, et le niveau conceptuel, où l’on sait ce que le calcul affirme sur l’objet étudié. Les deux niveaux sont indispensables pour lire les cours avancés.

## Exemple guidé

Pour un espace topologique $X$, prenons comme objets ses ouverts et comme morphismes les inclusions. Une famille $\{U_i\to U\}$ est couvrante lorsque $\bigcup_iU_i=U$. Cette construction transforme la notion ordinaire de recouvrement ouvert en topologie de Grothendieck.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $(\mathcal C,J)$ et $\{U_i\to U\}_{i\in I}\in J(U)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Sites et topologies de Grothendieck**.
2. Application avancée : utiliser $(\mathcal C,J)$ et $\{U_i\to U\}_{i\in I}\in J(U)$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Sites et topologies de Grothendieck**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Sites et topologies de Grothendieck**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Sites et topologies de Grothendieck** réutilise les notions antérieures du parcours **topos de Grothendieck** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $(\mathcal C,J)$ et $\{U_i\to U\}_{i\in I}\in J(U)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Sites et topologies de Grothendieck** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Sites et topologies de Grothendieck**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Sites et topologies de Grothendieck**.
5. La notion **Sites et topologies de Grothendieck** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [Stacks Project, Sites and Sheaves](https://stacks.math.columbia.edu/download/sites.pdf)
- Vidéo explicative : [Grothendieck topology / sheaves, introduction](https://en.wikipedia.org/wiki/Grothendieck_topology)

[Retour au sommaire](README.md)
