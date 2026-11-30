"""Référence : gigue complète (AWS Architecture Blog, « Exponential Backoff and Jitter », 2015)."""
import random
import time


def reessayer(appel, essais=4, base=0.5, plafond=8.0, erreurs=(Exception,), attendre=time.sleep, aleatoire=random):
    if essais < 1:
        raise ValueError("au moins un essai")
    erreurs = tuple(erreurs)
    for k in range(essais):
        try:
            return appel()
        except erreurs:
            if k == essais - 1:
                raise
            attendre(aleatoire.uniform(0, min(plafond, base * 2 ** k)))
