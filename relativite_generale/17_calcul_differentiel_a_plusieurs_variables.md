# Calcul différentiel à plusieurs variables

**Parcours :** relativité générale
**Niveau :** Bac+3
**Position :** 17/30

> Dérivées partielles, gradient, divergence, rotationnel, changement de coordonnées. Indispensable pour les champs et les coordonnées curvilignes.

## Objectifs

- Comprendre la notion **Calcul différentiel à plusieurs variables** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $df=\sum_i\frac{\partial f}{\partial x^i}dx^i$
- $\nabla f$
- $\mathrm{div}\,\vec F=\nabla\cdot\vec F$

$f$ est une fonction des coordonnées $x^i$, $df$ sa différentielle et $\partial f/\partial x^i$ sa dérivée partielle. $\sum_i$ additionne les contributions de chaque coordonnée. $\nabla f$ est le gradient. $\vec F$ est un champ vectoriel, $\mathrm{div}\,\vec F$ sa divergence et $\cdot$ un produit scalaire.

## Sens de la notion

**Idée centrale — Calcul différentiel à plusieurs variables.** Dérivées partielles, gradient, divergence, rotationnel, changement de coordonnées. Indispensable pour les champs et les coordonnées curvilignes.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Calcul différentiel à plusieurs variables** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
df=\sum_i\frac{\partial f}{\partial x^i}dx^i
$$
$$
\nabla f
$$
$$
\mathrm{div}\,\vec F=\nabla\cdot\vec F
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

Pour $f(x,y)=x^2+3y$, $df=2x\,dx+3\,dy$ et $\nabla f=(2x,3)$. Au point $(1,0)$, le gradient $(2,3)$ indique la direction de croissance la plus rapide.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $df=\sum_i\frac{\partial f}{\partial x^i}dx^i$ et $\nabla f$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Calcul différentiel à plusieurs variables**.
2. Application structurée : à partir de $df=\sum_i\frac{\partial f}{\partial x^i}dx^i$ et $\nabla f$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Calcul différentiel à plusieurs variables**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $df=\sum_i\frac{\partial f}{\partial x^i}dx^i$ et $\nabla f$ traduit bien la structure mathématique ou physique étudiée dans **Calcul différentiel à plusieurs variables**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Calcul différentiel à plusieurs variables** avant de passer à la notion suivante du parcours **relativité générale**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $df=\sum_i\frac{\partial f}{\partial x^i}dx^i$ et $\nabla f$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Calcul différentiel à plusieurs variables** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Calcul différentiel à plusieurs variables**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Calcul différentiel à plusieurs variables**.
5. La notion **Calcul différentiel à plusieurs variables** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **relativité générale**.

## Ressources associées

- Cours textuel : [Exo7 — Calcul différentiel](https://exo7.emath.fr/cours/livre-analyse-2.pdf)
- Vidéo explicative : [Exo7 — Calcul différentiel](https://www.youtube.com/@Exo7Math/search?query=calcul%20diff%C3%A9rentiel)

[Retour au sommaire](README.md)
