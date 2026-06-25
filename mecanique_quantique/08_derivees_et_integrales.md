# Dérivées et intégrales

**Parcours :** mécanique quantique
**Niveau :** Lycée
**Position :** 8/36

> Comprendre variation instantanée, aire sous une courbe, normalisation et valeurs moyennes.

## Objectifs

- Comprendre la notion **Dérivées et intégrales** avec le formalisme nécessaire pour progresser vers mécanique quantique.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$
- $\int_a^b f(x)\,dx$
- $\langle x\rangle=\int x\rho(x)\,dx$

$f'(x)$ est la dérivée de $f$ et $\lim_{h\to0}$ la limite lorsque l’accroissement $h$ tend vers zéro. $\int_a^b$ est l’intégrale entre $a$ et $b$. $\rho(x)$ est une densité de probabilité et $\langle x\rangle$ la valeur moyenne de $x$ ; les crochets $\langle\ \rangle$ indiquent ici une espérance.

## Sens de la notion

**Idée centrale — Dérivées et intégrales.** Comprendre variation instantanée, aire sous une courbe, normalisation et valeurs moyennes.

La dérivée mesure une pente ou une variation instantanée. L’intégrale cumule les valeurs d’une fonction ; lorsque la fonction est positive, elle correspond géométriquement à l’aire sous la courbe. En mécanique quantique, intégrer une densité de probabilité donne une probabilité totale ou une valeur moyenne.

## Cours détaillé

La notion **Dérivées et intégrales** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en mécanique quantique. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

### 1. Objets fondamentaux

Il faut d’abord identifier les objets manipulés. Selon le contexte, il peut s’agir de nombres, grandeurs avec unités, fonctions, vecteurs, matrices, opérateurs, événements d’espace-temps, champs, ensembles, catégories ou faisceaux. La première question à poser est toujours : quel est le domaine de définition, quel est le codomaine, et quelles transformations sont autorisées ?

Les symboles propres à ce cours sont définis dans la section « Notation et formalisme ». Avant d’utiliser une relation, il faut pouvoir nommer chaque objet, préciser sa nature et lire la relation en français.

### 2. Relations et invariants

Le cœur de la notion est la relation stable entre les objets. Cette relation peut être une proportionnalité, une loi différentielle, une transformation linéaire, une conservation, une condition de recollement ou une invariance géométrique. Dans tous les cas, il faut distinguer ce qui dépend du choix de coordonnées de ce qui reste invariant.

Les formules de référence sont :

$$
f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}
$$
$$
\int_a^b f(x)\,dx
$$
$$
\langle x\rangle=\int x\rho(x)\,dx
$$

Ces relations doivent être lues avec leurs hypothèses : linéarité éventuelle, régularité des fonctions, référentiel choisi, approximation non relativiste, espace de Hilbert fixé, topologie donnée ou catégorie sous-jacente.

### 3. Méthode de calcul

| Fonction $f(x)$ | Dérivée $f'(x)$ | Primitive simple |
|---|---|---|
| $k$ | $0$ | $kx+C$ |
| $x^n$ | $nx^{n-1}$ | $\frac{x^{n+1}}{n+1}+C$, si $n\neq-1$ |
| $e^x$ | $e^x$ | $e^x+C$ |
| $\sin x$ | $\cos x$ | $-\cos x+C$ |
| $\cos x$ | $-\sin x$ | $\sin x+C$ |

Règles complémentaires :

- $(u+v)'=u'+v'$ ;
- $(uv)'=u'v+uv'$ ;
- $\int_a^b f(x)\,dx=F(b)-F(a)$ si $F'=f$ ;
- une densité de probabilité doit vérifier $\rho(x)\ge0$ et $\int\rho(x)\,dx=1$.

La constante $C$ apparaît dans une primitive parce que toutes les constantes ont une dérivée nulle.

### 4. Interprétation

Dans le parcours **mécanique quantique**, cette notion sert de marche intermédiaire. Elle doit être comprise à deux niveaux : le niveau opératoire, où l’on calcule correctement, et le niveau conceptuel, où l’on sait ce que le calcul affirme sur l’objet étudié. Les deux niveaux sont indispensables pour lire les cours avancés.

## Exemple guidé

<!-- schema:analyse/aire_sous_courbe.png -->
![Aire sous une courbe et intégrale](../assets/schemas/analyse/aire_sous_courbe.png)

*L’intégrale entre deux bornes additionne des bandes très fines. Pour une fonction positive, elle représente l’aire située entre la courbe et l’axe horizontal.*

<!-- graphique:mecanique_quantique/derivee_integrale.png -->
![Dérivée et primitive de x²](../assets/cours/mecanique_quantique/derivee_integrale.png)

*La dérivée mesure une pente et la primitive inverse la dérivation. Courbes : bleu — f=x²; rouge — f'=2x; vert — F=x³/3.*

Pour $f(x)=x^2$, on obtient $f'(x)=2x$. Inversement, une primitive de $2x$ est $x^2+C$.

Calculons ensuite :

$$
\int_0^2 x\,dx=\left[\frac{x^2}{2}\right]_0^2=2.
$$

Enfin, pour une densité uniforme sur $[0,1]$, $\rho(x)=1$ :

$$
\langle x\rangle=\int_0^1x\rho(x)\,dx
=\int_0^1x\,dx=\frac12.
$$

La position moyenne est donc le milieu de l’intervalle.

<!-- voix-historique:archimede-cercle -->
## Voix historique — Archimède

**Texte :** *De la mesure du cercle, proposition I* (IIIe siècle av. J.-C.)

> « Tout cercle est égal à un triangle rectangle ayant pour côtés le rayon et la circonférence. »

*Traduction française condensée de la proposition d’Archimède.*

### La question simple

Comment déterminer exactement une aire courbe avec des outils géométriques ?

### Le raisonnement, étape par étape

1. Archimède encadre le disque par des polygones inscrits et circonscrits.
2. En augmentant le nombre de côtés, les écarts d’aire deviennent aussi petits qu’on le souhaite.
3. Le disque a donc l’aire du triangle de base $2\pi r$ et de hauteur $r$, soit $\pi r^2$.

### Ce qu’il faut retenir

La méthode d’exhaustion préfigure l’idée de limite et d’intégrale : approcher une forme continue par une suite de formes simples dont on sait calculer l’aire.

**Source :** [Archimède, Measurement of a Circle](https://web.archive.org/web/20210411070836/https://www.math.ubc.ca/~cass/archimedes/circle.html)
## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$ et $\int_a^b f(x)\,dx$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Dérivées et intégrales**.
2. Application directe : construire un exemple très simple où la notion **Dérivées et intégrales** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Dérivées et intégrales** sont indispensables pour la notion suivante du parcours **mécanique quantique**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$ et $\int_a^b f(x)\,dx$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Dérivées et intégrales** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Dérivées et intégrales**.
4. La notion **Dérivées et intégrales** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Khan Academy — Dérivées](https://fr.khanacademy.org/math/differential-calculus)
- Vidéo explicative : [Yvan Monka — Dérivation](https://www.youtube.com/@YMONKA/search?query=d%C3%A9rivation)

[Retour au sommaire](README.md)
