# Spin

**Parcours :** mécanique quantique
**Niveau :** Bac+3 / Master 1
**Position :** 27/36

> Spin $1/2$, matrices de Pauli, Stern-Gerlach, superposition, mesure. Notion purement quantique.

## Objectifs

- Comprendre la notion **Spin** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $S_i=\frac{\hbar}{2}\sigma_i$
- $[S_i,S_j]=i\hbar\varepsilon_{ijk}S_k$
- $|\psi\rangle=\alpha|+\rangle+\beta|-\rangle$

$S_i$ sont les composantes du spin, $\sigma_i$ les matrices de Pauli et $\hbar$ la constante réduite. Les crochets $[S_i,S_j]$ désignent un commutateur et $\varepsilon_{ijk}$ le symbole de Levi-Civita. $|+\rangle,|-\rangle$ sont les états de base ; $\alpha,\beta$ sont leurs amplitudes complexes.

## Sens de la notion

**Idée centrale — Spin.** Spin $1/2$, matrices de Pauli, Stern-Gerlach, superposition, mesure. Notion purement quantique.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Spin** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
S_i=\frac{\hbar}{2}\sigma_i
$$
$$
[S_i,S_j]=i\hbar\varepsilon_{ijk}S_k
$$
$$
|\psi\rangle=\alpha|+\rangle+\beta|-\rangle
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

<!-- schema:physique/stern_gerlach.png -->
![Expérience de Stern–Gerlach](../assets/schemas/physique/stern_gerlach.png)

*Un champ magnétique non uniforme sépare un faisceau en deux impacts distincts, révélant les deux résultats possibles du spin 1/2 selon l’axe mesuré.*

Pour $|\psi\rangle=(|+\rangle+|-\rangle)/\sqrt2$, une mesure de $S_z$ donne $+\hbar/2$ ou $-\hbar/2$ avec probabilité $1/2$. La superposition n’est pas une valeur de spin intermédiaire.

<!-- experience:stern-gerlach -->
## Expérience clé — Expérience de Stern–Gerlach

![Schéma — Expérience de Stern–Gerlach](../assets/schemas/physique/stern_gerlach.png)

| Élément | Description |
|---|---|
| **Expérimentateurs** | Otto Stern et Walther Gerlach |
| **Date et lieu** | nuit du 7 au 8 février 1922, Institut de physique, Francfort-sur-le-Main, Allemagne |
| **Question testée** | L’orientation du moment magnétique atomique est-elle continue ou quantifiée ? |
| **Dispositif** | Un faisceau d’atomes d’argent traverse un champ magnétique fortement non uniforme puis atteint une plaque détectrice. |
| **Résultat obtenu** | Le faisceau se sépare en deux traces au lieu de former une bande continue. |
| **Portée scientifique** | L’expérience démontre la quantification spatiale. Elle sera ensuite comprise comme une manifestation du spin électronique $1/2$. |

### Questions et problèmes soulevés

- Pourquoi une mesure selon un axe ne donne-t-elle que deux résultats ?
- Que se passe-t-il si plusieurs analyseurs Stern–Gerlach sont placés successivement ?

**Sources :** [Étude historique détaillée](https://arxiv.org/abs/1609.09311)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $S_i=\frac{\hbar}{2}\sigma_i$ et $[S_i,S_j]=i\hbar\varepsilon_{ijk}S_k$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Spin**.
2. Application avancée : utiliser $S_i=\frac{\hbar}{2}\sigma_i$ et $[S_i,S_j]=i\hbar\varepsilon_{ijk}S_k$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Spin**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Spin**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Spin** réutilise les notions antérieures du parcours **mécanique quantique** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $S_i=\frac{\hbar}{2}\sigma_i$ et $[S_i,S_j]=i\hbar\varepsilon_{ijk}S_k$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Spin** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Spin**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Spin**.
5. La notion **Spin** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [F. Faure — Mécanique quantique](https://www-fourier.univ-grenoble-alpes.fr/~faure/enseignement/meca_q/cours.pdf)
- Vidéo explicative : [Science Étonnante — Spin quantique](https://www.youtube.com/@ScienceEtonnante/search?query=spin%20quantique)

[Retour au sommaire](README.md)
