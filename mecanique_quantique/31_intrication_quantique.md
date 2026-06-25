# Intrication quantique

**Parcours :** mécanique quantique
**Niveau :** Master 1 / Master 2
**Position :** 31/36

> États composites, produit tensoriel, états intriqués, inégalités de Bell, non-localité. Notion centrale pour l’information quantique.

## Objectifs

- Comprendre la notion **Intrication quantique** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $|\psi\rangle\in\mathcal H_A\otimes\mathcal H_B$
- $|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}$
- $S(\rho)=-\mathrm{Tr}(\rho\log\rho)$

$\mathcal H_A,\mathcal H_B$ sont les espaces de Hilbert des systèmes $A,B$ et $\otimes$ leur produit tensoriel. $|\Phi^+\rangle$ est un état de Bell ; $|00\rangle,|11\rangle$ sont des états de base composés. $\rho$ est une matrice densité, $\mathrm{Tr}$ la trace et $S(\rho)$ l’entropie de von Neumann.

## Sens de la notion

**Idée centrale — Intrication quantique.** États composites, produit tensoriel, états intriqués, inégalités de Bell, non-localité. Notion centrale pour l’information quantique.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Intrication quantique** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
|\psi\rangle\in\mathcal H_A\otimes\mathcal H_B
$$
$$
|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}
$$
$$
S(\rho)=-\mathrm{Tr}(\rho\log\rho)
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

<!-- schema:experiences/test_bell.png -->
![Test optique des inégalités de Bell](../assets/schemas/experiences/test_bell.png)

*Une source émet des photons intriqués vers deux analyseurs orientables. Les coïncidences mesurées pour plusieurs angles sont comparées aux bornes des théories locales.*

<!-- schema:physique/paire_intriquee.png -->
![Mesures sur une paire intriquée](../assets/schemas/physique/paire_intriquee.png)

*Chaque mesure locale est aléatoire, mais les deux séries de résultats présentent des corrélations déterminées par l’état global et les axes de mesure.*

<!-- graphique:mecanique_quantique/correlations_bell.png -->
![Corrélations idéales d’un état de Bell](../assets/cours/mecanique_quantique/correlations_bell.png)

*Les corrélations varient avec l’orientation relative des mesures. Courbes : bleu — corrélation cos(2θ).*

Dans $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$, chaque qubit pris seul donne $0$ ou $1$ au hasard, mais les deux résultats sont toujours identiques. L’état global possède donc une information absente des états locaux.

<!-- experience:aspect-bell -->
## Expérience clé — Test des inégalités de Bell par Alain Aspect

![Schéma — Test des inégalités de Bell par Alain Aspect](../assets/schemas/experiences/test_bell.png)

| Élément | Description |
|---|---|
| **Expérimentateurs** | Alain Aspect, Jean Dalibard, Gérard Roger et collaborateurs |
| **Date et lieu** | 1981–1982, Institut d’optique, Orsay, France |
| **Question testée** | Les corrélations quantiques peuvent-elles être reproduites par une théorie locale à variables cachées ? |
| **Dispositif** | Des paires de photons intriqués sont envoyées vers deux analyseurs éloignés. Dans l’expérience de 1982, les réglages changent pendant le vol des photons. |
| **Résultat obtenu** | Les corrélations violent une inégalité de Bell et suivent les prédictions quantiques. |
| **Portée scientifique** | Une large classe de modèles locaux réalistes est exclue. L’intrication devient une ressource expérimentale pour l’information quantique. |

### Questions et problèmes soulevés

- Comment fermer simultanément toutes les failles expérimentales ?
- Que signifie la non-localité quantique sans permettre de transmettre un signal plus vite que la lumière ?

**Sources :** [Article d’Aspect, Dalibard et Roger](https://doi.org/10.1103/PhysRevLett.49.1804) · [Prix Nobel de physique 2022](https://www.nobelprize.org/prizes/physics/2022/summary/)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $|\psi\rangle\in\mathcal H_A\otimes\mathcal H_B$ et $|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Intrication quantique**.
2. Application avancée : utiliser $|\psi\rangle\in\mathcal H_A\otimes\mathcal H_B$ et $|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}$ dans une situation non triviale en nommant explicitement les objets, les hypothèses et la conclusion obtenue.
3. Exemple et contre-exemple : donner un cas où les hypothèses du cours sont satisfaites et un cas où elles échouent, puis comparer précisément les conséquences pour **Intrication quantique**.
4. Dérivation ou preuve courte : justifier rigoureusement une des relations de référence de **Intrication quantique**, ou au minimum en donner une démonstration guidée et structurée.
5. Articulation dans le parcours : expliquer comment **Intrication quantique** réutilise les notions antérieures du parcours **mécanique quantique** et ce qu’elle apporte de nouveau pour la suite.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $|\psi\rangle\in\mathcal H_A\otimes\mathcal H_B$ et $|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Intrication quantique** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Intrication quantique**.
4. Correction attendue pour la preuve ou la dérivation : la rédaction doit être rigoureuse, avec objets nommés, hypothèses explicites, implications logiques visibles et conclusion reliée à une formule de référence de **Intrication quantique**.
5. La notion **Intrication quantique** est maîtrisée pour la suite si l’on sait passer du calcul au point de vue structurel, construire soi-même un exemple pertinent, repérer immédiatement les hypothèses cachées et réutiliser la notion dans un contexte voisin sans perdre le sens des objets.

## Ressources associées

- Cours textuel : [Emmanuel Humbert — Mécanique quantique pour mathématiciens](https://arxiv.org/abs/1201.3214)
- Vidéo explicative : [Science Étonnante — Intrication quantique](https://www.youtube.com/@ScienceEtonnante/search?query=intrication%20quantique)

[Retour au sommaire](README.md)
