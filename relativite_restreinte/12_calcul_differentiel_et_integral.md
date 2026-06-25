# Calcul différentiel et intégral

**Parcours :** relativité restreinte
**Niveau :** Bac+1
**Position :** 12/27

> Dérivées, intégrales, équations différentielles simples. Utile pour la dynamique et les trajectoires.

## Objectifs

- Comprendre la notion **Calcul différentiel et intégral** avec le formalisme nécessaire pour progresser vers relativité restreinte.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $df=f'(x)dx$
- $\int_a^b f(x)\,dx$
- $\frac{d}{dt}\int f(x,t)dx=\int\partial_t f(x,t)dx$

$f$ est une fonction, $x$ sa variable et $f'(x)$ sa dérivée. $dx$ et $df$ représentent des variations infinitésimales. $\int_a^b$ désigne l’intégrale entre les bornes $a$ et $b$. $\partial_t f$ est la dérivée partielle de $f(x,t)$ par rapport au temps lorsque plusieurs variables sont présentes.

## Sens de la notion

**Idée centrale — Calcul différentiel et intégral.** Dérivées, intégrales, équations différentielles simples. Utile pour la dynamique et les trajectoires.

Le calcul différentiel étudie les variations locales : la dérivée est une pente instantanée. Le calcul intégral étudie les accumulations : une intégrale peut représenter une aire algébrique, une distance obtenue en cumulant une vitesse ou une quantité totale obtenue à partir d’une densité.

## Cours détaillé

La notion **Calcul différentiel et intégral** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité restreinte. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
df=f'(x)dx
$$
$$
\int_a^b f(x)\,dx
$$
$$
\frac{d}{dt}\int f(x,t)dx=\int\partial_t f(x,t)dx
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

Dans le parcours **relativité restreinte**, cette notion sert de marche intermédiaire. Elle doit être comprise à deux niveaux : le niveau opératoire, où l’on calcule correctement, et le niveau conceptuel, où l’on sait ce que le calcul affirme sur l’objet étudié. Les deux niveaux sont indispensables pour lire les cours avancés.

## Exemple guidé

<!-- schema:analyse/aire_sous_courbe.png -->
![Aire sous une courbe et intégrale](../assets/schemas/analyse/aire_sous_courbe.png)

*L’intégrale entre deux bornes additionne des bandes très fines. Pour une fonction positive, elle représente l’aire située entre la courbe et l’axe horizontal.*

<!-- graphique:relativite_restreinte/integrale_carre.png -->
![Fonction intégrée f(x)=x²](../assets/cours/relativite_restreinte/integrale_carre.png)

*L’intégrale cumule l’aire algébrique sous la courbe. Courbes : bleu — f(x)=x².*

Pour $f(x)=x^2$, $df=2x\,dx$. L’intégrale $\int_0^2x^2dx=[x^3/3]_0^2=8/3$ représente l’aire algébrique sous la courbe entre $0$ et $2$. La dérivée mesure une pente ; l’intégrale cumule une quantité.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $df=f'(x)dx$ et $\int_a^b f(x)\,dx$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Calcul différentiel et intégral**.
2. Application structurée : à partir de $df=f'(x)dx$ et $\int_a^b f(x)\,dx$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Calcul différentiel et intégral**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $df=f'(x)dx$ et $\int_a^b f(x)\,dx$ traduit bien la structure mathématique ou physique étudiée dans **Calcul différentiel et intégral**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Calcul différentiel et intégral** avant de passer à la notion suivante du parcours **relativité restreinte**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $df=f'(x)dx$ et $\int_a^b f(x)\,dx$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Calcul différentiel et intégral** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Calcul différentiel et intégral**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Calcul différentiel et intégral**.
5. La notion **Calcul différentiel et intégral** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **relativité restreinte**.

## Ressources associées

- Cours textuel : [Exo7 — Analyse](https://exo7.emath.fr/cours/livre-analyse-1.pdf)
- Vidéo explicative : [Exo7 — Analyse, vidéos](https://www.youtube.com/@Exo7Math)

[Retour au sommaire](README.md)
