# Postulats de la mécanique quantique

**Parcours :** mécanique quantique
**Niveau :** Bac+3
**Position :** 21/36

> États, observables, mesure, probabilités de Born, évolution unitaire. C’est l’entrée dans le formalisme.

## Objectifs

- Comprendre la notion **Postulats de la mécanique quantique** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $|\psi\rangle\in\mathcal H$
- $A=A^\dagger$
- $P(a_n)=|\langle a_n|\psi\rangle|^2$

$|\psi\rangle$ est un **ket**, c’est-à-dire le vecteur d’état, et $\mathcal H$ l’espace de Hilbert auquel il appartient. $A$ est un opérateur observable et $A^\dagger$ son adjoint. $|a_n\rangle$ est un état propre associé au résultat $a_n$ ; $\langle a_n|\psi\rangle$ est une amplitude et son module carré la probabilité $P(a_n)$.

## Sens de la notion

**Idée centrale — Postulats de la mécanique quantique.** États, observables, mesure, probabilités de Born, évolution unitaire. C’est l’entrée dans le formalisme.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Schéma conceptuel

<!-- mermaid:mesure-quantique -->
```mermaid
flowchart LR
    PSI["Etat psi"] --> AMP["Amplitudes dans la base de mesure"]
    AMP --> BORN["Modules carres"]
    BORN --> PROB["Probabilites"]
    PROB --> RESULT["Resultat de mesure"]
```

*La règle de Born transforme les amplitudes d’un état en probabilités de mesure.*

## Cours détaillé

La notion **Postulats de la mécanique quantique** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
|\psi\rangle\in\mathcal H
$$
$$
A=A^\dagger
$$
$$
P(a_n)=|\langle a_n|\psi\rangle|^2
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

<!-- schema:physique/sphere_bloch.png -->
![Représentation d’un qubit sur la sphère de Bloch](../assets/schemas/physique/sphere_bloch.png)

*Les pôles représentent les états |0⟩ et |1⟩. Un point intermédiaire représente une superposition dont l’angle détermine les probabilités de mesure.*

Pour $|\psi\rangle=(|a_1\rangle+|a_2\rangle)/\sqrt2$, les amplitudes valent $1/\sqrt2$. Une mesure de $A$ donne donc $a_1$ ou $a_2$ avec probabilité $1/2$ chacune.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $|\psi\rangle\in\mathcal H$ et $A=A^\dagger$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Postulats de la mécanique quantique**.
2. Application structurée : à partir de $|\psi\rangle\in\mathcal H$ et $A=A^\dagger$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Postulats de la mécanique quantique**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $|\psi\rangle\in\mathcal H$ et $A=A^\dagger$ traduit bien la structure mathématique ou physique étudiée dans **Postulats de la mécanique quantique**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Postulats de la mécanique quantique** avant de passer à la notion suivante du parcours **mécanique quantique**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $|\psi\rangle\in\mathcal H$ et $A=A^\dagger$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Postulats de la mécanique quantique** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Postulats de la mécanique quantique**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Postulats de la mécanique quantique**.
5. La notion **Postulats de la mécanique quantique** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **mécanique quantique**.

## Ressources associées

- Cours textuel : [LPTHE — Mécanique Quantique 4P001](https://www.lpthe.jussieu.fr/~teber/Teaching/poly.pdf)
- Vidéo explicative : [CEA — Introduction à la physique quantique](https://www.youtube.com/watch?v=uqceIB-VHUk)

[Retour au sommaire](README.md)
