# Lumière et photons

**Parcours :** mécanique quantique
**Niveau :** Lycée / Terminale
**Position :** 12/36

> Comprendre le modèle ondulatoire et corpusculaire de la lumière, l’effet photoélectrique et l’énergie des photons.

## Objectifs

- Comprendre la notion **Lumière et photons** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $E=h\nu=\hbar\omega$
- $p=\frac{h}{\lambda}$
- $\phi_{sortie}=h\nu-W$

$E$ est l’énergie d’un photon, $h$ la constante de Planck, $\hbar=h/(2\pi)$ la constante réduite, $\nu$ la fréquence et $\omega=2\pi\nu$ la pulsation. $p$ est la quantité de mouvement et $\lambda$ la longueur d’onde. Dans l’effet photoélectrique, $\phi_{sortie}$ est l’énergie cinétique de sortie et $W$ le travail d’extraction.

## Sens de la notion

**Idée centrale — Lumière et photons.** Comprendre le modèle ondulatoire et corpusculaire de la lumière, l’effet photoélectrique et l’énergie des photons.

Une notion ne se réduit pas à sa formule : la formule est une écriture compacte de relations entre des objets. Comprendre la notion consiste à savoir ce qu’elle représente, dans quelles situations elle s’applique, ce qui varie, ce qui reste fixe et comment interpréter le résultat obtenu.

## Cours détaillé

La notion **Lumière et photons** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
E=h\nu=\hbar\omega
$$
$$
p=\frac{h}{\lambda}
$$
$$
\phi_{sortie}=h\nu-W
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

<!-- schema:physique/effet_photoelectrique.png -->
![Effet photoélectrique](../assets/schemas/physique/effet_photoelectrique.png)

*Un photon transfère son énergie hν à un électron. L’électron ne sort que si cette énergie dépasse le travail d’extraction du métal.*

<!-- graphique:mecanique_quantique/energie_longueur_onde.png -->
![Énergie du photon en fonction de λ](../assets/cours/mecanique_quantique/energie_longueur_onde.png)

*Les petites longueurs d’onde correspondent aux grandes énergies. Courbes : bleu — E≈1240/λ.*

Pour $\lambda=500\,\mathrm{nm}$, $E=hc/\lambda\approx3{,}98\times10^{-19}\,\mathrm J\approx2{,}48\,\mathrm{eV}$. Si le travail d’extraction vaut $2\,\mathrm{eV}$, l’électron sort avec environ $0{,}48\,\mathrm{eV}$.

<!-- experience:millikan-photoelectrique -->
## Expérience clé — Mesure précise de l’effet photoélectrique

![Schéma — Mesure précise de l’effet photoélectrique](../assets/schemas/physique/effet_photoelectrique.png)

| Élément | Description |
|---|---|
| **Expérimentateurs** | Robert A. Millikan |
| **Date et lieu** | expériences de 1912 à 1915, Ryerson Laboratory, Université de Chicago ; publication en 1916 |
| **Question testée** | L’énergie maximale des électrons émis dépend-elle de l’intensité lumineuse ou de la fréquence ? |
| **Dispositif** | Une surface métallique propre est éclairée à plusieurs fréquences. Une tension d’arrêt mesure l’énergie cinétique maximale des électrons émis. |
| **Résultat obtenu** | La tension d’arrêt varie linéairement avec la fréquence selon $eV_s=h\nu-W$. L’intensité change surtout le nombre d’électrons, pas leur énergie maximale. |
| **Portée scientifique** | L’expérience confirme quantitativement l’équation d’Einstein et mesure la constante de Planck. |

### Questions et problèmes soulevés

- Pourquoi l’énergie lumineuse est-elle échangée par quanta ?
- Comment la nature ondulatoire de la lumière coexiste-t-elle avec les photons ?

**Sources :** [Article de Millikan](https://doi.org/10.1103/PhysRev.7.355)
<!-- voix-historique:newton-question-lumiere -->
## Voix historique — Isaac Newton

**Texte :** *Opticks, Query 29* (1704)

> « Les rayons de lumière ne sont-ils pas de très petits corps émis par les substances brillantes ? »

*Traduction française condensée d’une question de l’Opticks.*

### La question simple

La lumière doit-elle être pensée comme une onde, comme un flux de corpuscules, ou autrement ?

### Le raisonnement, étape par étape

1. Newton formule ses interrogations sous forme de « Queries » plutôt que de conclusions définitives.
2. Les interférences imposeront ensuite une description ondulatoire.
3. L’effet photoélectrique et les photons réintroduiront une granularité sans revenir simplement aux corpuscules classiques.

### Ce qu’il faut retenir

La question de Newton reste féconde parce que la théorie quantique ne choisit pas une image classique unique : elle associe propagation ondulatoire et détection quantifiée.

**Source :** [Newton, Opticks, Query 29](https://en.wikisource.org/wiki/Opticks_(1704)/Queries)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $E=h\nu=\hbar\omega$ et $p=\frac{h}{\lambda}$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Lumière et photons**.
2. Application directe : construire un exemple très simple où la notion **Lumière et photons** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Lumière et photons** sont indispensables pour la notion suivante du parcours **mécanique quantique**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $E=h\nu=\hbar\omega$ et $p=\frac{h}{\lambda}$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Lumière et photons** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Lumière et photons**.
4. La notion **Lumière et photons** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Khan Academy — Quantum physics](https://www.khanacademy.org/science/grade-12-physics-snc-aligned/xe5ce5527f6f71ade%3Aquantum-physics)
- Vidéo explicative : [CEA — Introduction à la physique quantique, Roland Lehoucq](https://www.youtube.com/watch?v=uqceIB-VHUk)

[Retour au sommaire](README.md)
