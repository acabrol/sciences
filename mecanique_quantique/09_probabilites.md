# Probabilités

**Parcours :** mécanique quantique
**Niveau :** Lycée
**Position :** 9/36

> Événements, lois de probabilité, espérance, variance. La mécanique quantique donne des probabilités de mesure.

## Objectifs

- Comprendre la notion **Probabilités** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $P(A)\in[0,1]$
- $P(A\cup B)=P(A)+P(B)-P(A\cap B)$
- $\mathbb{E}[X]=\sum_x xP(X=x)$

$A,B$ sont des événements et $P(A)$ leur probabilité, comprise entre $0$ et $1$. $\cup$ signifie « union » et $\cap$ « intersection ». $X$ est une variable aléatoire, $\mathbb E[X]$ son espérance et $\sum_x$ la somme sur toutes ses valeurs possibles.

## Sens de la notion

**Idée centrale — Probabilités.** Événements, lois de probabilité, espérance, variance. La mécanique quantique donne des probabilités de mesure.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Probabilités** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
P(A)\in[0,1]
$$
$$
P(A\cup B)=P(A)+P(B)-P(A\cap B)
$$
$$
\mathbb{E}[X]=\sum_x xP(X=x)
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

Pour un dé équilibré, $P(\text{pair})=3/6=1/2$. Si $X$ est le résultat, $\mathbb E[X]=(1+2+3+4+5+6)/6=3{,}5$. L’espérance est une moyenne théorique, pas forcément une valeur observable lors d’un lancer.

<!-- voix-historique:pascal-fermat-partis -->
## Voix historique — Blaise Pascal et Pierre de Fermat

**Texte :** *Correspondance sur le problème des partis* (1654)

> « Comment partager justement la mise si le jeu est interrompu ? »

*Formulation française condensée du problème historique, plutôt qu’une citation littérale d’une lettre.*

### La question simple

Deux joueurs ont commencé un jeu équitable, mais doivent s’arrêter avant la victoire : que signifie un partage juste ?

### Le raisonnement, étape par étape

1. Partager selon les points déjà gagnés ne tient pas compte de la proximité réelle de la victoire.
2. Pascal et Fermat imaginent les suites possibles du jeu si celui-ci continuait.
3. La mise est partagée selon la proportion des futurs possibles favorables à chaque joueur.

### Ce qu’il faut retenir

La probabilité transforme une question de justice pratique en dénombrement de futurs possibles. Elle introduit aussi l’idée d’espérance : la valeur actuelle dépend des résultats futurs pondérés.

**Source :** [Histoire du problème des partis](https://www.glennshafer.com/assets/downloads/articles/article50.pdf)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $P(A)\in[0,1]$ et $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Probabilités**.
2. Application directe : construire un exemple très simple où la notion **Probabilités** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Probabilités** sont indispensables pour la notion suivante du parcours **mécanique quantique**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $P(A)\in[0,1]$ et $P(A\cup B)=P(A)+P(B)-P(A\cap B)$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Probabilités** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Probabilités**.
4. La notion **Probabilités** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Khan Academy — Probabilités](https://fr.khanacademy.org/math/statistics-probability/probability-library)
- Vidéo explicative : [Yvan Monka — Probabilités](https://www.youtube.com/@YMONKA/search?query=probabilit%C3%A9s)

[Retour au sommaire](README.md)
