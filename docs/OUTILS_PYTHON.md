# Outils Python disponibles

| Besoin | Bibliothèque ou module |
|---|---|
| Calcul numérique, tableaux, vecteurs | NumPy |
| Intégration, optimisation, EDO | SciPy |
| Dérivées, intégrales et algèbre symbolique | SymPy |
| Graphiques PNG | Matplotlib |
| Données tabulaires | pandas |
| Unités physiques | Pint |
| Graphes et relations finies | NetworkX |
| Précision arbitraire | mpmath |
| Notebooks interactifs | JupyterLab, ipywidgets |
| Graphiques interactifs | Plotly, Seaborn |
| Logique formelle optionnelle | Z3 |
| Mécanique quantique avancée optionnelle | QuTiP |
| Statistiques avancées optionnelles | statsmodels |

## Commandes principales

```bash
mathlab doctor
mathlab calculus "x**2 + sin(x)"
mathlab relativity --beta 0.8 --proper-time 3 --proper-length 10
mathlab truth-table
mathlab gallery --output assets/generated
```

## Particularité de Termux

Un environnement virtuel ne peut pas être créé directement dans le stockage partagé Android.
`scripts/bootstrap.sh` le crée donc dans `~/.virtualenvs/math-courses-lab`. Le code et les cours
restent dans le dépôt ; seul l’environnement local, non versionné, est placé dans l’espace privé.

Si `pip` tente de compiler NumPy, SciPy ou Matplotlib, utilisez `scripts/bootstrap-termux.sh`.
Il installe d’abord leurs versions compilées par Termux, puis crée le virtualenv avec accès à ces
paquets système.

## Intégrer une image dans un cours

Générer d’abord les images :

```bash
make figures
```

Puis utiliser un chemin relatif dans le Markdown :

```markdown
![Fonction et dérivée](../assets/cours/relativite_restreinte/derivee_carre.png)
```

Les graphiques versionnés des cours sont générés sans dépendance externe :

```bash
python scripts/generate_course_graphs.py
python scripts/generate_course_schemas.py
python scripts/insert_mermaid_diagrams.py
python scripts/insert_key_experiments.py
python scripts/insert_historical_voices.py
python scripts/check_markdown_images.py
```

Ils sont enregistrés en PNG dans `assets/cours/`. Ce format et les chemins relatifs
`../assets/cours/...` sont compatibles avec GitHub et avec l’aperçu local de Markor sur Android.

Les schémas géométriques annotés sont enregistrés dans `assets/schemas/`. Les relations
conceptuelles sont écrites en Mermaid. GitHub prend en charge les blocs `mermaid`, et Markor les
prend en charge depuis sa version 2.9. Les schémas où les proportions géométriques comptent restent
en PNG afin d’avoir le même rendu dans les deux logiciels.

Les schémas physiques incluent notamment les bilans de forces, l’anatomie d’une onde, les champs
électromagnétiques, l’horloge lumineuse, les orbites, les trous noirs, l’expansion cosmique,
l’effet photoélectrique, l’effet tunnel, Stern–Gerlach, la sphère de Bloch et l’intrication.

Les fiches « Expérience clé » ajoutent le dispositif, les expérimentateurs, la date, le lieu,
le résultat, la portée scientifique, les questions ouvertes et les sources historiques.

Les encadrés « Voix historique » présentent un extrait très court traduit en français, la question
simple de départ, les étapes du raisonnement et son apport conceptuel. Les citations restent brèves ;
le commentaire pédagogique est une reformulation.

`assets/generated/` est ignoré par Git, car ses images sont reproductibles. Pour versionner une
figure définitive, copiez-la dans un sous-dossier explicite de `assets/` et conservez le script qui
la génère.
