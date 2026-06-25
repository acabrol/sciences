# Dérivées et variations

**Parcours :** relativité restreinte
**Niveau :** Lycée
**Position :** 7/27

> Comprendre la dérivée comme taux de variation instantané. Indispensable pour passer de la position à la vitesse puis à l’accélération.

## Objectifs

- Comprendre la notion **Dérivées et variations** avec le formalisme nécessaire pour progresser vers relativité restreinte.
- Savoir reconnaître les objets mathématiques ou physiques utilisés dans les équations.
- Passer d’une intuition géométrique ou expérimentale à une écriture symbolique correcte.
- Résoudre des exercices courts sans perdre les unités, les hypothèses ou le domaine de validité.

## Notation et formalisme

- $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$
- $v=\frac{dx}{dt}$
- $a=\frac{dv}{dt}$

$f$ est une fonction, $x$ sa variable et $f'(x)$ sa dérivée. $\lim_{h\to0}$ signifie que l’on étudie le quotient lorsque l’accroissement $h$ tend vers zéro. $dx/dt$ est le taux de variation de la position $x$ par rapport au temps $t$ : c’est la vitesse $v$. De même, $a=dv/dt$ est l’accélération.

## Sens de la notion

**Idée centrale — Dérivées et variations.** Comprendre la dérivée comme taux de variation instantané. Indispensable pour passer de la position à la vitesse puis à l’accélération.

Géométriquement, $f'(x)$ est la pente de la tangente à la courbe au point d’abscisse $x$. Physiquement, elle indique à quelle vitesse la grandeur $f$ change lorsque $x$ varie. Elle ne mesure pas l’aire sous la courbe : cette aire est décrite par une intégrale.

## Schéma conceptuel

<!-- mermaid:position-vitesse-acceleration -->
```mermaid
flowchart LR
    X["Position x(t)"] -->|derivee par rapport au temps| V["Vitesse v(t)"]
    V -->|derivee par rapport au temps| A["Acceleration a(t)"]
```

*Deux dérivations successives relient position, vitesse et accélération.*

## Cours détaillé

La notion **Dérivées et variations** intervient ici parce qu’elle fournit un langage de base pour exprimer précisément les phénomènes étudiés en relativité restreinte. Une notion scientifique n’est pas seulement une définition : elle fixe des objets, des règles de calcul, des invariants et des conditions d’utilisation.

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

La dérivation transforme une fonction de départ en une nouvelle fonction qui mesure sa variation instantanée. Il faut reconnaître la forme de la fonction avant d’appliquer une règle.

| Fonction $f(x)$ | Dérivée $f'(x)$ | Règle à retenir |
|---|---|---|
| $k$ | $0$ | La dérivée d’une constante est nulle. |
| $x$ | $1$ | La fonction identité varie à vitesse constante. |
| $x^n$ | $nx^{n-1}$ | On descend l’exposant, puis on lui retire $1$. |
| $u(x)+v(x)$ | $u'(x)+v'(x)$ | On dérive chaque terme séparément. |
| $k\,u(x)$ | $k\,u'(x)$ | Une constante multiplicative reste devant. |
| $u(x)v(x)$ | $u'(x)v(x)+u(x)v'(x)$ | Règle du produit. |
| $\frac{u(x)}{v(x)}$ | $\frac{u'v-uv'}{v^2}$ | Règle du quotient, avec $v(x)\neq0$. |
| $u(v(x))$ | $u'(v(x))v'(x)$ | Règle de la fonction composée. |
| $\sin x$ | $\cos x$ | Dérivée du sinus. |
| $\cos x$ | $-\sin x$ | Dérivée du cosinus. |
| $e^x$ | $e^x$ | L’exponentielle est sa propre dérivée. |

Automatisme de calcul :

1. Identifier les sommes, produits, quotients et compositions.
2. Choisir la règle correspondant à la structure extérieure.
3. Dériver les fonctions intérieures.
4. Simplifier sans perdre de facteur.
5. Vérifier le résultat sur un cas simple ou par les unités.

### 4. Interprétation

Dans le parcours **relativité restreinte**, cette notion sert de marche intermédiaire. Elle doit être comprise à deux niveaux : le niveau opératoire, où l’on calcule correctement, et le niveau conceptuel, où l’on sait ce que le calcul affirme sur l’objet étudié. Les deux niveaux sont indispensables pour lire les cours avancés.

## Exemple guidé

<!-- graphique:relativite_restreinte/derivee_carre.png -->
![Fonction carré et sa dérivée](../assets/cours/relativite_restreinte/derivee_carre.png)

*La dérivée donne la pente de la fonction d’origine. Courbes : bleu — f(x)=x²; rouge — f'(x)=2x.*

### Exemple 1 — dériver un carré

Soit $f(x)=x^2$. La règle $(x^n)'=nx^{n-1}$ donne :

$$
f'(x)=2x^{2-1}=2x.
$$

Ainsi, en $x=3$, la pente vaut $f'(3)=6$.

### Exemple 2 — position, vitesse et accélération

Une particule suit $x(t)=3t^2+2t+1$, avec $x$ en mètres et $t$ en secondes.

$$
v(t)=\frac{dx}{dt}=6t+2,
$$

puis

$$
a(t)=\frac{dv}{dt}=6.
$$

À $t=2\,\mathrm s$, la vitesse vaut $v(2)=14\,\mathrm{m\,s^{-1}}$ et l’accélération vaut constamment $6\,\mathrm{m\,s^{-2}}$.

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
4. Passage à la suite : expliquer en quelques lignes quelles compétences acquises sur **Dérivées et variations** sont indispensables pour la notion suivante du parcours **relativité restreinte**.

## Corrections

1. Correction attendue pour le dictionnaire de notations : une réponse correcte distingue sans ambiguïté les objets apparaissant dans $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$ et $v=\frac{dx}{dt}$. Elle nomme les symboles, précise leur type, leurs domaines et la signification des opérations écrites.
2. Correction attendue pour l’application : la solution doit suivre l’ordre suivant pour **Dérivées et variations** : hypothèses, données, choix de la relation utile, calcul ou raisonnement ligne à ligne, puis contrôle final de cohérence. Une réponse qui saute directement à la conclusion n’est pas suffisante.
3. Correction attendue pour l’erreur, le cas limite ou le contre-exemple : il faut identifier exactement l’hypothèse oubliée, modifiée ou mal comprise. La bonne correction reformule ensuite la démarche valide en indiquant pourquoi elle fonctionne dans le cadre de **Dérivées et variations**.
4. La notion **Dérivées et variations** peut être considérée comme maîtrisée pour passer à la suite si l’on sait refaire un exemple simple sans aide, expliquer les symboles à l’oral et éviter les confusions de base entre données, calcul et interprétation.

## Ressources associées

- Cours textuel : [Khan Academy — Dérivées](https://fr.khanacademy.org/math/differential-calculus)
- Vidéo explicative : [Yvan Monka — Dérivation](https://www.youtube.com/@YMONKA)

[Retour au sommaire](README.md)
