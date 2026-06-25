# Séries et transformée de Fourier

**Parcours :** mécanique quantique
**Niveau :** Bac+2 / Bac+3
**Position :** 19/36

> Décomposition en modes, passage position/impulsion, paquets d’ondes. Outil central pour l’analyse quantique.

## Objectifs

- Comprendre la notion **Séries et transformée de Fourier** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $f(x)=\sum_n c_ne^{inx}$
- $\hat f(k)=\int f(x)e^{-ikx}dx$
- $f(x)=\frac{1}{2\pi}\int\hat f(k)e^{ikx}dk$

$f(x)$ est la fonction étudiée, $c_n$ ses coefficients de Fourier, $n$ un indice entier, $i^2=-1$ et $e^{inx}$ les modes oscillants. $\hat f(k)$ est la transformée de Fourier, $k$ la fréquence spatiale et $\int$ l’intégrale. La dernière formule reconstruit $f$ à partir de $\hat f$.

## Sens de la notion

**Idée centrale — Séries et transformée de Fourier.** Décomposition en modes, passage position/impulsion, paquets d’ondes. Outil central pour l’analyse quantique.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Séries et transformée de Fourier** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
f(x)=\sum_n c_ne^{inx}
$$
$$
\hat f(k)=\int f(x)e^{-ikx}dx
$$
$$
f(x)=\frac{1}{2\pi}\int\hat f(k)e^{ikx}dk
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

<!-- graphique:mecanique_quantique/superposition_fourier.png -->
![Superposition de modes de Fourier](../assets/cours/mecanique_quantique/superposition_fourier.png)

*Une fonction peut être reconstruite par superposition de modes. Courbes : bleu — sin x; rouge — 0,5 sin 3x; vert — somme.*

Une onde pure $f(x)=e^{ik_0x}$ ne contient qu’une fréquence spatiale $k_0$ : sa transformée de Fourier est concentrée en $k_0$. Une fonction très localisée en $x$ nécessite au contraire beaucoup de valeurs de $k$.

<!-- voix-historique:fourier-chaleur -->
## Voix historique — Joseph Fourier

**Texte :** *Théorie analytique de la chaleur* (1822)

> « Les équations différentielles de la propagation de la chaleur expriment les conditions les plus générales. »

*Traduction française modernisée de l’idée d’ouverture de l’ouvrage.*

### La question simple

Peut-on décomposer une distribution compliquée de température en oscillations simples que l’on sait faire évoluer ?

### Le raisonnement, étape par étape

1. On représente la fonction initiale comme une somme de sinus et de cosinus.
2. Chaque mode évolue indépendamment selon une loi simple.
3. La somme des modes reconstruits fournit la température ultérieure.

### Ce qu’il faut retenir

Une fonction compliquée peut être comprise par son spectre de composantes simples. Cette idée sera réutilisée pour les ondes, l’imagerie et la relation position–impulsion.

**Source :** [Fourier, Théorie analytique de la chaleur](https://gallica.bnf.fr/ark:/12148/bpt6k1045508v)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $f(x)=\sum_n c_ne^{inx}$ et $\hat f(k)=\int f(x)e^{-ikx}dx$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Séries et transformée de Fourier**.
2. Application structurée : à partir de $f(x)=\sum_n c_ne^{inx}$ et $\hat f(k)=\int f(x)e^{-ikx}dx$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Séries et transformée de Fourier**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $f(x)=\sum_n c_ne^{inx}$ et $\hat f(k)=\int f(x)e^{-ikx}dx$ traduit bien la structure mathématique ou physique étudiée dans **Séries et transformée de Fourier**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Séries et transformée de Fourier** avant de passer à la notion suivante du parcours **mécanique quantique**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $f(x)=\sum_n c_ne^{inx}$ et $\hat f(k)=\int f(x)e^{-ikx}dx$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Séries et transformée de Fourier** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Séries et transformée de Fourier**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Séries et transformée de Fourier**.
5. La notion **Séries et transformée de Fourier** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **mécanique quantique**.

## Ressources associées

- Cours textuel : [Exo7 — Séries de Fourier](https://exo7.emath.fr/cours/ch_fourier.pdf)
- Vidéo explicative : [3Blue1Brown — Fourier Transform](https://www.youtube.com/watch?v=spUNpyF58BY)

[Retour au sommaire](README.md)
