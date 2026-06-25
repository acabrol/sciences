# Théorie quantique de l’information

**Parcours :** mécanique quantique
**Niveau :** Master 2
**Position :** 33/36

> Qubit, portes quantiques, circuits, téléportation, algorithmes simples, correction d’erreurs en première approche.

## Objectifs

- Comprendre la notion **Théorie quantique de l’information** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $|q\rangle=\alpha|0\rangle+\beta|1\rangle$
- $U^\dagger U=I$
- $CNOT|a,b\rangle=|a,a\oplus b\rangle$

$|q\rangle$ est un qubit, $|0\rangle,|1\rangle$ ses états de base et $\alpha,\beta$ leurs amplitudes, avec $|\alpha|^2+|\beta|^2=1$. $U$ est une porte unitaire, $U^\dagger$ son adjoint et $I$ l’identité. $CNOT$ est la porte « non contrôlé » et $\oplus$ l’addition binaire modulo $2$.

## Sens de la notion

**Idée centrale — Théorie quantique de l’information.** Qubit, portes quantiques, circuits, téléportation, algorithmes simples, correction d’erreurs en première approche.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Théorie quantique de l’information** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
|q\rangle=\alpha|0\rangle+\beta|1\rangle
$$
$$
U^\dagger U=I
$$
$$
CNOT|a,b\rangle=|a,a\oplus b\rangle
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

<!-- schema:physique/sphere_bloch.png -->
![Représentation d’un qubit sur la sphère de Bloch](../assets/schemas/physique/sphere_bloch.png)

*Les pôles représentent les états |0⟩ et |1⟩. Un point intermédiaire représente une superposition dont l’angle détermine les probabilités de mesure.*

<!-- graphique:mecanique_quantique/qubit_probabilites.png -->
![Probabilités d’un qubit cosθ|0⟩+sinθ|1⟩](../assets/cours/mecanique_quantique/qubit_probabilites.png)

*Les probabilités sont les modules carrés des amplitudes. Courbes : bleu — P(0)=cos²θ; rouge — P(1)=sin²θ.*

La porte CNOT transforme $|10\rangle$ en $|11\rangle$, car le premier bit vaut $1$ et inverse le second. Appliquée après une porte de Hadamard, elle permet de créer l’état intriqué $(|00\rangle+|11\rangle)/\sqrt2$.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $|q\rangle=\alpha|0\rangle+\beta|1\rangle$ et $U^\dagger U=I$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Théorie quantique de l’information**.
2. Application avancée : utiliser $|q\rangle=\alpha|0\rangle+\beta|1\rangle$ et $U^\dagger U=I$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Théorie quantique de l’information**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Théorie quantique de l’information**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Théorie quantique de l’information** réutilise les notions antérieures du parcours **mécanique quantique** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $|q\rangle=\alpha|0\rangle+\beta|1\rangle$ et $U^\dagger U=I$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Théorie quantique de l’information** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Théorie quantique de l’information**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Théorie quantique de l’information**.
5. La notion **Théorie quantique de l’information** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [Qiskit Textbook](https://learning.quantum.ibm.com/)
- Vidéo explicative : [IBM Quantum — Learning quantum computing](https://www.youtube.com/@qiskit)

[Retour au sommaire](README.md)
