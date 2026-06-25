# Temps et relativité restreinte

**Parcours :** relativité restreinte
**Niveau :** Terminale
**Position :** 11/27

> Première approche : temps propre, dilatation des durées, vitesse de la lumière, caractère relatif du temps.

## Objectifs

- Comprendre la notion **Temps et relativité restreinte** avec le formalisme nécessaire pour progresser vers relativité restreinte.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\Delta t=\gamma\Delta\tau$
- $\gamma=\frac{1}{\sqrt{1-v^2/c^2}}$
- $c=\mathrm{constante}$

$\Delta$ désigne une durée écoulée. $\Delta\tau$ (« tau ») est le temps propre mesuré par l’horloge qui accompagne le phénomène, et $\Delta t$ la durée mesurée dans un référentiel où cette horloge se déplace. $\gamma$ (« gamma ») est le facteur de Lorentz, $v$ la vitesse relative et $c$ la vitesse constante de la lumière.

## Sens de la notion

**Idée centrale — Temps et relativité restreinte.** Première approche : temps propre, dilatation des durées, vitesse de la lumière, caractère relatif du temps.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Temps et relativité restreinte** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité restreinte. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\Delta t=\gamma\Delta\tau
$$
$$
\gamma=\frac{1}{\sqrt{1-v^2/c^2}}
$$
$$
c=\mathrm{constante}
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

<!-- schema:physique/horloge_lumineuse.png -->
![Horloge lumineuse et dilatation du temps](../assets/schemas/physique/horloge_lumineuse.png)

*Dans le référentiel où l’horloge se déplace, la lumière suit un trajet diagonal plus long. Comme sa vitesse reste c, la durée mesurée est plus grande.*

<!-- graphique:relativite_restreinte/facteur_lorentz.png -->
![Facteur de Lorentz](../assets/cours/relativite_restreinte/facteur_lorentz.png)

*Le facteur croît fortement lorsque la vitesse approche c. Courbes : bleu — γ=1/√(1-β²).*

À $v=0{,}8c$, $\gamma=1/\sqrt{1-0{,}8^2}=5/3$. Si l’horloge mobile mesure $\Delta\tau=3\,\mathrm s$, l’observateur mesure $\Delta t=\gamma\Delta\tau=5\,\mathrm s$. Le temps propre est toujours celui de l’horloge présente aux deux événements.

<!-- voix-historique:einstein-simultaneite -->
## Voix historique — Albert Einstein

**Texte :** *Sur l’électrodynamique des corps en mouvement, §1* (1905)

> « Toutes nos affirmations où le temps joue un rôle portent sur des événements simultanés. »

*Traduction française d’un passage sur la définition du temps.*

### La question simple

Que signifie exactement : deux événements éloignés ont lieu au même moment ?

### Le raisonnement, étape par étape

1. Une seule horloge locale ne suffit pas pour dater deux lieux éloignés.
2. Il faut placer une horloge en chaque lieu et définir une procédure de synchronisation.
3. Einstein utilise des signaux lumineux aller-retour et suppose la même vitesse dans les deux sens.
4. La simultanéité devient ainsi une relation définie par une opération physique.

### Ce qu’il faut retenir

Le temps d’un référentiel n’est pas une intuition vague : c’est un réseau d’horloges synchronisées selon une convention expérimentale précise.

**Source :** [Article de 1905, §1](https://en.wikisource.org/wiki/On_the_Electrodynamics_of_Moving_Bodies)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\Delta t=\gamma\Delta\tau$ et $\gamma=\frac{1}{\sqrt{1-v^2/c^2}}$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Temps et relativité restreinte**.
2. Application structurée : à partir de $\Delta t=\gamma\Delta\tau$ et $\gamma=\frac{1}{\sqrt{1-v^2/c^2}}$, traiter un exercice d’application en explicitant les données, la formule choisie, les étapes intermédiaires et le contrôle final du résultat.
3. Cas limite ou contre-exemple : modifier une hypothèse du cours sur **Temps et relativité restreinte**, puis montrer ce qui reste vrai, ce qui cesse d’être vrai et pourquoi.
4. Justification conceptuelle : rédiger un court argument expliquant pourquoi $\Delta t=\gamma\Delta\tau$ et $\gamma=\frac{1}{\sqrt{1-v^2/c^2}}$ traduit bien la structure mathématique ou physique étudiée dans **Temps et relativité restreinte**.
5. Préparation de la suite : résumer ce qu’il faut savoir refaire sans aide sur **Temps et relativité restreinte** avant de passer à la notion suivante du parcours **relativité restreinte**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\Delta t=\gamma\Delta\tau$ et $\gamma=\frac{1}{\sqrt{1-v^2/c^2}}$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Temps et relativité restreinte** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Temps et relativité restreinte**.
4. Correction attendue pour la justification conceptuelle : il faut montrer que les formules du cours ne sont pas de simples recettes, mais l’expression d’une définition, d’une structure, d’une conservation ou d’une transformation propre à **Temps et relativité restreinte**.
5. La notion **Temps et relativité restreinte** est maîtrisée pour la suite si l’on peut traiter une application directe sans modèle, repérer les hypothèses indispensables et expliquer clairement en quoi cette notion sert d’outil pour le reste du parcours **relativité restreinte**.

## Ressources associées

- Cours textuel : [Cours lycée — La relativité restreinte](https://www.prof-tc.fr/Lycee/file/Terminale%20S/Specifique/08%20-%20Temps%20et%20relativite%20restreinte/Cours%20-%20TP%20-%20Exercices/Cours%20-%20La%20relativit%C3%A9%20restreinte.pdf)
- Vidéo explicative : [Relativité du temps, transformation de Lorentz, durée propre](https://www.youtube.com/watch?v=Uuyc8O21eUA)

[Retour au sommaire](README.md)
