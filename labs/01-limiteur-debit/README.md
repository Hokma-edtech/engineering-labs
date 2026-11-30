# Lab 01 — Limiteur de débit à seau de jetons

**Niveau** : intermédiaire · **Durée indicative** : 1 h 30 · **Compétences** : algorithmique, temps, tests déterministes

Une API publique doit refuser les rafales sans pénaliser l'usage normal. Implémentez `SeauDeJetons` dans
`src/limiteur.py` :

- capacité `capacite` jetons, remplissage continu à `debit` jetons par seconde ;
- `autoriser(cout=1)` consomme `cout` jetons et renvoie `True`, ou renvoie `False` sans rien consommer ;
- `attente(cout=1)` renvoie le nombre de secondes avant qu'un appel de ce coût soit autorisé (0 si tout de suite) ;
- l'horloge est injectée (`horloge=time.monotonic` par défaut) : jamais de `sleep` dans les tests ;
- un coût supérieur à la capacité lève `ValueError`.

```bash
python -m pytest labs/01-limiteur-debit
```

Pièges : accumuler plus que la capacité après une longue pause ; dérive par erreurs d'arrondi ; horloge murale
(`time.time`) qui peut reculer.

Pour aller plus loin : parcours [Backend et API distribuées](https://academie.hokma.ci/catalogue) sur Hokma Académie.
La correction de référence est dans `solutions/` : essayez d'abord.
