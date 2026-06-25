# Solution de Schwarzschild

**Parcours :** relativité générale
**Niveau :** Master 1 / Master 2
**Position :** 24/30

> Décrire l’espace-temps autour d’un astre sphérique : déviation de la lumière, précession du périhélie, trous noirs.

## Objectifs

- Comprendre la notion **Solution de Schwarzschild** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $ds^2=(1-\frac{2GM}{c^2r})c^2dt^2-(1-\frac{2GM}{c^2r})^{-1}dr^2-r^2d\Omega^2$
- $r_s=\frac{2GM}{c^2}$
- $\Delta\phi=\frac{6\pi GM}{c^2a(1-e^2)}$

$ds^2$ est l’intervalle, $t$ le temps, $r$ la coordonnée radiale, $d\Omega^2$ la partie angulaire, $M$ la masse centrale, $G$ la constante gravitationnelle et $c$ la vitesse de la lumière. $r_s$ est le rayon de Schwarzschild. $\Delta\phi$ est l’avance du périhélie, $a$ le demi-grand axe et $e$ l’excentricité orbitale.

## Sens de la notion

**Idée centrale — Solution de Schwarzschild.** Décrire l’espace-temps autour d’un astre sphérique : déviation de la lumière, précession du périhélie, trous noirs.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Solution de Schwarzschild** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
ds^2=(1-\frac{2GM}{c^2r})c^2dt^2-(1-\frac{2GM}{c^2r})^{-1}dr^2-r^2d\Omega^2
$$
$$
r_s=\frac{2GM}{c^2}
$$
$$
\Delta\phi=\frac{6\pi GM}{c^2a(1-e^2)}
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

<!-- schema:physique/regions_trou_noir.png -->
![Régions d’un trou noir de Schwarzschild](../assets/schemas/physique/regions_trou_noir.png)

*L’horizon se situe au rayon rₛ=2GM/c². Une fois franchi vers l’intérieur, toutes les trajectoires futures restent dirigées vers la région centrale.*

<!-- schema:physique/orbite_gravitation.png -->
![Vitesse tangentielle et force gravitationnelle](../assets/schemas/physique/orbite_gravitation.png)

*La vitesse est tangentielle à l’orbite tandis que la gravitation pointe vers la masse centrale. Cette accélération centripète courbe continuellement la trajectoire.*

<!-- graphique:relativite_generale/facteur_schwarzschild.png -->
![Facteur métrique de Schwarzschild](../assets/cours/relativite_generale/facteur_schwarzschild.png)

*Le facteur s’annule à l’horizon r=rₛ. Courbes : bleu — 1-1/r.*

Pour le Soleil, $r_s=2GM/c^2\approx3\,\mathrm{km}$, très inférieur à son rayon réel. Pour un objet comprimé sous son rayon de Schwarzschild, cette surface devient un horizon.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $ds^2=(1-\frac{2GM}{c^2r})c^2dt^2-(1-\frac{2GM}{c^2r})^{-1}dr^2-r^2d\Omega^2$ et $r_s=\frac{2GM}{c^2}$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Solution de Schwarzschild**.
2. Application avancée : utiliser $ds^2=(1-\frac{2GM}{c^2r})c^2dt^2-(1-\frac{2GM}{c^2r})^{-1}dr^2-r^2d\Omega^2$ et $r_s=\frac{2GM}{c^2}$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Solution de Schwarzschild**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Solution de Schwarzschild**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Solution de Schwarzschild** réutilise les notions antérieures du parcours **relativité générale** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $ds^2=(1-\frac{2GM}{c^2r})c^2dt^2-(1-\frac{2GM}{c^2r})^{-1}dr^2-r^2d\Omega^2$ et $r_s=\frac{2GM}{c^2}$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Solution de Schwarzschild** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Solution de Schwarzschild**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Solution de Schwarzschild**.
5. La notion **Solution de Schwarzschild** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [Éric Gourgoulhon — Relativité générale](https://people-lux.obspm.fr/gourgoulhon/fr/master/relatM2.pdf)
- Vidéo explicative : [Playlist — Relativité générale, trous noirs](https://www.youtube.com/playlist?list=PLtzmb84AoqRQcFJb4RFVg9SspqJLpe63j)

[Retour au sommaire](README.md)
