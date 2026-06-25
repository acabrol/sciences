# Trigonométrie et géométrie

**Parcours :** relativité générale
**Niveau :** Lycée
**Position :** 6/30

> Angles, distances, projections, cercles, sphères. Utile pour la géométrie, les orbites et les coordonnées sphériques.

## Objectifs

- Comprendre la notion **Trigonométrie et géométrie** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\cos^2\theta+\sin^2\theta=1$
- $ds^2=dr^2+r^2d\theta^2$

$\theta$ est un angle ; $\sin$ et $\cos$ sont les fonctions trigonométriques. $ds$ est une distance infinitésimale, $dr$ une petite variation radiale et $d\theta$ une petite variation angulaire. $ds^2=dr^2+r^2d\theta^2$ est la métrique euclidienne du plan en coordonnées polaires.

## Sens de la notion

**Idée centrale — Trigonométrie et géométrie.** Angles, distances, projections, cercles, sphères. Utile pour la géométrie, les orbites et les coordonnées sphériques.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Trigonométrie et géométrie** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\cos^2\theta+\sin^2\theta=1
$$
$$
ds^2=dr^2+r^2d\theta^2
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

<!-- schema:geometrie/angles_equivalents.png -->
![Angles équivalents sur le cercle](../assets/schemas/geometrie/angles_equivalents.png)

*Les angles θ et θ+360° — ou θ+2π radians — aboutissent au même point du cercle : ils ont donc les mêmes sinus et cosinus.*

<!-- schema:geometrie/triangle_trigonometrie.png -->
![Triangle rectangle et rapports trigonométriques](../assets/schemas/geometrie/triangle_trigonometrie.png)

*Par rapport à l’angle θ placé en A : cos θ=adjacent/hypoténuse, sin θ=opposé/hypoténuse et tan θ=opposé/adjacent.*

Sur un cercle de rayon constant $r$, $dr=0$, donc $ds=r\,d\theta$. Pour $r=2\,\mathrm m$ et $d\theta=0{,}1$ rad, la longueur d’arc vaut $0{,}2\,\mathrm m$.

<!-- experience:eratosthene-terre -->
## Expérience clé — Mesure de la circonférence terrestre par Ératosthène

![Schéma — Mesure de la circonférence terrestre par Ératosthène](../assets/schemas/experiences/eratosthene.png)

| Élément | Description |
|---|---|
| **Expérimentateurs** | Ératosthène de Cyrène ; méthode conservée dans un récit simplifié de Cléomède |
| **Date et lieu** | vers 240 av. J.-C., Alexandrie et Syène dans l’Égypte ptolémaïque |
| **Question testée** | Peut-on mesurer la taille de la Terre sans en faire le tour ? |
| **Dispositif** | Au solstice d’été, on compare l’ombre d’un gnomon à Alexandrie avec l’absence presque totale d’ombre à Syène. La distance entre les villes est estimée par les mesures terrestres. |
| **Résultat obtenu** | L’angle d’environ 7,2° représente approximativement 1/50 d’un tour. Ératosthène multiplie donc la distance Alexandrie–Syène par environ 50. |
| **Portée scientifique** | La rotondité de la Terre était déjà admise par des savants grecs ; l’innovation est une mesure quantitative de sa circonférence à partir de géométrie et d’observations simples. |

### Questions et problèmes soulevés

- Quelle longueur exacte représentait le stade utilisé dans le résultat transmis ?
- Comment corriger le fait que les villes ne sont pas exactement sur le même méridien ?

**Sources :** [Méthode transmise par Cléomède](https://en.wikipedia.org/wiki/Earth%27s_circumference#Eratosthenes)
<!-- voix-historique:euclide-pythagore -->
## Voix historique — Euclide

**Texte :** *Éléments, livre I, proposition 47* (vers 300 av. J.-C.)

> « Dans les triangles rectangles, le carré du côté opposé à l’angle droit est égal aux carrés des côtés qui le contiennent. »

*Traduction française de l’énoncé transmis par Euclide.*

### La question simple

Comment calculer une distance oblique à partir de deux déplacements perpendiculaires ?

### Le raisonnement, étape par étape

1. On construit un carré sur chacun des trois côtés du triangle rectangle.
2. La démonstration compare les aires par découpages et égalités de triangles.
3. L’aire du carré de l’hypoténuse est la somme des deux autres, donc $c^2=a^2+b^2$.

### Ce qu’il faut retenir

Le théorème est traditionnellement associé à Pythagore, mais des relations numériques étaient connues plus tôt ; la démonstration classique conservée est celle des Éléments.

**Source :** [Euclide, Elements I.47](https://mathcs.clarku.edu/~djoyce/java/elements/bookI/propI47.html)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\cos^2\theta+\sin^2\theta=1$ et $ds^2=dr^2+r^2d\theta^2$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Trigonométrie et géométrie**.
2. Application directe : construire un exemple très simple où la notion **Trigonométrie et géométrie** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Trigonométrie et géométrie** sont indispensables pour la notion suivante du parcours **relativité générale**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\cos^2\theta+\sin^2\theta=1$ et $ds^2=dr^2+r^2d\theta^2$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Trigonométrie et géométrie** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Trigonométrie et géométrie**.
4. La notion **Trigonométrie et géométrie** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Khan Academy — Trigonométrie](https://fr.khanacademy.org/math/trigonometry)
- Vidéo explicative : [Yvan Monka — Trigonométrie](https://www.youtube.com/@YMONKA)

[Retour au sommaire](README.md)
