import random

import pytest


class Service:
    def __init__(self, echecs, erreur=ConnectionError):
        self.echecs, self.appels, self.erreur = echecs, 0, erreur

    def __call__(self):
        self.appels += 1
        if self.appels <= self.echecs:
            raise self.erreur("indisponible")
        return "ok"


def test_succes_apres_echecs_et_attentes_bornees(lab):
    m, attentes = lab("reessais"), []
    s = Service(2)
    r = m.reessayer(s, essais=4, base=1, plafond=10, erreurs=[ConnectionError], attendre=attentes.append,
                    aleatoire=random.Random(3))
    assert r == "ok" and s.appels == 3 and len(attentes) == 2
    assert 0 <= attentes[0] <= 1 and 0 <= attentes[1] <= 2


def test_plafond(lab):
    m, attentes = lab("reessais"), []
    with pytest.raises(ConnectionError):
        m.reessayer(Service(10), essais=6, base=1, plafond=3, erreurs=[ConnectionError], attendre=attentes.append,
                    aleatoire=random.Random(1))
    assert len(attentes) == 5 and max(attentes) <= 3


def test_erreur_non_prevue_remonte_tout_de_suite(lab):
    m, attentes = lab("reessais"), []
    s = Service(1, erreur=KeyError)
    with pytest.raises(KeyError):
        m.reessayer(s, essais=5, erreurs=[ConnectionError], attendre=attentes.append, aleatoire=random.Random(0))
    assert s.appels == 1 and attentes == []


def test_gigue_reproductible(lab):
    m = lab("reessais")
    a, b = [], []
    for liste in (a, b):
        with pytest.raises(ConnectionError):
            m.reessayer(Service(9), essais=4, base=1, plafond=9, erreurs=[ConnectionError], attendre=liste.append,
                        aleatoire=random.Random(42))
    assert a == b and len(set(a)) == 3            # même graine, mêmes attentes ; et elles varient
