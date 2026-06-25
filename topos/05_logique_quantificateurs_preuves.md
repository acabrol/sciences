# Logique, quantificateurs, preuves

**Parcours :** topos de Grothendieck
**Niveau :** Lycée
**Position :** 5/22

> Apprendre $\forall$, $\exists$, négation, contraposée, raisonnement par l’absurde.

## Objectifs

- Comprendre la notion **Logique, quantificateurs, preuves** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $E$ désigne un ensemble, $x$ un élément possible de cet ensemble et $P(x)$ une proposition dont la vérité dépend de $x$.
- $\forall$ se lit « pour tout ». $\forall x\in E,\ P(x)$ signifie : « pour chaque élément $x$ de $E$, la proposition $P(x)$ est vraie ».
- $\exists$ se lit « il existe ». $\exists x\in E,\ P(x)$ signifie : « il existe au moins un élément $x$ de $E$ pour lequel $P(x)$ est vraie ».
- $\in$ se lit « appartient à » et $\neg$ se lit « non ».
- $\iff$ se lit « si et seulement si ».
- $\neg(\forall x\,P(x))\iff\exists x\,\neg P(x)$ signifie que nier « tous les $x$ vérifient $P$ » revient à affirmer « il existe au moins un $x$ qui ne vérifie pas $P$ ».

## Sens de la notion

**Idée centrale — Logique, quantificateurs, preuves.** Apprendre $\forall$, $\exists$, négation, contraposée, raisonnement par l’absurde.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Logique, quantificateurs, preuves** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\forall x\in E,\ P(x)
$$
$$
\exists x\in E,\ P(x)
$$
$$
\neg(\forall x P(x))\iff\exists x\neg P(x)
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

Dans $E=\mathbb R$, la proposition $\forall x,\ x^2\ge0$ est vraie. La proposition $\forall x,\ x^2>0$ est fausse, car $x=0$ est un contre-exemple. Sa négation correcte est :

$$
\exists x\in\mathbb R,\ x^2\le0.
$$

L’automatisme est d’échanger $\forall$ et $\exists$ lors d’une négation, puis de nier la propriété.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\forall x\in E,\ P(x)$ et $\exists x\in E,\ P(x)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Logique, quantificateurs, preuves**.
2. Application directe : construire un exemple très simple où la notion **Logique, quantificateurs, preuves** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Logique, quantificateurs, preuves** sont indispensables pour la notion suivante du parcours **topos de Grothendieck**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\forall x\in E,\ P(x)$ et $\exists x\in E,\ P(x)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Logique, quantificateurs, preuves** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Logique, quantificateurs, preuves**.
4. La notion **Logique, quantificateurs, preuves** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [BibMath, bases de la logique](https://www.bibmath.net/ressources/index.php?action=affiche&quoi=mpsi%2Fcours%2Flogique.html)
- Vidéo explicative : [Exo7, logique et raisonnements](https://www.youtube.com/watch?v=aWSe1fjJHEM)

[Retour au sommaire](README.md)
