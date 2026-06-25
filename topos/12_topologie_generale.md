# Topologie générale

**Parcours :** topos de Grothendieck
**Niveau :** Bac+2 / Bac+3
**Position :** 12/22

> Ouverts, fermés, voisinages, continuité, compacité, connexité, espaces topologiques.

## Objectifs

- Comprendre la notion **Topologie générale** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $X$ désigne un ensemble de points et $\mathcal T$ une collection de parties de $X$ appelées **ouverts**. Le couple $(X,\mathcal T)$ est un espace topologique.
- $f:X\to Y$ désigne une fonction entre deux espaces topologiques.
- $U$ désigne un ouvert de l’espace d’arrivée $Y$.
- $f^{-1}(U)=\{x\in X:f(x)\in U\}$ est l’image réciproque de $U$ : l’ensemble des points de $X$ envoyés dans $U$.
- $\mathcal T_X$ désigne la topologie de $X$. La condition $f^{-1}(U)\in\mathcal T_X$ signifie que cette image réciproque est ouverte dans $X$ ; exigée pour tout ouvert $U$ de $Y$, elle définit la continuité de $f$.
- $\overline A$, lu « adhérence de $A$ », est le plus petit fermé contenant la partie $A$ ; il contient $A$ et tous ses points limites.

## Sens de la notion

**Idée centrale — Topologie générale.** Ouverts, fermés, voisinages, continuité, compacité, connexité, espaces topologiques.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Topologie générale** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
(X,\mathcal T)
$$
$$
f^{-1}(U)\in\mathcal T_X
$$
$$
\overline A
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

Pour $f:\mathbb R\to\mathbb R$, $f(x)=x^2$, considérons l’ouvert $U=(1,4)$. Son image réciproque est

$$
f^{-1}(U)=(-2,-1)\cup(1,2),
$$

qui est ouverte. Le même raisonnement vaut pour tout ouvert : cela illustre la continuité de $f$.

<!-- voix-historique:grothendieck-noix -->
## Voix historique — Alexandre Grothendieck

**Texte :** *Récoltes et Semailles* (1986)

> « La noix dans un liquide assouplissant. »

*Très bref motif original ; le texte étant déjà français, aucune traduction n’est nécessaire.*

### La question simple

Face à un problème dur, faut-il frapper plus fort ou transformer lentement le contexte qui le rend difficile ?

### Le raisonnement, étape par étape

1. La méthode brutale attaque directement la coque avec des outils de plus en plus puissants.
2. La méthode de Grothendieck laisse les définitions, exemples et analogies pénétrer le problème.
3. Quand le cadre conceptuel devient suffisamment souple, le problème peut s’ouvrir presque sans force.

### Ce qu’il faut retenir

En topologie, on ne calcule pas seulement : on choisit les notions d’ouvert, de voisinage et de continuité qui rendent visibles les propriétés recherchées.

**Source :** [Présentation de Récoltes et Semailles](https://www.gallimard.fr/catalogue/recoltes-et-semailles/9782072955520)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $(X,\mathcal T)$ et $f^{-1}(U)\in\mathcal T_X$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Topologie générale**.
2. Application structurée : à partir de $(X,\mathcal T)$ et $f^{-1}(U)\in\mathcal T_X$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Topologie générale**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $(X,\mathcal T)$ et $f^{-1}(U)\in\mathcal T_X$ traduit bien la structure mathématique ou physique étudiée dans **Topologie générale**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Topologie générale** avant de passer à la notion suivante du parcours **topos de Grothendieck**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $(X,\mathcal T)$ et $f^{-1}(U)\in\mathcal T_X$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Topologie générale** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Topologie générale**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Topologie générale**.
5. La notion **Topologie générale** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **topos de Grothendieck**.

## Ressources associées

- Cours textuel : [Grenoble, Introduction à la topologie](https://www-fourier.univ-grenoble-alpes.fr/~demailly/L3_topologie_B/topologie_nier_iftimie.pdf)
- Vidéo explicative : [Topologie générale](https://www.youtube.com/watch?v=2a1TBIX469M)

[Retour au sommaire](README.md)
