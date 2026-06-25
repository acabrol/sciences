# Oscillateur harmonique quantique

**Parcours :** mécanique quantique
**Niveau :** Bac+3
**Position :** 25/36

> Système modèle fondamental : quantification de l’énergie, opérateurs création/annihilation, états propres.

## Objectifs

- Comprendre la notion **Oscillateur harmonique quantique** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $H=\frac{p^2}{2m}+\frac12m\omega^2x^2$
- $E_n=\hbar\omega(n+\frac12)$
- $[a,a^\dagger]=1$

$H$ est l’hamiltonien, $p$ l’impulsion, $m$ la masse, $\omega$ la pulsation et $x$ la position. $E_n$ est l’énergie du niveau entier $n$. $a$ et $a^\dagger$ sont les opérateurs d’annihilation et de création. $[a,a^\dagger]=aa^\dagger-a^\dagger a$ est leur commutateur.

## Sens de la notion

**Idée centrale — Oscillateur harmonique quantique.** Système modèle fondamental : quantification de l’énergie, opérateurs création/annihilation, états propres.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Oscillateur harmonique quantique** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
H=\frac{p^2}{2m}+\frac12m\omega^2x^2
$$
$$
E_n=\hbar\omega(n+\frac12)
$$
$$
[a,a^\dagger]=1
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

<!-- graphique:mecanique_quantique/niveaux_oscillateur.png -->
![Potentiel et niveaux de l’oscillateur](../assets/cours/mecanique_quantique/niveaux_oscillateur.png)

*Les niveaux d’énergie sont régulièrement espacés. Courbes : bleu — V=x²/2.*

Pour $n=0$, $E_0=\hbar\omega/2$ : l’oscillateur possède une énergie de point zéro. L’opérateur $a^\dagger$ transforme $|n\rangle$ en un état proportionnel à $|n+1\rangle$ et ajoute un quantum $\hbar\omega$.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $H=\frac{p^2}{2m}+\frac12m\omega^2x^2$ et $E_n=\hbar\omega(n+\frac12)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Oscillateur harmonique quantique**.
2. Application structurée : à partir de $H=\frac{p^2}{2m}+\frac12m\omega^2x^2$ et $E_n=\hbar\omega(n+\frac12)$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Oscillateur harmonique quantique**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $H=\frac{p^2}{2m}+\frac12m\omega^2x^2$ et $E_n=\hbar\omega(n+\frac12)$ traduit bien la structure mathématique ou physique étudiée dans **Oscillateur harmonique quantique**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Oscillateur harmonique quantique** avant de passer à la notion suivante du parcours **mécanique quantique**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $H=\frac{p^2}{2m}+\frac12m\omega^2x^2$ et $E_n=\hbar\omega(n+\frac12)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Oscillateur harmonique quantique** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Oscillateur harmonique quantique**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Oscillateur harmonique quantique**.
5. La notion **Oscillateur harmonique quantique** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **mécanique quantique**.

## Ressources associées

- Cours textuel : [LPTHE — Mécanique Quantique 4P001](https://www.lpthe.jussieu.fr/~teber/Teaching/poly.pdf)
- Vidéo explicative : [MIT OCW — Harmonic oscillator](https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/video_galleries/video-lectures/)

[Retour au sommaire](README.md)
