# Contribuer

## Installation

```bash
./scripts/bootstrap.sh all
. .venv/bin/activate
pre-commit install
```

Sous Windows :

```powershell
.\scripts\bootstrap.ps1
.\.venv\Scripts\Activate.ps1
pre-commit install
```

## Principes

- Toute notation mathématique nouvelle doit être définie.
- Une notion doit comporter une interprétation en langage courant.
- Une expérience numérique doit fixer ses paramètres et sa graine aléatoire.
- Une image pédagogique doit pouvoir être régénérée par un script.
- Les sorties, environnements virtuels, caches et gros fichiers de données ne sont pas commités.

## Avant une pull request

```bash
make check
make figures
```

Les modifications des cours et celles du code doivent rester séparables et faciles à relire.
