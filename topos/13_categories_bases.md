# Catégories : bases

**Parcours :** topos de Grothendieck
**Niveau :** Bac+3
**Position :** 13/22

> Objets, morphismes, composition, identité, foncteurs, catégories opposées.

## Objectifs

- Comprendre la notion **Catégories : bases** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\mathcal C$ désigne une catégorie.
- $\mathrm{Ob}(\mathcal C)$ est la collection des **objets** de $\mathcal C$. Selon la catégorie, ces objets peuvent être des ensembles, des groupes, des espaces topologiques, etc.
- $X$ et $Y$ désignent deux objets de $\mathcal C$.
- $\mathrm{Hom}_{\mathcal C}(X,Y)$ est la collection des **morphismes** de $X$ vers $Y$. Le préfixe « Hom » vient de « homomorphisme ».
- Si $f:X\to Y$ et $g:Y\to Z$, alors $g\circ f:X\to Z$ est leur composée. Elle se lit de droite à gauche : on applique d’abord $f$, puis $g$.
- Chaque objet $X$ possède un morphisme identité $1_X:X\to X$, et la composition doit être associative.

## Sens de la notion

**Idée centrale — Catégories : bases.** Objets, morphismes, composition, identité, foncteurs, catégories opposées.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Schéma conceptuel

<!-- mermaid:composition-morphismes -->
```mermaid
flowchart LR
    X["Objet X"] -->|f| Y["Objet Y"]
    Y -->|g| Z["Objet Z"]
    X -.->|"g o f"| Z
```

*La composition suit les flèches compatibles et se lit de droite à gauche.*

## Cours détaillé

La notion **Catégories : bases** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\mathrm{Ob}(\mathcal C)
$$
$$
\mathrm{Hom}_{\mathcal C}(X,Y)
$$
$$
g\circ f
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

Dans la catégorie $\mathbf{Set}$, prenons $f:\mathbb N\to\mathbb N$, $f(n)=n+1$, et $g:\mathbb N\to\mathbb N$, $g(n)=2n$. Alors

$$
(g\circ f)(n)=2(n+1)=2n+2.
$$

L’identité $1_{\mathbb N}$ vérifie $f\circ1_{\mathbb N}=f=1_{\mathbb N}\circ f$.

<!-- voix-historique:grothendieck-enfant-batisseur -->
## Voix historique — Alexandre Grothendieck

**Texte :** *Récoltes et Semailles* (1986)

> « L’enfant et le bâtisseur. »

*Très bref intitulé caractéristique du texte original.*

### La question simple

Peut-on comprendre un domaine en retrouvant la curiosité qui demande d’abord ce que sont les objets et comment ils se relient ?

### Le raisonnement, étape par étape

1. L’enfant accepte de reprendre les questions élémentaires que les spécialistes jugent déjà réglées.
2. Le bâtisseur ne résout pas seulement un problème isolé : il crée un langage où de nombreux problèmes trouvent leur place.
3. Les catégories commencent précisément par les questions les plus simples : quels sont les objets, les flèches et leurs compositions ?

### Ce qu’il faut retenir

La simplicité enfantine n’est pas l’absence de rigueur. Elle consiste à ne pas masquer une incompréhension derrière des mots techniques.

**Source :** [Récoltes et Semailles, présentation éditoriale](https://www.gallimard.fr/catalogue/recoltes-et-semailles/9782072955520)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\mathrm{Ob}(\mathcal C)$ et $\mathrm{Hom}_{\mathcal C}(X,Y)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Catégories : bases**.
2. Application structurée : à partir de $\mathrm{Ob}(\mathcal C)$ et $\mathrm{Hom}_{\mathcal C}(X,Y)$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Catégories : bases**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $\mathrm{Ob}(\mathcal C)$ et $\mathrm{Hom}_{\mathcal C}(X,Y)$ traduit bien la structure mathématique ou physique étudiée dans **Catégories : bases**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Catégories : bases** avant de passer à la notion suivante du parcours **topos de Grothendieck**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\mathrm{Ob}(\mathcal C)$ et $\mathrm{Hom}_{\mathcal C}(X,Y)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Catégories : bases** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Catégories : bases**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Catégories : bases**.
5. La notion **Catégories : bases** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **topos de Grothendieck**.

## Ressources associées

- Cours textuel : [Introduction à la théorie des catégories](https://lipn.univ-paris13.fr/~mazza/teaching/IntroCat.pdf)
- Vidéo explicative : [Introduction aux catégories](https://www.youtube.com/watch?v=9WX9TqBFC8k)

[Retour au sommaire](README.md)
