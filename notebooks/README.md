# Notebooks

Ce dossier accueille les notebooks d’expérimentation.

Après installation :

```bash
make notebook
```

Pour garder des diffs Git lisibles :

- exécuter les expériences librement ;
- effacer les sorties volumineuses avant un commit ;
- exporter les figures utiles vers `assets/generated/` puis déplacer manuellement celles qui
  doivent être versionnées dans un dossier `assets/<parcours>/`.

Les scripts du dossier `examples/` constituent des versions textuelles reproductibles des
expériences principales.
