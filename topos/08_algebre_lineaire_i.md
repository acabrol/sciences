# Algèbre linéaire I

**Parcours :** topos de Grothendieck
**Niveau :** Bac+1
**Position :** 8/22

> Espaces vectoriels, sous-espaces, bases, dimension, applications linéaires.

## Objectifs

- Comprendre la notion **Algèbre linéaire I** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $E$ désigne un espace vectoriel et $e_1,\ldots,e_n$ des vecteurs de $E$.
- $\mathrm{Vect}(e_1,\ldots,e_n)$ est l’ensemble de toutes les combinaisons $\lambda_1e_1+\cdots+\lambda_ne_n$, où les $\lambda_i$ sont des nombres appelés scalaires.
- $E=\mathrm{Vect}(e_1,\ldots,e_n)$ signifie que tout vecteur de $E$ peut être construit à partir des vecteurs $e_1,\ldots,e_n$.
- $T$ désigne une application linéaire, $u$ et $v$ des vecteurs, et $\alpha,\beta$ des scalaires.
- $T(\alpha u+\beta v)=\alpha T(u)+\beta T(v)$ signifie que $T$ respecte les sommes de vecteurs et les multiplications par un scalaire.
- $\dim E=n$ signifie que la dimension de $E$ vaut $n$ : une base de $E$ contient exactement $n$ vecteurs.

## Sens de la notion

**Idée centrale — Algèbre linéaire I.** Espaces vectoriels, sous-espaces, bases, dimension, applications linéaires.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Algèbre linéaire I** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
E=\mathrm{Vect}(e_1,\dots,e_n)
$$
$$
T(\alpha u+\beta v)=\alpha T(u)+\beta T(v)
$$
$$
\dim E=n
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

Dans $\mathbb R^2$, $e_1=(1,0)$ et $e_2=(0,1)$ forment une base, car $(a,b)=ae_1+be_2$. Pour $T(x,y)=(2x,2y)$ :

$$
T(\alpha u+\beta v)=2(\alpha u+\beta v)
=\alpha T(u)+\beta T(v).
$$

Cette vérification montre que $T$ est linéaire.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $E=\mathrm{Vect}(e_1,\dots,e_n)$ et $T(\alpha u+\beta v)=\alpha T(u)+\beta T(v)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Algèbre linéaire I**.
2. Application structurée : à partir de $E=\mathrm{Vect}(e_1,\dots,e_n)$ et $T(\alpha u+\beta v)=\alpha T(u)+\beta T(v)$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Algèbre linéaire I**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $E=\mathrm{Vect}(e_1,\dots,e_n)$ et $T(\alpha u+\beta v)=\alpha T(u)+\beta T(v)$ traduit bien la structure mathématique ou physique étudiée dans **Algèbre linéaire I**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Algèbre linéaire I** avant de passer à la notion suivante du parcours **topos de Grothendieck**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $E=\mathrm{Vect}(e_1,\dots,e_n)$ et $T(\alpha u+\beta v)=\alpha T(u)+\beta T(v)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Algèbre linéaire I** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Algèbre linéaire I**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Algèbre linéaire I**.
5. La notion **Algèbre linéaire I** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **topos de Grothendieck**.

## Ressources associées

- Cours textuel : [Exo7, espaces vectoriels](https://exo7.emath.fr/cours/ch_ev.pdf)
- Vidéo explicative : [Algèbre linéaire, espaces vectoriels](https://www.youtube.com/watch?v=QIu4EgHlGcI)

[Retour au sommaire](README.md)
