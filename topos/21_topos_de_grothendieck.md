# Topos de Grothendieck

**Parcours :** topos de Grothendieck
**Niveau :** Master 2 / recherche
**Position :** 21/22

> Catégories de faisceaux sur un site : $\mathbf{Sh}(C,J)$, morphismes géométriques, points, logique interne.

## Objectifs

- Comprendre la notion **Topos de Grothendieck** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\mathcal C$ désigne une catégorie et $J$ une topologie de Grothendieck ; le couple $(\mathcal C,J)$ est un site.
- $\mathbf{Sh}(\mathcal C,J)$ est la catégorie des faisceaux sur ce site. Une catégorie équivalente à une telle catégorie de faisceaux est appelée un **topos de Grothendieck**.
- $f$ désigne un morphisme géométrique entre deux topos.
- $f^*$ est le foncteur d’image inverse et $f_*$ le foncteur d’image directe. L’étoile en haut et l’étoile en bas font partie de leur nom et indiquent leur sens d’action.
- $f^*\dashv f_*$ signifie que $f^*$ est adjoint à gauche de $f_*$. Cela fournit une bijection naturelle entre certains ensembles de morphismes.
- $X$ est un objet du topos. $\mathrm{Sub}(X)$ désigne la collection de ses sous-objets, à isomorphisme près.
- $\Omega$ est l’objet classifiant des sous-objets et $\mathrm{Hom}(X,\Omega)$ la collection des morphismes de $X$ vers $\Omega$.
- $\mathrm{Sub}(X)\simeq\mathrm{Hom}(X,\Omega)$ signifie que chaque sous-objet de $X$ correspond naturellement à un morphisme caractéristique $X\to\Omega$.

## Sens de la notion

**Idée centrale — Topos de Grothendieck.** Catégories de faisceaux sur un site : $\mathbf{Sh}(C,J)$, morphismes géométriques, points, logique interne.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Schéma conceptuel

<!-- mermaid:construction-topos -->
```mermaid
flowchart LR
    SITE["Site (C,J)"] --> PREF["Prefaisceaux"]
    PREF -->|condition de faisceau| SH["Faisceaux Sh(C,J)"]
    SH --> TOPOS["Topos de Grothendieck"]
```

*Un site fournit une présentation d’un topos de Grothendieck comme catégorie de faisceaux.*

## Cours détaillé

La notion **Topos de Grothendieck** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\mathbf{Sh}(\mathcal C,J)
$$
$$
f^*\dashv f_*
$$
$$
\mathrm{Sub}(X)\simeq\mathrm{Hom}(X,\Omega)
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

Pour un espace topologique $X$, la catégorie $\mathbf{Sh}(X)$ des faisceaux sur ses ouverts est un topos de Grothendieck. Un ouvert $U\subset X$ définit un sous-objet du faisceau terminal ; son morphisme caractéristique vers $\Omega$ mémorise localement les ouverts sur lesquels l’inclusion dans $U$ est vraie.

<!-- voix-historique:grothendieck-mer-montante -->
## Voix historique — Alexandre Grothendieck

**Texte :** *Métaphore de la « mer montante » dans Récoltes et Semailles* (1986)

> « La mer qui monte. »

*Très bref motif original, souvent utilisé pour décrire sa méthode.*

### La question simple

Au lieu de franchir séparément chaque récif technique, peut-on élever le niveau général de la théorie jusqu’à les recouvrir ?

### Le raisonnement, étape par étape

1. On généralise les espaces en sites.
2. On remplace les fonctions globales par des faisceaux et des règles de recollement.
3. On cherche un cadre commun où géométrie, algèbre et logique deviennent des aspects d’une même structure.

### Ce qu’il faut retenir

Un topos n’est pas seulement une solution à un exercice : c’est une élévation du langage qui rend comparables de nombreuses situations auparavant séparées.

**Source :** [Grothendieck, Récoltes et Semailles ; présentation de la métaphore](https://www.newyorker.com/magazine/2022/05/16/the-mysterious-disappearance-of-a-revolutionary-mathematician)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\mathbf{Sh}(\mathcal C,J)$ et $f^*\dashv f_*$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Topos de Grothendieck**.
2. Application avancée : utiliser $\mathbf{Sh}(\mathcal C,J)$ et $f^*\dashv f_*$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Topos de Grothendieck**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Topos de Grothendieck**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Topos de Grothendieck** réutilise les notions antérieures du parcours **topos de Grothendieck** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\mathbf{Sh}(\mathcal C,J)$ et $f^*\dashv f_*$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Topos de Grothendieck** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Topos de Grothendieck**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Topos de Grothendieck**.
5. La notion **Topos de Grothendieck** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [SGA 4, Théorie des topos et cohomologie étale](https://www.cmls.polytechnique.fr/perso/laszlo/sga4/SGA4-1/sga41.pdf)
- Vidéo explicative : [Laurent Lafforgue, topos de Grothendieck](https://www.youtube.com/watch?v=Wmhwaso_b3M)
- Vidéo complémentaire : [Théorie des topos](https://www.youtube.com/watch?v=RcpZm7-S4gI)

[Retour au sommaire](README.md)
