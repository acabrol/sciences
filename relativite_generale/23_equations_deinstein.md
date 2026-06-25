# Équations d’Einstein

**Parcours :** relativité générale
**Niveau :** Master 1
**Position :** 23/30

> Relier géométrie de l’espace-temps et contenu en matière-énergie : $G_{\mu\nu} = 8\pi G T_{\mu\nu}/c^4$.

## Objectifs

- Comprendre la notion **Équations d’Einstein** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}$
- $G_{\mu\nu}=R_{\mu\nu}-\frac12Rg_{\mu\nu}$
- $\nabla_\mu T^{\mu\nu}=0$

$G_{\mu\nu}$ est le tenseur d’Einstein, $G$ sans indices la constante gravitationnelle, $c$ la vitesse de la lumière et $T_{\mu\nu}$ le tenseur énergie-impulsion. $R_{\mu\nu}$ est le tenseur de Ricci, $R$ la courbure scalaire et $g_{\mu\nu}$ la métrique. $\nabla_\mu T^{\mu\nu}=0$ exprime la conservation locale ; les indices répétés sont sommés.

## Sens de la notion

**Idée centrale — Équations d’Einstein.** Relier géométrie de l’espace-temps et contenu en matière-énergie : $G_{\mu\nu} = 8\pi G T_{\mu\nu}/c^4$.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Schéma conceptuel

<!-- mermaid:geometrie-vers-einstein -->
```mermaid
flowchart LR
    G["Metrique g"] --> C["Connexion Gamma"]
    C --> R["Courbure de Riemann"]
    R --> E["Tenseur d Einstein"]
    T["Matiere-energie T"] --> EQ["Equation d Einstein"]
    E --> EQ
```

*La métrique détermine la connexion puis la courbure, reliée au contenu matériel.*

## Cours détaillé

La notion **Équations d’Einstein** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}
$$
$$
G_{\mu\nu}=R_{\mu\nu}-\frac12Rg_{\mu\nu}
$$
$$
\nabla_\mu T^{\mu\nu}=0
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

Dans le vide, $T_{\mu\nu}=0$, donc les équations imposent $G_{\mu\nu}=0$. Cela ne signifie pas forcément que l’espace-temps est plat : la solution de Schwarzschild possède de la courbure hors de la matière centrale.

<!-- voix-historique:einstein-chute-libre -->
## Voix historique — Albert Einstein

**Texte :** *Idée fondatrice du principe d’équivalence* (1907)

> « Pour l’observateur en chute libre, il n’existe pas de champ gravitationnel. »

*Traduction française condensée du raisonnement de 1907.*

### La question simple

Pourquoi une personne qui tombe avec son laboratoire ne ressent-elle plus son propre poids ?

### Le raisonnement, étape par étape

1. Tous les objets du petit laboratoire acquièrent localement la même accélération.
2. Ils restent donc au repos les uns par rapport aux autres pendant la chute.
3. L’effet local de la gravitation ressemble à la disparition du champ dans un référentiel accéléré.

### Ce qu’il faut retenir

Einstein transforme une observation simple — l’apesanteur en chute libre — en indice que la gravitation doit être décrite par la géométrie de l’espace-temps.

**Source :** [Einstein Papers Project, principe d’équivalence](https://einsteinpapers.press.princeton.edu/vol2-trans/224)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}$ et $G_{\mu\nu}=R_{\mu\nu}-\frac12Rg_{\mu\nu}$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Équations d’Einstein**.
2. Application avancée : utiliser $G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}$ et $G_{\mu\nu}=R_{\mu\nu}-\frac12Rg_{\mu\nu}$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Équations d’Einstein**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Équations d’Einstein**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Équations d’Einstein** réutilise les notions antérieures du parcours **relativité générale** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}$ et $G_{\mu\nu}=R_{\mu\nu}-\frac12Rg_{\mu\nu}$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Équations d’Einstein** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Équations d’Einstein**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Équations d’Einstein**.
5. La notion **Équations d’Einstein** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [IAP — Introduction à la relativité générale](https://www2.iap.fr/users/blanchet/images/coursRG.pdf)
- Vidéo explicative : [Playlist — La relativité générale d’Einstein](https://www.youtube.com/playlist?list=PLtzmb84AoqRQcFJb4RFVg9SspqJLpe63j)

[Retour au sommaire](README.md)
