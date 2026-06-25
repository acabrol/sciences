# Fonctions, images, antécédents

**Parcours :** topos de Grothendieck
**Niveau :** Collège
**Position :** 2/22

> Première notion de fonction : associer une valeur à une autre, lire un graphique, calculer une image.

## Objectifs

- Comprendre la notion **Fonctions, images, antécédents** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $f$ désigne une **fonction** : une règle qui associe à chaque valeur autorisée $x$ une unique valeur notée $f(x)$.
- $x$ est un **antécédent** ou une valeur d’entrée ; $f(x)$ est son **image** par $f$.
- Le symbole $\mapsto$ se lit « est envoyé sur ». $f:x\mapsto f(x)$ indique que la fonction $f$ transforme $x$ en $f(x)$.
- $y=f(x)$ signifie que $y$ est l’image de $x$ par $f$.
- Le symbole $\in$ se lit « appartient à » ; les accolades dans $\{y\}$ désignent l’ensemble contenant uniquement $y$.
- $f^{-1}(\{y\})$ est l’ensemble des antécédents de $y$. Ici, $f^{-1}$ ne signifie pas forcément « fonction inverse ».
- Le symbole $\iff$ se lit « si et seulement si ». Ainsi, $x\in f^{-1}(\{y\})\iff f(x)=y$ signifie que $x$ est un antécédent de $y$ exactement lorsque son image vaut $y$.

## Sens de la notion

**Idée centrale — Fonctions, images, antécédents.** Première notion de fonction : associer une valeur à une autre, lire un graphique, calculer une image.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Fonctions, images, antécédents** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
f:x\mapsto f(x)
$$
$$
y=f(x)
$$
$$
x\in f^{-1}(\{y\})\iff f(x)=y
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

<!-- graphique:topos/fonction_affine.png -->
![Image et antécédent pour f(x)=2x+3](../assets/cours/topos/fonction_affine.png)

*La courbe permet de lire images et antécédents. Courbes : bleu — f(x)=2x+3.*

Soit $f(x)=2x+3$. Pour calculer l’image de $4$, on remplace $x$ par $4$ :

$$f(4)=2\times4+3=11.$$

Pour chercher un antécédent de $11$, on résout $2x+3=11$, donc $2x=8$ puis $x=4$. L’automatisme est : **image = substitution ; antécédent = résolution d’une équation**.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $f:x\mapsto f(x)$ et $y=f(x)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Fonctions, images, antécédents**.
2. Application directe : construire un exemple très simple où la notion **Fonctions, images, antécédents** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Fonctions, images, antécédents** sont indispensables pour la notion suivante du parcours **topos de Grothendieck**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $f:x\mapsto f(x)$ et $y=f(x)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Fonctions, images, antécédents** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Fonctions, images, antécédents**.
4. La notion **Fonctions, images, antécédents** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Khan Academy, fonctions cycle 4](https://fr.khanacademy.org/math/cycle-4-v2/xd933de08ca5f2cb4%3Ales-fonctions)
- Vidéo explicative : [Yvan Monka, notion de fonction 3e–2de](https://www.youtube.com/watch?v=E4SY8_L-DTA)

[Retour au sommaire](README.md)
