# Cours mathématiques et physiques — laboratoire Python

Ce dépôt rassemble des parcours progressifs en mathématiques et en physique ainsi qu’un
laboratoire Python pour calculer, visualiser et expérimenter les notions étudiées.

## Parcours disponibles

- [Mécanique quantique](mecanique_quantique/README.md) — source : [mecanique_quantique.md](mecanique_quantique.md)
- [Relativité générale](relativite_generale/README.md) — source : [relativite_generale.md](relativite_generale.md)
- [Relativité restreinte](relativite_restreinte/README.md) — source : [relativite_restreinte.md](relativite_restreinte.md)
- [Topos de Grothendieck](topos/README.md) — source : [topos.md](topos.md)

## Installation du laboratoire

Prérequis : Python 3.11, 3.12 ou 3.13.

### Linux, macOS et Termux

```bash
./scripts/bootstrap.sh all
# La commande d’activation exacte est affichée par le script.
# Sous Termux : . ~/.virtualenvs/math-courses-lab/bin/activate
# Ailleurs :    . .venv/bin/activate
mathlab doctor
```

Sur Termux, les bibliothèques compilées peuvent nécessiter les paquets Android natifs. Dans ce
cas, utilisez :

```bash
./scripts/bootstrap-termux.sh
. ~/.virtualenvs/math-courses-lab/bin/activate
```

### Windows PowerShell

```powershell
.\scripts\bootstrap.ps1
.\.venv\Scripts\Activate.ps1
mathlab doctor
```

Pour une installation plus légère, remplacez `all` par `dev`. Le groupe `all` ajoute Jupyter,
Plotly, Z3, QuTiP et les outils statistiques avancés.

## Utilisation

```bash
# Calcul symbolique
mathlab calculus "x**2 + sin(x)"

# Relativité à v = 0,8 c
mathlab relativity --beta 0.8 --proper-time 3 --proper-length 10

# Logique
mathlab truth-table

# Figures PNG intégrables dans les cours
mathlab gallery --output assets/generated
```

Des scripts reproductibles sont disponibles dans [`examples/`](examples/) et les notebooks
peuvent être placés dans [`notebooks/`](notebooks/README.md).

La documentation détaillée des bibliothèques et commandes se trouve dans
[`docs/OUTILS_PYTHON.md`](docs/OUTILS_PYTHON.md).

## Structure

```text
src/math_courses_lab/   modules Python réutilisables
examples/               expériences exécutables
tests/                  tests automatiques
notebooks/              espace de travail Jupyter
assets/generated/       images générées, non versionnées
docs/                   documentation du laboratoire
.github/                CI et configuration GitHub
```

## Développement

```bash
make install
make check
make figures
```

Sur le stockage partagé Android, utilisez le script `bootstrap.sh` plutôt que `make install` :
Android n’autorise pas les liens symboliques d’un virtualenv dans `/storage/emulated/0`.

Voir [`CONTRIBUTING.md`](CONTRIBUTING.md) pour les conventions de contribution.

## Convention

Tous les contenus sont en Markdown.

Les formules sont écrites pour rester compatibles à la fois avec les expressions mathématiques GitHub et avec KaTeX :

- inline : `$...$`
- bloc : `$$` sur lignes dédiées autour de la formule
- à éviter : le délimiteur GitHub spécifique `$\`...\`$` et les blocs GitHub ```math```, car ils ne constituent pas la forme la plus portable pour un rendu KaTeX standard
- dollar littéral dans une formule : `\$`
- dollar littéral sur la même ligne qu’une formule GitHub : `<span>$</span>` si nécessaire

Références :

- GitHub Docs — Writing mathematical expressions: <https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions>
- KaTeX — Supported Functions: <https://katex.org/docs/supported>

## Vérification

Les fichiers `*.md` du dépôt ont été vérifiés pour cette convention :

- plus de délimiteurs LaTeX `\(...\)` ou `\[...\]`
- pas d’environnements `\begin{...}` / `\end{...}`
- pas de blocs ```math```
- pas de délimiteurs GitHub `$\`...\`$`

Les macros actuellement utilisées dans les formules sont des commandes LaTeX courantes comme `\frac`, `\sqrt`, `\sum`, `\int`, `\vec`, `\mathcal`, `\mathbb`, `\langle`, `\rangle`, `\partial`, `\nabla`, `\forall`, `\exists`, `\Rightarrow`, `\otimes`, `\oplus`, `\ker` et similaires, compatibles avec GitHub MathJax et prises en charge par KaTeX.
