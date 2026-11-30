# Lab 02 — Pagination par curseur stable

**Niveau** : intermédiaire · **Durée indicative** : 2 h · **Compétences** : conception d'API, tri total, encodage

La pagination par numéro de page (`?page=7`) saute ou répète des éléments quand la liste change entre deux appels.
Implémentez dans `src/pagination.py` :

- `page(elements, taille, curseur=None) -> (items, curseur_suivant)` sur une liste de dict ayant `cree_le` (ISO 8601)
  et `id` (entier), triée du plus récent au plus ancien ;
- l'ordre est **total** : `(cree_le, id)` décroissant, pour départager les égalités de date ;
- le curseur est **opaque** : chaîne URL-safe, qui n'expose pas la structure interne en clair ;
- un curseur altéré ou illisible lève `ValueError` ;
- `curseur_suivant` vaut `None` sur la dernière page ;
- une insertion d'élément plus récent entre deux appels ne fait ni sauter ni répéter d'élément.

```bash
python -m pytest labs/02-pagination-curseur
```

Pour aller plus loin : [Backend et API distribuées](https://academie.hokma.ci/catalogue). Référence dans `solutions/`.
