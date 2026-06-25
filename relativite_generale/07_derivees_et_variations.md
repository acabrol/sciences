# Dérivées et variations

**Parcours :** relativité générale
**Niveau :** Lycée
**Position :** 7/30

> Comprendre la dérivée comme variation instantanée. Indispensable pour vitesse, accélération, trajectoires et champs.

## Objectifs

- Comprendre la notion **Dérivées et variations** avec le formalisme nécessaire pour progresser vers relativité générale.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$
- $v=\frac{dx}{dt}$
- $a=\frac{dv}{dt}$

$f'(x)$ est la dérivée de la fonction $f$ ; $h\to0$ indique que l’accroissement $h$ tend vers zéro. $x$ est la position, $t$ le temps, $v=dx/dt$ la vitesse et $a=dv/dt$ l’accélération.

## Sens de la notion

**Idée centrale — Dérivées et variations.** Comprendre la dérivée comme variation instantanée. Indispensable pour vitesse, accélération, trajectoires et champs.

La dérivée est une pente locale ou un taux de variation instantané. Ainsi, dériver une position donne une vitesse et dériver une vitesse donne une accélération. La dérivée ne représente pas l’aire sous une courbe ; cette interprétation appartient à l’intégrale.

## Cours détaillé

La notion **Dérivées et variations** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité générale. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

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
v=\frac{dx}{dt}
$$
$$
a=\frac{dv}{dt}
$$

Ces relations doivent être lues avec leurs hypothèses : linéarité éventuelle, régularité des fonctions, référentiel choisi, approximation non relativiste, espace de Hilbert fixé, topologie donnée ou catégorie sous-jacente.

### 3. Méthode de calcul

| Fonction | Dérivée | Automatisme |
|---|---|---|
| $k$ | $0$ | Une constante ne varie pas. |
| $x^n$ | $nx^{n-1}$ | Descendre l’exposant et retirer $1$. |
| $u+v$ | $u'+v'$ | Dériver terme à terme. |
| $ku$ | $ku'$ | Conserver le facteur constant. |
| $uv$ | $u'v+uv'$ | Appliquer la règle du produit. |
| $u/v$ | $(u'v-uv')/v^2$ | Appliquer la règle du quotient. |
| $u\circ v$ | $(u'\circ v)v'$ | Dériver aussi la fonction intérieure. |
| $\sin x$ | $\cos x$ | Formule usuelle. |
| $\cos x$ | $-\sin x$ | Ne pas oublier le signe moins. |
| $e^x$ | $e^x$ | Formule usuelle. |

Avant de dériver, repérer la structure de la formule. Après le calcul, contrôler les unités : la dérivée par rapport au temps divise l’unité de départ par une seconde.

### 4. Interprétation

Dans le parcours **relativité générale**, cette notion sert de marche intermédiaire. Elle doit être comprise à deux niveaux : le niveau opératoire, où l’on calcule correctement, et le niveau conceptuel, où l’on sait ce que le calcul affirme sur l’objet étudié. Les deux niveaux sont indispensables pour lire les cours avancés.

## Exemple guidé

<!-- graphique:relativite_generale/derivee_carre.png -->
![Fonction carré et sa dérivée](../assets/cours/relativite_generale/derivee_carre.png)

*La dérivée représente la pente locale de la fonction. Courbes : bleu — f(x)=x²; rouge — f'(x)=2x.*

Pour $f(x)=x^2$, la règle des puissances donne $f'(x)=2x$. Pour une chute décrite par $x(t)=x_0+v_0t-\frac12gt^2$ :

$$
v(t)=x'(t)=v_0-gt,\qquad a(t)=v'(t)=-g.
$$

La constante $x_0$ disparaît à la dérivation, $v_0t$ donne $v_0$, et $-\frac12gt^2$ donne $-gt$. La seconde dérivée est l’accélération constante $-g$.

## Erreurs fréquentes

- Utiliser une formule sans vérifier ses hypothèses.
- Mélanger notation intuitive et notation formelle dans le même calcul.
- Oublier les unités, les domaines de définition ou les conditions aux limites.
- Confondre objet géométrique ou physique et représentation dans une base ou un repère.
- Lire une égalité symbolique sans préciser le type des deux membres.

## Exercices

1. Dictionnaire de notations : reprendre $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$ et $v=\frac{dx}{dt}$ et, pour chaque symbole, préciser sa nature, son domaine de définition et son rôle dans la notion **Dérivées et variations**.
2. Application directe : construire un exemple très simple où la notion **Dérivées et variations** intervient, effectuer le calcul ou le raisonnement pas à pas, puis vérifier que le résultat est cohérent avec les hypothèses du cours.
3. Diagnostic d’erreur : un élève confond deux objets de même notation, oublie une hypothèse ou applique une formule trop vite. Expliquer précisément où se situe l’erreur et réécrire la solution correcte.
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Dérivées et variations** sont indispensables pour la notion suivante du parcours **relativité générale**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$ et $v=\frac{dx}{dt}$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Dérivées et variations** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Dérivées et variations**.
4. La notion **Dérivées et variations** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Khan Academy — Dérivées](https://fr.khanacademy.org/math/differential-calculus)
- Vidéo explicative : [Yvan Monka — Dérivation](https://www.youtube.com/@YMONKA)

[Retour au sommaire](README.md)
