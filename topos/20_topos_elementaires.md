# Topos élémentaires

**Parcours :** topos de Grothendieck
**Niveau :** Master 2
**Position :** 20/22

> Catégories ressemblant à $\mathbf{Set}$, objet classifiant des sous-objets, logique interne.

## Objectifs

- Comprendre la notion **Topos élémentaires** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\mathbf{Set}$ désigne la catégorie dont les objets sont les ensembles et les morphismes les fonctions.
- Dans un topos élémentaire, $\Omega$ (lettre grecque « oméga ») est l’**objet classifiant des sous-objets**. Dans $\mathbf{Set}$, il joue le rôle de l’ensemble des valeurs de vérité $\{\mathrm{faux},\mathrm{vrai}\}$.
- $X$ désigne un objet du topos et $A$ un sous-objet de $X$.
- $\chi_A:X\to\Omega$ est le morphisme caractéristique de $A$. Il indique, au sens de la logique interne du topos, si un élément généralisé de $X$ appartient à $A$.
- Dans $\mathbf{Set}$, $\chi_A(x)=\mathrm{vrai}$ si $x\in A$ et $\chi_A(x)=\mathrm{faux}$ sinon.
- La lettre grecque $\chi$ se lit « khi ». La flèche $\to$ indique le domaine $X$ et le codomaine $\Omega$ du morphisme.

## Sens de la notion

**Idée centrale — Topos élémentaires.** Catégories ressemblant à $\mathbf{Set}$, objet classifiant des sous-objets, logique interne.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Topos élémentaires** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\Omega
$$
$$
\chi_A:X\to\Omega
$$
$$
\mathbf{Set}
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

Dans $\mathbf{Set}$, soit $X=\{1,2,3\}$ et $A=\{2,3\}$. Le morphisme caractéristique $\chi_A:X\to\{\mathrm{faux},\mathrm{vrai}\}$ donne :

$$
\chi_A(1)=\mathrm{faux},\qquad
\chi_A(2)=\chi_A(3)=\mathrm{vrai}.
$$

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\Omega$ et $\chi_A:X\to\Omega$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Topos élémentaires**.
2. Application avancée : utiliser $\Omega$ et $\chi_A:X\to\Omega$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Topos élémentaires**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Topos élémentaires**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Topos élémentaires** réutilise les notions antérieures du parcours **topos de Grothendieck** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\Omega$ et $\chi_A:X\to\Omega$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Topos élémentaires** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Topos élémentaires**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Topos élémentaires**.
5. La notion **Topos élémentaires** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [Séminaire ENS Rennes, Théorie des topos](https://minerve.ens-rennes.fr/images/Poly_seminaire_topos.pdf)
- Vidéo explicative : [Topos Theory Essentials](https://www.youtube.com/playlist?list=PLKT6JdxOilL0KRNSQzovvBhI6dxPwpNcz)

[Retour au sommaire](README.md)
