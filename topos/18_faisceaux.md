# Faisceaux

**Parcours :** topos de Grothendieck
**Niveau :** Master 1 / Master 2
**Position :** 18/22

> Préfaisceaux, restrictions, recollement local, faisceaux d’ensembles, groupes, anneaux, modules.

## Objectifs

- Comprendre la notion **Faisceaux** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $X$ désigne un espace topologique, et $U$, $V$, $U_i$ des ouverts de $X$.
- $\mathcal F$ désigne un préfaisceau ou un faisceau. $\mathcal F(U)$ est l’ensemble, le groupe ou l’anneau des **sections** définies sur l’ouvert $U$.
- Si $V\subset U$, alors $\rho^U_V:\mathcal F(U)\to\mathcal F(V)$ est l’application de restriction : elle restreint une section définie sur $U$ au plus petit ouvert $V$.
- $\prod_i\mathcal F(U_i)$ est le produit de toutes les collections de sections locales, une section pour chaque $U_i$.
- $U_i\cap U_j$ est l’intersection de deux ouverts. Les deux flèches $\rightrightarrows$ comparent les restrictions d’une section sur $U_i$ et sur $U_j$ à leur intersection.
- La suite $\mathcal F(U)\to\prod_i\mathcal F(U_i)\rightrightarrows\prod_{i,j}\mathcal F(U_i\cap U_j)$ exprime la condition de faisceau : des sections locales qui coïncident sur tous les recouvrements se recollent en une unique section sur $U$.

## Sens de la notion

**Idée centrale — Faisceaux.** Préfaisceaux, restrictions, recollement local, faisceaux d’ensembles, groupes, anneaux, modules.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Schéma conceptuel

<!-- mermaid:recollement-faisceaux -->
```mermaid
flowchart TD
    U1["Section sur U1"] --> C["Accord sur U1 inter U2"]
    U2["Section sur U2"] --> C
    C --> G["Section globale sur U1 union U2"]
```

*Des sections locales compatibles se recollent en une section globale unique.*

## Cours détaillé

La notion **Faisceaux** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\mathcal F(U)
$$
$$
\rho^U_V:\mathcal F(U)\to\mathcal F(V)
$$
$$
\mathcal F(U)\to\prod_i\mathcal F(U_i)\rightrightarrows\prod_{i,j}\mathcal F(U_i\cap U_j)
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

Prenons $U=(-1,1)$ recouvert par $U_1=(-1,0{,}5)$ et $U_2=(-0{,}5,1)$. Si deux fonctions continues $f_1$ sur $U_1$ et $f_2$ sur $U_2$ prennent les mêmes valeurs sur $U_1\cap U_2$, elles se recollent en une unique fonction continue $f$ sur $U$.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\mathcal F(U)$ et $\rho^U_V:\mathcal F(U)\to\mathcal F(V)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Faisceaux**.
2. Application avancée : utiliser $\mathcal F(U)$ et $\rho^U_V:\mathcal F(U)\to\mathcal F(V)$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Faisceaux**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Faisceaux**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Faisceaux** réutilise les notions antérieures du parcours **topos de Grothendieck** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\mathcal F(U)$ et $\rho^U_V:\mathcal F(U)\to\mathcal F(V)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Faisceaux** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Faisceaux**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Faisceaux**.
5. La notion **Faisceaux** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [Joël Merker, Faisceaux](https://www.imo.universite-paris-saclay.fr/~joel.merker/Enseignement/Geometrie-complexe/faisceaux.pdf)
- Vidéo explicative : [Théorie des faisceaux et cohomologie](https://www.youtube.com/watch?v=0IIOTK5N5oQ)

[Retour au sommaire](README.md)
