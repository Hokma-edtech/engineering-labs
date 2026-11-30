# Lab 03 — Réessais avec attente exponentielle et gigue

**Niveau** : intermédiaire · **Durée indicative** : 1 h 30 · **Compétences** : résilience, aléa reproductible, tests

Un service distant échoue parfois. Réessayer immédiatement, et tous ensemble, aggrave la panne. Implémentez dans
`src/reessais.py` la fonction `reessayer(appel, essais, base, plafond, erreurs, attendre, aleatoire)` :

- appelle `appel()` jusqu'à succès, au plus `essais` fois ;
- ne réessaie que pour les exceptions de la liste `erreurs` ; les autres remontent immédiatement ;
- avant le réessai n° k (k = 1, 2…), attend `aleatoire.uniform(0, min(plafond, base * 2**(k-1)))` secondes
  (« gigue complète ») via la fonction injectée `attendre(secondes)` ;
- après le dernier échec, relève la dernière exception ;
- renvoie la valeur du premier succès.

`attendre` et `aleatoire` sont injectés : les tests ne dorment jamais et sont reproductibles.

```bash
python -m pytest labs/03-reessais-backoff
```

Pour aller plus loin : [Backend et API distribuées](https://academie.hokma.ci/catalogue). Référence dans `solutions/`.
