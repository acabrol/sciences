# Limites, colimites, Yoneda

**Parcours :** topos de Grothendieck
**Niveau :** Bac+3 / Master 1
**Position :** 14/22

> Produits, coproduits, pullbacks, pushouts, foncteurs représentables, lemme de Yoneda.

## Objectifs

- Comprendre la notion **Limites, colimites, Yoneda** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\mathcal C$ désigne une catégorie, $X$ un objet de $\mathcal C$ et $F$ un foncteur de $\mathcal C$ vers la catégorie des ensembles.
- $h_X$ est le foncteur représentable associé à $X$, défini par $h_X(Y)=\mathrm{Hom}_{\mathcal C}(X,Y)$ dans la convention covariante.
- $\mathrm{Nat}(h_X,F)$ est l’ensemble des transformations naturelles de $h_X$ vers $F$.
- Le symbole $\simeq$ indique ici une bijection naturelle, et non une simple égalité d’écriture.
- $\mathrm{Nat}(h_X,F)\simeq F(X)$ est le lemme de Yoneda : une transformation naturelle issue de $h_X$ est entièrement déterminée par un élément de $F(X)$.
- $D$ désigne un diagramme, c’est-à-dire un ensemble organisé d’objets et de morphismes.
- $\varprojlim D$ est la **limite** de $D$ et $\varinjlim D$ sa **colimite**. Elles regroupent respectivement les cônes compatibles vers le diagramme et depuis le diagramme.

## Sens de la notion

**Idée centrale — Limites, colimites, Yoneda.** Produits, coproduits, pullbacks, pushouts, foncteurs représentables, lemme de Yoneda.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Limites, colimites, Yoneda** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\mathrm{Nat}(h_X,F)\simeq F(X)
$$
$$
\varprojlim D
$$
$$
\varinjlim D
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

Dans $\mathbf{Set}$, la limite du diagramme $A\xrightarrow{f}C\xleftarrow{g}B$ est le produit fibré

$$
A\times_C B=\{(a,b):f(a)=g(b)\}.
$$

Par exemple, si $f(a)$ et $g(b)$ donnent la parité, le produit fibré contient les couples ayant la même parité. Une limite encode donc une condition de compatibilité.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\mathrm{Nat}(h_X,F)\simeq F(X)$ et $\varprojlim D$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Limites, colimites, Yoneda**.
2. Application avancée : utiliser $\mathrm{Nat}(h_X,F)\simeq F(X)$ et $\varprojlim D$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Limites, colimites, Yoneda**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Limites, colimites, Yoneda**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Limites, colimites, Yoneda** réutilise les notions antérieures du parcours **topos de Grothendieck** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\mathrm{Nat}(h_X,F)\simeq F(X)$ et $\varprojlim D$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Limites, colimites, Yoneda** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Limites, colimites, Yoneda**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Limites, colimites, Yoneda**.
5. La notion **Limites, colimites, Yoneda** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [Antoine Ducros, Introduction aux catégories](https://webusers.imj-prg.fr/~antoine.ducros/Categories-M1.pdf)
- Vidéo explicative : [Category Theory for Beginners, introduction](https://www.youtube.com/watch?v=US4Zr1WKD-8)

[Retour au sommaire](README.md)
