# Moment cinétique quantique

**Parcours :** mécanique quantique
**Niveau :** Bac+3 / Master 1
**Position :** 26/36

> Opérateurs $L_x,L_y,L_z$, commutateurs, valeurs propres, harmoniques sphériques.

## Objectifs

- Comprendre la notion **Moment cinétique quantique** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $[L_i,L_j]=i\hbar\varepsilon_{ijk}L_k$
- $L^2|l,m\rangle=\hbar^2l(l+1)|l,m\rangle$
- $L_z|l,m\rangle=\hbar m|l,m\rangle$

$L_i$ sont les composantes du moment cinétique et $[L_i,L_j]=L_iL_j-L_jL_i$ leur commutateur. $\varepsilon_{ijk}$ est le symbole antisymétrique de Levi-Civita. $|l,m\rangle$ est un état propre, $l$ le nombre quantique total et $m$ sa projection. $L^2$ est le carré du moment cinétique et $L_z$ sa composante selon $z$.

## Sens de la notion

**Idée centrale — Moment cinétique quantique.** Opérateurs $L_x,L_y,L_z$, commutateurs, valeurs propres, harmoniques sphériques.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Moment cinétique quantique** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
[L_i,L_j]=i\hbar\varepsilon_{ijk}L_k
$$
$$
L^2|l,m\rangle=\hbar^2l(l+1)|l,m\rangle
$$
$$
L_z|l,m\rangle=\hbar m|l,m\rangle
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

Dans le parcours **mécanique quantique**, cette notion sert de marche intermédiaire. Elle doit être comprise à deux niveaux : le niveau opératoire, où l’on calcule correctement, et le niveau conceptuel, où l’on sait ce que le calcul affirme sur l’objet étudié. Les deux niveaux sont indispensables pour lire les cours avancés.

## Exemple guidé

Pour $l=1$, $L^2$ vaut $2\hbar^2$ et $m$ peut valoir $-1,0,1$. Une mesure de $L_z$ donne donc $-\hbar$, $0$ ou $\hbar$, jamais une valeur intermédiaire.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $[L_i,L_j]=i\hbar\varepsilon_{ijk}L_k$ et $L^2|l,m\rangle=\hbar^2l(l+1)|l,m\rangle$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Moment cinétique quantique**.
2. Application avancée : utiliser $[L_i,L_j]=i\hbar\varepsilon_{ijk}L_k$ et $L^2|l,m\rangle=\hbar^2l(l+1)|l,m\rangle$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Moment cinétique quantique**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Moment cinétique quantique**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Moment cinétique quantique** réutilise les notions antérieures du parcours **mécanique quantique** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $[L_i,L_j]=i\hbar\varepsilon_{ijk}L_k$ et $L^2|l,m\rangle=\hbar^2l(l+1)|l,m\rangle$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Moment cinétique quantique** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Moment cinétique quantique**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Moment cinétique quantique**.
5. La notion **Moment cinétique quantique** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [IPCMS — Mécanique Quantique L3](https://www.ipcms.fr/paul-antoine-hervieux-2/mecanique-quantique-l3/)
- Vidéo explicative : [MIT OCW — Angular momentum](https://ocw.mit.edu/courses/8-05-quantum-physics-ii-fall-2013/)

[Retour au sommaire](README.md)
