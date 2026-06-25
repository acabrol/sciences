# Connexion et dérivée covariante

**Parcours :** relativité générale
**Niveau :** Master 1
**Position :** 20/30

> Symboles de Christoffel, dérivée covariante, transport parallèle, géodésiques. Sert à définir le mouvement libre en espace-temps courbe.

## Objectifs

- Comprendre la notion **Connexion et dérivée covariante** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\nabla_\mu V^\nu=\partial_\mu V^\nu+\Gamma^\nu_{\mu\rho}V^\rho$
- $\Gamma^\rho_{\mu\nu}=\frac12g^{\rho\sigma}(\partial_\mu g_{\nu\sigma}+\partial_\nu g_{\mu\sigma}-\partial_\sigma g_{\mu\nu})$
- $\frac{d^2x^\rho}{d\lambda^2}+\Gamma^\rho_{\mu\nu}\frac{dx^\mu}{d\lambda}\frac{dx^\nu}{d\lambda}=0$

$V^\nu$ est un champ de vecteurs, $\nabla_\mu$ la dérivée covariante, $\partial_\mu$ la dérivée partielle et $\Gamma^\nu_{\mu\rho}$ les symboles de Christoffel. $g_{\mu\nu}$ est la métrique et $g^{\rho\sigma}$ son inverse. $x^\rho(\lambda)$ décrit une courbe paramétrée par $\lambda$ ; la dernière égalité est son équation géodésique. Tous les indices répétés sont sommés.

## Sens de la notion

**Idée centrale — Connexion et dérivée covariante.** Symboles de Christoffel, dérivée covariante, transport parallèle, géodésiques. Sert à définir le mouvement libre en espace-temps courbe.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Connexion et dérivée covariante** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\nabla_\mu V^\nu=\partial_\mu V^\nu+\Gamma^\nu_{\mu\rho}V^\rho
$$
$$
\Gamma^\rho_{\mu\nu}=\frac12g^{\rho\sigma}(\partial_\mu g_{\nu\sigma}+\partial_\nu g_{\mu\sigma}-\partial_\sigma g_{\mu\nu})
$$
$$
\frac{d^2x^\rho}{d\lambda^2}+\Gamma^\rho_{\mu\nu}\frac{dx^\mu}{d\lambda}\frac{dx^\nu}{d\lambda}=0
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

Dans le parcours **relativité générale**, cette notion sert de marche intermédiaire. Elle doit être comprise à deux niveaux : le niveau opératoire, où l’on calcule correctement, et le niveau conceptuel, où l’on sait ce que le calcul affirme sur l’objet étudié. Les deux niveaux sont indispensables pour lire les cours avancés.

## Exemple guidé

<!-- schema:geometrie/geodesique_sphere.png -->
![Géodésique entre deux points d’une sphère](../assets/schemas/geometrie/geodesique_sphere.png)

*Sur une sphère, une géodésique suit un grand cercle. Elle généralise la ligne droite du plan : son vecteur tangent est transporté parallèlement le long du trajet.*

En coordonnées cartésiennes planes, $\Gamma^\rho_{\mu\nu}=0$ et une géodésique vérifie $d^2x^\rho/d\lambda^2=0$ : c’est une droite parcourue à vitesse constante. En coordonnées courbes, les $\Gamma$ compensent la variation des vecteurs de base.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\nabla_\mu V^\nu=\partial_\mu V^\nu+\Gamma^\nu_{\mu\rho}V^\rho$ et $\Gamma^\rho_{\mu\nu}=\frac12g^{\rho\sigma}(\partial_\mu g_{\nu\sigma}+\partial_\nu g_{\mu\sigma}-\partial_\sigma g_{\mu\nu})$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Connexion et dérivée covariante**.
2. Application avancée : utiliser $\nabla_\mu V^\nu=\partial_\mu V^\nu+\Gamma^\nu_{\mu\rho}V^\rho$ et $\Gamma^\rho_{\mu\nu}=\frac12g^{\rho\sigma}(\partial_\mu g_{\nu\sigma}+\partial_\nu g_{\mu\sigma}-\partial_\sigma g_{\mu\nu})$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Connexion et dérivée covariante**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Connexion et dérivée covariante**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Connexion et dérivée covariante** réutilise les notions antérieures du parcours **relativité générale** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\nabla_\mu V^\nu=\partial_\mu V^\nu+\Gamma^\nu_{\mu\rho}V^\rho$ et $\Gamma^\rho_{\mu\nu}=\frac12g^{\rho\sigma}(\partial_\mu g_{\nu\sigma}+\partial_\nu g_{\mu\sigma}-\partial_\sigma g_{\mu\nu})$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Connexion et dérivée covariante** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Connexion et dérivée covariante**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Connexion et dérivée covariante**.
5. La notion **Connexion et dérivée covariante** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [LAPTh — Introduction à la relativité générale](https://lapth.cnrs.fr/pg-nomin/salati/RG_ENS_13.pdf)
- Vidéo explicative : [General Relativity — Metric and connection](https://www.youtube.com/watch?v=NVOEnu2X71s)

[Retour au sommaire](README.md)
