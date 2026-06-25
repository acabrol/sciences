# Mécanique classique

**Parcours :** relativité générale
**Niveau :** Lycée
**Position :** 8/30

> Position, vitesse, accélération, forces, énergie, quantité de mouvement, lois de Newton. Cadre historique que la relativité générale remplace pour la gravitation.

## Objectifs

- Comprendre la notion **Mécanique classique** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $\vec v=\frac{d\vec r}{dt}$
- $\vec F=m\vec a$
- $E=\frac12mv^2+V(\vec r)$

$\vec r$ est la position, $\vec v=d\vec r/dt$ la vitesse, $\vec F$ la force, $m$ la masse et $\vec a$ l’accélération. $E$ est l’énergie mécanique, $\frac12mv^2$ l’énergie cinétique et $V(\vec r)$ l’énergie potentielle dépendant de la position.

## Sens de la notion

**Idée centrale — Mécanique classique.** Position, vitesse, accélération, forces, énergie, quantité de mouvement, lois de Newton. Cadre historique que la relativité générale remplace pour la gravitation.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Mécanique classique** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
\vec v=\frac{d\vec r}{dt}
$$
$$
\vec F=m\vec a
$$
$$
E=\frac12mv^2+V(\vec r)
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

<!-- schema:physique/bilan_forces.png -->
![Bilan des forces sur un bloc](../assets/schemas/physique/bilan_forces.png)

*Chaque force est représentée par un vecteur appliqué au système. Leur somme vectorielle détermine l’accélération selon la relation ΣF=m a.*

<!-- graphique:relativite_generale/trajectoire_acceleree.png -->
![Position, vitesse et accélération](../assets/cours/relativite_generale/trajectoire_acceleree.png)

*Les dérivations successives donnent vitesse puis accélération. Courbes : bleu — x=t²; rouge — v=2t; vert — a=2.*

Pour $\vec r(t)=(t^2,0)$, $\vec v=(2t,0)$ et $\vec a=(2,0)$. Une masse de $3\,\mathrm{kg}$ nécessite alors la force constante $\vec F=(6,0)\,\mathrm N$.

<!-- voix-historique:newton-loi-inertie -->
## Voix historique — Isaac Newton

**Texte :** *Principes mathématiques de la philosophie naturelle, loi I* (1687)

> « Tout corps persévère dans son état de repos ou de mouvement uniforme en ligne droite. »

*Traduction française de la première loi.*

### La question simple

Que fait un corps lorsqu’aucune force résultante ne le contraint à changer son mouvement ?

### Le raisonnement, étape par étape

1. Le repos n’est pas un état physiquement privilégié par rapport au mouvement uniforme.
2. Une force n’est pas nécessaire pour entretenir une vitesse constante.
3. Une force résultante est nécessaire seulement pour modifier le vecteur vitesse.

### Ce qu’il faut retenir

La question correcte n’est plus « qu’est-ce qui maintient le mouvement ? », mais « qu’est-ce qui produit son changement ? »

**Source :** [Principia, lois du mouvement](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/Axioms,_or_Laws_of_Motion)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $\vec v=\frac{d\vec r}{dt}$ et $\vec F=m\vec a$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Mécanique classique**.
2. Application directe : construire un exemple très simple où la notion **Mécanique classique** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Mécanique classique** sont indispensables pour la notion suivante du parcours **relativité générale**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $\vec v=\frac{d\vec r}{dt}$ et $\vec F=m\vec a$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Mécanique classique** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Mécanique classique**.
4. La notion **Mécanique classique** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Khan Academy — Physique : mouvement](https://fr.khanacademy.org/science/physics/one-dimensional-motion)
- Vidéo explicative : [Khan Academy — Mécanique classique](https://fr.khanacademy.org/science/physics)

[Retour au sommaire](README.md)
