# Adjonctions

**Parcours :** topos de Grothendieck
**Niveau :** Master 1
**Position :** 15/22

> Foncteurs adjoints, unité, counité, exemples libre/oubli, image directe/image inverse.

## Objectifs

- Comprendre la notion **Adjonctions** avec le formalisme nécessaire pour progresser vers topos de Grothendieck.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\mathcal C$ et $\mathcal D$ désignent deux catégories.
- $F:\mathcal C\to\mathcal D$ et $G:\mathcal D\to\mathcal C$ sont des foncteurs.
- $F\dashv G$ se lit « $F$ est adjoint à gauche de $G$ » ; réciproquement, $G$ est adjoint à droite de $F$.
- $X$ est un objet de $\mathcal C$ et $Y$ un objet de $\mathcal D$. Les écritures $FX$ et $GY$ abrègent $F(X)$ et $G(Y)$.
- $\mathrm{Hom}_{\mathcal D}(FX,Y)$ désigne les morphismes de $FX$ vers $Y$ dans $\mathcal D$ ; $\mathrm{Hom}_{\mathcal C}(X,GY)$ désigne ceux de $X$ vers $GY$ dans $\mathcal C$.
- Le symbole $\simeq$ indique une bijection naturelle entre ces deux collections de morphismes. Cette bijection est la définition essentielle de l’adjonction.
- $\eta:1_{\mathcal C}\Rightarrow GF$ est l’**unité** de l’adjonction. $1_{\mathcal C}$ est le foncteur identité, $GF=G\circ F$, et $\Rightarrow$ désigne ici une transformation naturelle, pas une implication logique.

## Sens de la notion

**Idée centrale — Adjonctions.** Foncteurs adjoints, unité, counité, exemples libre/oubli, image directe/image inverse.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Adjonctions** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en topos de Grothendieck. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chacun de ses objets, préciser son type et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
F\dashv G
$$
$$
\mathrm{Hom}_{\mathcal D}(FX,Y)\simeq\mathrm{Hom}_{\mathcal C}(X,GY)
$$
$$
\eta:1\Rightarrow GF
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

Le foncteur « groupe libre » $F:\mathbf{Set}\to\mathbf{Grp}$ est adjoint au foncteur d’oubli $U:\mathbf{Grp}\to\mathbf{Set}$. Donner un morphisme de groupes $F(X)\to G$ revient exactement à choisir une fonction d’ensembles $X\to U(G)$ :

$$
\mathrm{Hom}_{\mathbf{Grp}}(F(X),G)
\simeq\mathrm{Hom}_{\mathbf{Set}}(X,U(G)).
$$

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $F\dashv G$ et $\mathrm{Hom}_{\mathcal D}(FX,Y)\simeq\mathrm{Hom}_{\mathcal C}(X,GY)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Adjonctions**.
2. Application avancée : utiliser $F\dashv G$ et $\mathrm{Hom}_{\mathcal D}(FX,Y)\simeq\mathrm{Hom}_{\mathcal C}(X,GY)$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Adjonctions**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Adjonctions**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Adjonctions** réutilise les notions antérieures du parcours **topos de Grothendieck** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $F\dashv G$ et $\mathrm{Hom}_{\mathcal D}(FX,Y)\simeq\mathrm{Hom}_{\mathcal C}(X,GY)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Adjonctions** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Adjonctions**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Adjonctions**.
5. La notion **Adjonctions** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [Notes de théorie des catégories, adjonctions](https://curien.galene.org/notes/Metayer-introcat.pdf)
- Vidéo explicative : [Vidéos sur catégories, Yoneda et adjonctions](https://www.youtube.com/watch?v=-ZnzKX0I6B8)

[Retour au sommaire](README.md)
