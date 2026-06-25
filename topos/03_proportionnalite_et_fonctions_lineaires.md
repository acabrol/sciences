# Proportionnalité et fonctions linéaires

**Parcours :** topos de Grothendieck
**Niveau :** Collège
**Position :** 3/22

> Base intuitive des applications : une grandeur dépend d’une autre. Utile pour comprendre plus tard les morphismes.

## Objectifs

- Comprendre la notion **Proportionnalité et fonctions linéaires** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $f$ désigne une fonction, $x$ et $y$ des valeurs d’entrée, et $a$ un nombre constant appelé **coefficient de proportionnalité**.
- $f(x)=ax$ se lit « l’image de $x$ est $a$ multiplié par $x$ ». Une fonction de cette forme est une fonction linéaire sur les nombres réels.
- $f(x+y)=f(x)+f(y)$ signifie que l’image d’une somme est la somme des images.
- $\lambda$ (lettre grecque « lambda ») désigne un nombre quelconque. $f(\lambda x)=\lambda f(x)$ signifie que multiplier l’entrée par $\lambda$ multiplie aussi la sortie par $\lambda$.
- Les deux dernières égalités expriment la **linéarité**. Elles seront réutilisées plus tard pour les applications linéaires et les morphismes.

## Sens de la notion

**Idée centrale — Proportionnalité et fonctions linéaires.** Base intuitive des applications : une grandeur dépend d’une autre. Utile pour comprendre plus tard les morphismes.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Proportionnalité et fonctions linéaires** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
f(x)=ax
$$
$$
f(x+y)=f(x)+f(y)
$$
$$
f(\lambda x)=\lambda f(x)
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

<!-- graphique:topos/proportionnalite.png -->
![Fonction de proportionnalité](../assets/cours/topos/proportionnalite.png)

*Une proportionnalité est une droite passant par l’origine. Courbes : bleu — f(x)=2,5x.*

Si $3$ cahiers coûtent $7{,}50$ €, le prix unitaire est $a=7{,}50/3=2{,}50$ €. La fonction du prix est donc $f(x)=2{,}50x$. Pour $8$ cahiers :

$$f(8)=2{,}50\times8=20\text{ €}.$$

Pour reconnaître une proportionnalité, vérifier que le quotient $f(x)/x$ reste constant et que $f(0)=0$.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $f(x)=ax$ et $f(x+y)=f(x)+f(y)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Proportionnalité et fonctions linéaires**.
2. Application directe : construire un exemple très simple où la notion **Proportionnalité et fonctions linéaires** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Proportionnalité et fonctions linéaires** sont indispensables pour la notion suivante du parcours **topos de Grothendieck**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $f(x)=ax$ et $f(x+y)=f(x)+f(y)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Proportionnalité et fonctions linéaires** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Proportionnalité et fonctions linéaires**.
4. La notion **Proportionnalité et fonctions linéaires** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Kartable, programme de maths collège](https://www.kartable.fr/mathematiques/college)
- Vidéo explicative : [Yvan Monka, proportionnalité 4e](https://www.youtube.com/watch?v=qSbYsztzMpU)

[Retour au sommaire](README.md)
