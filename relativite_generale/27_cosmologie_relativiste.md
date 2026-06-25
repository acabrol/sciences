# Cosmologie relativiste

**Parcours :** relativité générale
**Niveau :** Master 2
**Position :** 27/30

> Métrique FLRW, expansion de l’Univers, équations de Friedmann, constante cosmologique.

## Objectifs

- Comprendre la notion **Cosmologie relativiste** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $ds^2=c^2dt^2-a(t)^2\left(\frac{dr^2}{1-kr^2}+r^2d\Omega^2\right)$
- $H=\dot a/a$
- $H^2=\frac{8\pi G}{3}\rho-\frac{kc^2}{a^2}+\frac{\Lambda c^2}{3}$

$ds^2$ est la métrique FLRW, $t$ le temps cosmique, $r$ la coordonnée radiale, $a(t)$ le facteur d’échelle, $k$ la courbure spatiale et $d\Omega^2$ la partie angulaire. $H=\dot a/a$ est le taux d’expansion de Hubble, $\rho$ la densité d’énergie, $G$ la constante gravitationnelle et $\Lambda$ la constante cosmologique.

## Sens de la notion

**Idée centrale — Cosmologie relativiste.** Métrique FLRW, expansion de l’Univers, équations de Friedmann, constante cosmologique.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Cosmologie relativiste** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
ds^2=c^2dt^2-a(t)^2\left(\frac{dr^2}{1-kr^2}+r^2d\Omega^2\right)
$$
$$
H=\dot a/a
$$
$$
H^2=\frac{8\pi G}{3}\rho-\frac{kc^2}{a^2}+\frac{\Lambda c^2}{3}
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

<!-- schema:experiences/eratosthene.png -->
![Mesure de la Terre par les ombres](../assets/schemas/experiences/eratosthene.png)

*À Syène, le Soleil est presque vertical au solstice ; à Alexandrie, un gnomon produit une ombre. L’écart angulaire représente une fraction de la circonférence terrestre.*

<!-- schema:physique/expansion_cosmique.png -->
![Expansion de l’espace](../assets/schemas/physique/expansion_cosmique.png)

*Lorsque le facteur d’échelle a(t) augmente, les distances entre galaxies non liées augmentent. Les galaxies elles-mêmes ne sont pas agrandies par ce schéma.*

<!-- graphique:relativite_generale/facteur_echelle.png -->
![Exemples de facteurs d’échelle](../assets/cours/relativite_generale/facteur_echelle.png)

*Le facteur d’échelle décrit l’évolution des distances cosmiques. Courbes : bleu — matière: t^(2/3); rouge — expansion exponentielle.*

Si $a(t)$ double, les distances comobiles restent fixes mais les distances physiques doublent. Une longueur d’onde lumineuse est également étirée : $1+z=a(t_{\mathrm{obs}})/a(t_{\mathrm{ém}})$.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $ds^2=c^2dt^2-a(t)^2\left(\frac{dr^2}{1-kr^2}+r^2d\Omega^2\right)$ et $H=\dot a/a$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Cosmologie relativiste**.
2. Application avancée : utiliser $ds^2=c^2dt^2-a(t)^2\left(\frac{dr^2}{1-kr^2}+r^2d\Omega^2\right)$ et $H=\dot a/a$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Cosmologie relativiste**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Cosmologie relativiste**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Cosmologie relativiste** réutilise les notions antérieures du parcours **relativité générale** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $ds^2=c^2dt^2-a(t)^2\left(\frac{dr^2}{1-kr^2}+r^2d\Omega^2\right)$ et $H=\dot a/a$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Cosmologie relativiste** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Cosmologie relativiste**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Cosmologie relativiste**.
5. La notion **Cosmologie relativiste** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [IJCLab/CNRS — Notions de relativité générale et cosmologie](https://theorie.ijclab.in2p3.fr/wp-content/uploads/sites/32/2022/01/ijclab-cnrs-khan-cours-rg-2018.pdf)
- Vidéo explicative : [Cours cosmologie relativiste](https://www.youtube.com/results?search_query=cosmologie+relativiste+%C3%A9quations+de+Friedmann+cours)

[Retour au sommaire](README.md)
