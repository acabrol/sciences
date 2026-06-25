# Raisonnement logique élémentaire

**Parcours :** topos de Grothendieck
**Niveau :** Collège
**Position :** 1/22

> Comprendre « si… alors », contre-exemples, implications simples, raisonnement par cas.

## Objectifs

- Comprendre la notion **Raisonnement logique élémentaire** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $P$ et $Q$ désignent des **propositions**, c’est-à-dire des phrases auxquelles on peut attribuer une valeur de vérité : vraie ou fausse. Exemple : $P$ = « le nombre est multiple de 4 » et $Q$ = « le nombre est pair ».
- Le symbole $\Rightarrow$ se lit « implique ». Ainsi, $P\Rightarrow Q$ se lit « si $P$ est vraie, alors $Q$ est vraie ». Cette implication n’affirme rien sur $Q$ lorsque $P$ est fausse.
- Le symbole $\neg$ se lit « non » et désigne la négation. $\neg Q$ signifie « $Q$ est fausse ».
- $\neg Q\Rightarrow\neg P$ est la **contraposée** de $P\Rightarrow Q$. Elle se lit « si $Q$ est fausse, alors $P$ est fausse ». Une implication et sa contraposée ont toujours la même valeur de vérité.
- Le symbole $\lor$ se lit « ou ». $P\lor Q$ signifie « au moins une des propositions $P$ ou $Q$ est vraie », éventuellement les deux.

Exemple : si $P$ signifie « $n$ est multiple de 4 » et $Q$ « $n$ est pair », alors $P\Rightarrow Q$ est vraie. Sa contraposée est : « si $n$ n’est pas pair, alors $n$ n’est pas multiple de 4 ».

## Sens de la notion

**Idée centrale — Raisonnement logique élémentaire.** Comprendre « si… alors », contre-exemples, implications simples, raisonnement par cas.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Raisonnement logique élémentaire** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
P\Rightarrow Q
$$
$$
\neg Q\Rightarrow\neg P
$$
$$
P\lor Q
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

| Écriture | Lecture | Exemple |
|---|---|---|
| $P\Rightarrow Q$ | Si $P$, alors $Q$ | « Multiple de $4$ » implique « pair ». |
| $\neg P$ | Non $P$ | « Le nombre n’est pas pair ». |
| $P\land Q$ | $P$ et $Q$ | Les deux propositions doivent être vraies. |
| $P\lor Q$ | $P$ ou $Q$ | Au moins une proposition est vraie. |

Avec $n=12$, $P$ = « $n$ est multiple de $4$ » et $Q$ = « $n$ est pair » sont vraies. L’implication $P\Rightarrow Q$ est donc vérifiée. Le nombre $6$ montre que la réciproque $Q\Rightarrow P$ est fausse : $6$ est pair mais pas multiple de $4$.

<!-- voix-historique:aristote-syllogisme -->
## Voix historique — Aristote

**Texte :** *Premiers Analytiques* (vers 350 av. J.-C.)

> « Un syllogisme est un discours dans lequel certaines choses étant posées, une autre en résulte nécessairement. »

*Traduction française condensée de la définition antique du syllogisme.*

### La question simple

Comment être certain qu’une conclusion découle des phrases de départ, indépendamment du sujet dont elles parlent ?

### Le raisonnement, étape par étape

1. On distingue les prémisses, c’est-à-dire les propositions admises au départ.
2. On examine uniquement leur forme logique et les termes qu’elles partagent.
3. Si la forme est valide, la conclusion est nécessaire dès que les prémisses sont vraies.

### Ce qu’il faut retenir

La logique étudie la structure du raisonnement. Elle ne garantit pas que les prémisses sont vraies, mais elle permet de savoir si la conclusion en découle correctement.

**Source :** [Aristote, Prior Analytics, livre I](https://classics.mit.edu/Aristotle/prior.html)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $P\Rightarrow Q$ et $\neg Q\Rightarrow\neg P$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Raisonnement logique élémentaire**.
2. Application directe : construire un exemple très simple où la notion **Raisonnement logique élémentaire** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Raisonnement logique élémentaire** sont indispensables pour la notion suivante du parcours **topos de Grothendieck**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $P\Rightarrow Q$ et $\neg Q\Rightarrow\neg P$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Raisonnement logique élémentaire** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Raisonnement logique élémentaire**.
4. La notion **Raisonnement logique élémentaire** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Maths-et-tiques, ressources collège/lycée](https://maths-et-tiques.fr/)
- Vidéo explicative : [Yvan Monka, cours de maths collège/lycée](https://www.youtube.com/channel/UCaDqmzanCq4ZYhdEm0Df9Qg)

[Retour au sommaire](README.md)
