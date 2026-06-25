# Formulation covariante de l’électromagnétisme

**Parcours :** relativité restreinte
**Niveau :** Master 1
**Position :** 24/27

> Réécrire Maxwell avec tenseurs, potentiel quadrivecteur, champ électromagnétique et invariance de Lorentz.

## Objectifs

- Comprendre la notion **Formulation covariante de l’électromagnétisme** avec le formalisme nécessaire pour progresser vers relativité restreinte.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $A^\mu=(\phi/c,\vec A)$
- $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$
- $\partial_\mu F^{\mu\nu}=\mu_0J^\nu$

$A^\mu$ est le quadripotentiel formé du potentiel électrique $\phi$ et du potentiel vecteur $\vec A$. $F_{\mu\nu}$ est le tenseur électromagnétique et $\partial_\mu$ une dérivée partielle par rapport à la coordonnée $x^\mu$. $J^\nu$ est le quadrivecteur courant, $\mu_0$ la perméabilité du vide et les indices répétés sont sommés.

## Sens de la notion

**Idée centrale — Formulation covariante de l’électromagnétisme.** Réécrire Maxwell avec tenseurs, potentiel quadrivecteur, champ électromagnétique et invariance de Lorentz.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Formulation covariante de l’électromagnétisme** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité restreinte. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
A^\mu=(\phi/c,\vec A)
$$
$$
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu
$$
$$
\partial_\mu F^{\mu\nu}=\mu_0J^\nu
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

Dans le parcours **relativité restreinte**, cette notion sert de marche intermédiaire. Elle doit être comprise à deux niveaux : le niveau opératoire, où l’on calcule correctement, et le niveau conceptuel, où l’on sait ce que le calcul affirme sur l’objet étudié. Les deux niveaux sont indispensables pour lire les cours avancés.

## Exemple guidé

<!-- schema:physique/champs_electromagnetiques.png -->
![Orientation des champs d’une onde électromagnétique](../assets/schemas/physique/champs_electromagnetiques.png)

*Le champ électrique E, le champ magnétique B et la direction de propagation sont mutuellement perpendiculaires.*

Pour un potentiel électrostatique $\phi(\vec x)$ indépendant du temps et $\vec A=0$, le champ électrique est $\vec E=-\nabla\phi$ et le champ magnétique est nul. Ces composantes sont regroupées dans un seul tenseur $F_{\mu\nu}$.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $A^\mu=(\phi/c,\vec A)$ et $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Formulation covariante de l’électromagnétisme**.
2. Application avancée : utiliser $A^\mu=(\phi/c,\vec A)$ et $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Formulation covariante de l’électromagnétisme**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Formulation covariante de l’électromagnétisme**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Formulation covariante de l’électromagnétisme** réutilise les notions antérieures du parcours **relativité restreinte** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $A^\mu=(\phi/c,\vec A)$ et $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Formulation covariante de l’électromagnétisme** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Formulation covariante de l’électromagnétisme**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Formulation covariante de l’électromagnétisme**.
5. La notion **Formulation covariante de l’électromagnétisme** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [Feynman Lectures — Relativité et électromagnétisme](https://www.feynmanlectures.caltech.edu/II_13.html)
- Vidéo explicative : [Cours vidéo — Relativité restreinte et électromagnétisme](https://www.youtube.com/results?search_query=relativit%C3%A9+restreinte+%C3%A9lectromagn%C3%A9tisme+tenseur)

[Retour au sommaire](README.md)
