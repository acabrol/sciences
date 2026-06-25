# Gravitation newtonienne

**Parcours :** relativité générale
**Niveau :** Lycée
**Position :** 9/30

> Force gravitationnelle, champ gravitationnel, orbites, chute libre. Base de comparaison avec la géométrisation de la gravité.

## Objectifs

- Comprendre la notion **Gravitation newtonienne** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\vec F=-G\frac{Mm}{r^2}\hat r$
- $\Phi=-\frac{GM}{r}$
- $\vec g=-\nabla\Phi$

$\vec F$ est la force gravitationnelle, $G$ la constante de gravitation, $M,m$ les masses, $r$ leur distance et $\hat r$ le vecteur unitaire radial ; le signe $-$ indique une attraction. $\Phi$ est le potentiel gravitationnel, $\vec g$ le champ de gravité et $\nabla$ l’opérateur gradient.

## Sens de la notion

**Idée centrale — Gravitation newtonienne.** Force gravitationnelle, champ gravitationnel, orbites, chute libre. Base de comparaison avec la géométrisation de la gravité.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Gravitation newtonienne** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\vec F=-G\frac{Mm}{r^2}\hat r
$$
$$
\Phi=-\frac{GM}{r}
$$
$$
\vec g=-\nabla\Phi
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

<!-- schema:experiences/cavendish.png -->
![Balance de torsion de Michell–Cavendish](../assets/schemas/experiences/cavendish.png)

*L’attraction entre grandes et petites masses fait tourner la barre et tord le fil. L’angle mesuré donne accès à une force gravitationnelle extrêmement faible.*

<!-- schema:physique/orbite_gravitation.png -->
![Vitesse tangentielle et force gravitationnelle](../assets/schemas/physique/orbite_gravitation.png)

*La vitesse est tangentielle à l’orbite tandis que la gravitation pointe vers la masse centrale. Cette accélération centripète courbe continuellement la trajectoire.*

<!-- graphique:relativite_generale/potentiel_gravitationnel.png -->
![Potentiel gravitationnel relatif](../assets/cours/relativite_generale/potentiel_gravitationnel.png)

*Le potentiel tend vers zéro loin de la masse. Courbes : bleu — Φ=-1/r.*

Si la distance à une masse centrale double, $F=GMm/r^2$ est divisée par $4$ et $\Phi=-GM/r$ par $2$. Le signe négatif du potentiel traduit l’état lié et le caractère attractif de la gravitation.

<!-- voix-historique:newton-meme-cause -->
## Voix historique — Isaac Newton

**Texte :** *Principia, règles du raisonnement en philosophie* (1726)

> « Aux mêmes effets naturels, il faut, autant que possible, assigner les mêmes causes. »

*Traduction française de la deuxième règle.*

### La question simple

La chute d’une pomme, le mouvement de la Lune et les orbites planétaires peuvent-ils relever d’une seule cause ?

### Le raisonnement, étape par étape

1. La chute terrestre et l’accélération centripète de la Lune sont comparées.
2. Une force diminuant comme $1/r^2$ explique les lois orbitales de Kepler.
3. La même gravitation est appliquée aux objets terrestres et célestes.

### Ce qu’il faut retenir

L’unification newtonienne remplace deux mondes séparés — la Terre et le ciel — par une même loi quantitative.

**Source :** [Principia, Rules of Reasoning](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/BookIII-Rules)
<!-- experience:cavendish-densite-terre -->
## Expérience clé — Expérience de Michell–Cavendish

![Schéma — Expérience de Michell–Cavendish](../assets/schemas/experiences/cavendish.png)

| Élément | Description |
|---|---|
| **Expérimentateurs** | appareil conçu par John Michell ; expérience réalisée par Henry Cavendish |
| **Date et lieu** | 1797–1798, maison-laboratoire de Cavendish à Clapham Common, Londres |
| **Question testée** | La faible attraction gravitationnelle entre des masses de laboratoire est-elle mesurable, et permet-elle de déterminer la densité moyenne de la Terre ? |
| **Dispositif** | Deux petites masses sont fixées à une barre suspendue par un fil de torsion. Deux grandes masses de plomb les attirent et font tourner très légèrement la barre. |
| **Résultat obtenu** | Cavendish obtient une densité moyenne terrestre proche de la valeur moderne. En notation actuelle, ses données permettent aussi de déduire une valeur de la constante $G$. |
| **Portée scientifique** | La gravitation devient mesurable entre objets ordinaires. Il faut toutefois éviter l’anachronisme : Cavendish présente son but comme « déterminer la densité de la Terre ». |

### Questions et problèmes soulevés

- Pourquoi $G$ reste-t-elle aujourd’hui l’une des constantes fondamentales les moins précisément connues ?
- Comment isoler une force gravitationnelle minuscule des vibrations, courants d’air et effets électriques ?

**Sources :** [Cavendish, article original de 1798](https://doi.org/10.1098/rstl.1798.0022)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\vec F=-G\frac{Mm}{r^2}\hat r$ et $\Phi=-\frac{GM}{r}$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Gravitation newtonienne**.
2. Application directe : construire un exemple très simple où la notion **Gravitation newtonienne** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Gravitation newtonienne** sont indispensables pour la notion suivante du parcours **relativité générale**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\vec F=-G\frac{Mm}{r^2}\hat r$ et $\Phi=-\frac{GM}{r}$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Gravitation newtonienne** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Gravitation newtonienne**.
4. La notion **Gravitation newtonienne** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Khan Academy — Gravitation](https://fr.khanacademy.org/science/physics/centripetal-force-and-gravitation)
- Vidéo explicative : [CEA — Relativité générale et restreinte, Roland Lehoucq](https://www.cea.fr/multimedia/Pages/videos/culture-scientifique/physique-chimie/relativite-generale-et-restreinte.aspx)

[Retour au sommaire](README.md)
