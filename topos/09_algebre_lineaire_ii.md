# Algèbre linéaire II

**Parcours :** topos de Grothendieck
**Niveau :** Bac+1 / Bac+2
**Position :** 9/22

> Noyau, image, rang, matrices, déterminants, valeurs propres, quotients.

## Objectifs

- Comprendre la notion **Algèbre linéaire II** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $f:E\to F$ désigne une application linéaire entre les espaces vectoriels $E$ et $F$.
- $\ker f$, lu « noyau de $f$ », est l’ensemble des vecteurs $x$ de $E$ envoyés sur le vecteur nul : $\ker f=\{x\in E:f(x)=0\}$.
- $\mathrm{Im}f$, l’image de $f$, est l’ensemble des valeurs atteintes dans $F$ : $\mathrm{Im}f=f(E)=\{f(x):x\in E\}$.
- $\dim$ signifie « dimension ».
- $\mathrm{rg}f$, le rang de $f$, est la dimension de son image : $\mathrm{rg}f=\dim(\mathrm{Im}f)$.
- $\dim E=\dim\ker f+\mathrm{rg}f$ est le théorème du rang : la dimension de l’espace de départ se partage entre les directions annulées par $f$ et les directions indépendantes produites par $f$.

## Sens de la notion

**Idée centrale — Algèbre linéaire II.** Noyau, image, rang, matrices, déterminants, valeurs propres, quotients.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Algèbre linéaire II** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\ker f=\{x:f(x)=0\}
$$
$$
\mathrm{Im}f=f(E)
$$
$$
\dim E=\dim\ker f+\mathrm{rg}f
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

Soit $f:\mathbb R^2\to\mathbb R$, $f(x,y)=x+y$. Le noyau vérifie $x+y=0$, donc

$$\ker f=\{(x,-x):x\in\mathbb R\}.$$

L’image est tout $\mathbb R$, donc le rang vaut $1$. On contrôle : $\dim\mathbb R^2=2=1+1=\dim\ker f+\mathrm{rg}f$.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\ker f=\{x:f(x)=0\}$ et $\mathrm{Im}f=f(E)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Algèbre linéaire II**.
2. Application structurée : à partir de $\ker f=\{x:f(x)=0\}$ et $\mathrm{Im}f=f(E)$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Algèbre linéaire II**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $\ker f=\{x:f(x)=0\}$ et $\mathrm{Im}f=f(E)$ traduit bien la structure mathématique ou physique étudiée dans **Algèbre linéaire II**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Algèbre linéaire II** avant de passer à la notion suivante du parcours **topos de Grothendieck**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\ker f=\{x:f(x)=0\}$ et $\mathrm{Im}f=f(E)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Algèbre linéaire II** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Algèbre linéaire II**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Algèbre linéaire II**.
5. La notion **Algèbre linéaire II** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **topos de Grothendieck**.

## Ressources associées

- Cours textuel : [Paris-Saclay, algèbre linéaire](https://www.imo.universite-paris-saclay.fr/~anne.moreau/MA202-cours.pdf)
- Vidéo explicative : [Algèbre linéaire, applications linéaires](https://www.youtube.com/watch?v=I7T4JzjyVsE)

[Retour au sommaire](README.md)
