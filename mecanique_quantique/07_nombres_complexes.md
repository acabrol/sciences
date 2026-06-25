# Nombres complexes

**Parcours :** mécanique quantique
**Niveau :** Lycée
**Position :** 7/36

> Comprendre $i$, module, argument et forme exponentielle. La mécanique quantique utilise naturellement des amplitudes complexes.

## Objectifs

- Comprendre la notion **Nombres complexes** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $z=a+ib$
- $|z|=\sqrt{a^2+b^2}$
- $z=re^{i\theta}$

$z$ est un nombre complexe, $a$ sa partie réelle, $b$ le coefficient de sa partie imaginaire et $i^2=-1$. $|z|$ est son module. Dans $z=re^{i\theta}$, $r=|z|$ et $\theta$ est l’argument, c’est-à-dire l’angle associé à $z$.

## Sens de la notion

**Idée centrale — Nombres complexes.** Comprendre $i$, module, argument et forme exponentielle. La mécanique quantique utilise naturellement des amplitudes complexes.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Nombres complexes** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
z=a+ib
$$
$$
|z|=\sqrt{a^2+b^2}
$$
$$
z=re^{i\theta}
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

<!-- schema:geometrie/plan_complexe.png -->
![Nombre complexe dans le plan](../assets/schemas/geometrie/plan_complexe.png)

*Le nombre z=a+ib est représenté par le point de coordonnées (a,b). Son module r est la distance à l’origine, obtenue par Pythagore : r=√(a²+b²).*

<!-- graphique:mecanique_quantique/cercle_complexe.png -->
![Cercle unité complexe](../assets/cours/mecanique_quantique/cercle_complexe.png)

*Le nombre exp(iθ) parcourt le cercle unité. Courbes : bleu — demi-cercle supérieur; rouge — demi-cercle inférieur.*

Pour $z=1+i$, $|z|=\sqrt2$ et $\arg z=\pi/4$, donc $z=\sqrt2e^{i\pi/4}$. La probabilité dépend souvent de $|z|^2=2$, tandis que la phase influence les interférences.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $z=a+ib$ et $|z|=\sqrt{a^2+b^2}$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Nombres complexes**.
2. Application directe : construire un exemple très simple où la notion **Nombres complexes** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Nombres complexes** sont indispensables pour la notion suivante du parcours **mécanique quantique**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $z=a+ib$ et $|z|=\sqrt{a^2+b^2}$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Nombres complexes** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Nombres complexes**.
4. La notion **Nombres complexes** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Exo7 — Nombres complexes](https://exo7.emath.fr/cours/ch_complexes.pdf)
- Vidéo explicative : [Exo7 — Nombres complexes](https://www.youtube.com/@Exo7Math/search?query=nombres%20complexes)

[Retour au sommaire](README.md)
